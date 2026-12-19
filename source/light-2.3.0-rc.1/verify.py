"""Check an assembled Light pair, its FOMOD choices, and an optional second build."""
import argparse
import hashlib
from itertools import product
from pathlib import Path
import xml.etree.ElementTree as ET

from prepare import LAYOUT, VERSION


def require(value, message):
    if not value:
        raise ValueError(message)


def inventory(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob("*")) if p.is_file()}


def mapped_files(package, nodes):
    result = {}

    def add(dest, source):
        key = dest.as_posix().casefold()
        require(key not in result, f"Duplicate mapping to {key}")
        result[key] = source

    for node in nodes:
        relative = Path(node.attrib["source"])
        dest = Path(node.attrib["destination"])
        require(not any(path.is_absolute() or ".." in path.parts for path in (relative, dest)),
                "Unsafe installer path")
        source = package / relative
        require(source.exists(), f"Missing {relative}")
        if node.tag == "file":
            require(source.is_file(), f"Not a file: {relative}")
            add(dest, source)
        else:
            require(source.is_dir(), f"Not a folder: {relative}")
            for path in source.rglob("*"):
                if path.is_file():
                    add(dest / path.relative_to(source), path)
    return result


def selections(package, variant):
    info = ET.parse(package / "fomod/info.xml")
    require(info.findtext("Version") == VERSION == (package / "VERSION").read_text().strip(),
            "Installer version mismatch")
    config = ET.parse(package / "fomod/ModuleConfig.xml")
    require(info.findtext("Name") == config.findtext("moduleName"), "Installer names differ")
    required = mapped_files(package, config.find("requiredInstallFiles"))
    choices = []
    for group in config.findall(".//group"):
        plugins = group.findall("plugins/plugin")
        if group.get("name") == "Laser Settings support":
            types = [plugin.find("typeDescriptor/type").get("name") for plugin in plugins]
            require(group.get("type") == "SelectExactlyOne", "Ambiguous laser selection")
            if variant in ("scopes", "goat"):
                require(types == ["Required"], "Single rail integration must be required")
            else:
                require(all(t in ("Recommended", "Optional") for t in types),
                        "No forced or hidden choice in the integration menu")
        require(group.get("type") == "SelectExactlyOne" or len(plugins) == 1, "Unknown option group")
        choices.append([(plugin.get("name"), mapped_files(package, plugin.findall("files/*")))
                        for plugin in plugins])
    for combination in product(*choices):
        mapped = required.copy()
        for _, option in combination:
            require(not mapped.keys() & option.keys(), "Duplicate installer destination")
            mapped.update(option)
        scripts = {Path(dest).name: path for dest, path in mapped.items() if dest.endswith(".script")}
        host, head, setup, infrared, helmet = (name for name, _ in combination)
        kind = variant
        if variant == "menu":
            kind = {"Classic - No Laser Settings integration": "classic",
                    "Classic - Laser Settings 2.7 installed": "classic",
                    "3DSS 5.06 without GOAT": "scopes",
                    "GOAT Beta 3.1 + 3DSS 5.06": "goat"}[setup]
        lasers = "No Laser Settings" not in setup
        require(("owc_laser_controls.script" in scripts) == (kind == "goat"), "GOAT leakage")
        require(("z_3dss_utlf_laser.script" in scripts) == (kind != "classic"), "Wrong rail layer")
        require(("zzz_bas_laser_control.script" in scripts) == lasers, "Laser switch mismatch")
        key = (host, head, kind, lasers, infrared != "Not installed", helmet != "Not installed")
        yield key, {dest: path for dest, path in mapped.items() if dest.startswith("gamedata/")}


def signatures(mappings):
    result = {}
    for selection, files in mappings:
        require(selection not in result, "Two installer choices have the same label")
        result[selection] = {dest: hashlib.sha256(path.read_bytes()).digest() for dest, path in files.items()}
    return result


def verify(root, variant, reference=None):
    sets = []
    expected = 16 if variant == "classic" else 8
    for slug in LAYOUT:
        folder = root / slug
        choices = list(selections(folder, variant))
        if variant == "menu":
            require(reference, "Menu verification needs the reference variant builds")
            variants = ["classic", "scopes"]
            if (folder / "Integrations/GOAT").exists():
                variants.append("goat")
            standalone = [mapping for kind in variants
                          for mapping in selections(reference / kind / slug, kind)]
            require(signatures(choices) == signatures(standalone), "Menu differs from standalone builds")
            expected = len(standalone)
        elif reference:
            require(inventory(folder) == inventory(reference / slug), f"Changed files in {slug}")
        sets.append(choices)
    require(all(len(group) == expected for group in sets), "Unexpected number of choices")
    for (one_key, one), (unified_key, unified) in zip(*sets):
        require(one_key == unified_key, "Choices differ between the two installers")
        for key in one.keys() & unified.keys():
            require(one[key].read_bytes() == unified[key].read_bytes(), f"Unequal payload {key}")
    print(f"PASS {variant}: {2 * expected} solo selections and {expected} matched pairs")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path)
    cli.add_argument("variant", choices=["classic", "scopes", "goat", "menu"])
    cli.add_argument("--reference", type=Path, help="Compare all files to a second build")
    args = cli.parse_args()
    verify(args.root, args.variant, args.reference)
