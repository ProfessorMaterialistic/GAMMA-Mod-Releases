"""Build paired local FOMODs without modifying a game, profile or input tree."""
import argparse
from copy import copy, deepcopy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import xml.etree.ElementTree as ET

import integration

HERE = Path(__file__).resolve().parent
VERSION = "2.3.0"
BASE_MANIFEST = "6fdf559840ec04130ce98fdbedb870e63878d445aace5b38bda5ee39b863cb40"
BASE_PATCHES = "593ce26d7d09d152ed89aab028bfc48eca6326b53dbacfc23960335d4e1dacb0"
LAYOUT = {
    "One-Key-Light": ("Core", "LaserBackends/LaserSettings"),
    "Unified-Player-Light-Controls": ("core", "options/laser-settings"),
}
SHARED = ("light_backends", "light_compat", "light_tactical")
ADJUSTABLE = "Soy Adjustable Headlamps 1.0"
BODYCAM = ADJUSTABLE + " with Immersive Bodycam"
HEADLAMP_SCRIPT = "gamedata/scripts/adjustable_flashlight.script"
SCOPES = "3DSS 5.06 without GOAT"
GOAT = "GOAT Beta 3.1 + 3DSS 5.06"
SETUP_DETAILS = {
    "No Laser Settings integration": (
        "Choose this for Classic without Laser Settings, GOAT or the 3DSS rail adapter. "
        "Use UTLF 1.0.2 for weapon lights."
    ),
    "Laser Settings 2.7 installed": (
        "Requires Borksy Laser Settings 2.7 with compatible BaS laser support. "
        "Use UTLF 1.0.2 for weapon lights. Choose this for Classic without GOAT or the 3DSS rail adapter."
    ),
    SCOPES: (
        "Requires 3DSS 5.06, UTLF 1.0.3 and Laser Settings 2.7. "
        "Choose this if you do not use GOAT."
    ),
    GOAT: (
        "Requires GOAT Beta 3.1 and its dependencies, 3DSS 5.06, UTLF 1.0.3 and Laser Settings 2.7."
    ),
}
OWNED = {
    "One-Key-Light": (
        "one_key_lights_actions", "one_key_lights_display",
        "one_key_lights_input", "one_key_lights_presentation",
    ),
    "Unified-Player-Light-Controls": ("unified_lights",),
}


def checked(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected version or modified input: {path.name}")
    return data


def read_addon(root, pins):
    folder = root / "gamedata/scripts"
    return {name: checked(folder / (name + ".script"), pin).decode("utf-8-sig").replace("\r\n", "\n")
            for name, pin in pins.items()}


def build_adapters(args):
    if not args.scopes and not args.utlf and not args.goat:
        return {}, "Classic"
    if not args.scopes or not args.utlf:
        raise ValueError("The rail variants require both --scopes and --utlf")
    pins = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))
    scope = read_addon(args.scopes, pins["scopes"])
    framework = read_addon(args.utlf, pins["utlf"])
    files = {"z_3dss_utlf_laser": integration.utlf_laser(scope["z_3dss_utlf_laser"])}
    # Reuse the reviewed, side-effect-free patches from the public baseline.
    path = args.base / "tools/utlf_patches.py"
    patches = SimpleNamespace()
    exec(compile(checked(path, BASE_PATCHES), "utlf_patches.py", "exec"), vars(patches))
    provider = read_addon(args.goat, pins["goat"]) if args.goat else framework
    files.update(
        utlf_battery=patches.patch_battery(provider["utlf_battery"]),
        utlf_input=patches.patch_input(provider["utlf_input"]),
        utlf_items=patches.patch_items(provider["utlf_items"]),
    )
    if not args.goat:
        return files, "3DSS 5.06"
    goat = provider
    for name, pin in pins["unlocalizers"].items():
        checked(args.goat / "gamedata/configs/unlocalizers" / (name + ".ltx"), pin)
    checked(args.goat / "gamedata/scripts/owc_sounds.script", pins["sounds"])
    model = r"dynamics\\weapons\\gamma_attachments\\light_m600df"
    previous = r"dynamics\\weapons\\wpn_lights_rifle\\wpn_m600df"
    if framework["utlf_core"].count(model) != 2 or goat["utlf_core"].count(previous) != 2:
        raise ValueError("Unexpected UTLF mount definitions")
    files.update(
        owc_laser_controls=integration.laser_sources(goat["owc_laser_controls"]),
        owc_rail_accessories=integration.rail_profiles(goat["owc_rail_accessories"]),
        utlf_core=goat["utlf_core"].replace(previous, model),
        utlf_light_pose=framework["utlf_light_pose"],
    )
    return files, GOAT


def camera_block(donor, start, stop):
    if donor.count(start) != 1 or donor.count(stop) != 1:
        raise ValueError(f"Unexpected Soy GFY camera block at {start!r}")
    first = donor.index(start)
    return donor[first:donor.index(stop, first)]


def align_bodycam(standard, donor, pins):
    """Keep Light's ownership and battery logic. Take only camera orientation from Soy GFY."""
    if hashlib.sha256(standard).hexdigest() != pins["adjustable"]:
        raise ValueError("Unexpected adjustable headlamp base")
    update = "local function update_flashlight()"
    helpers = camera_block(donor, "-- Immersive Bodycam compatibility", update)
    merged = integration.replace(standard.decode("utf-8"), update, helpers + update)

    position = "    local light_position = get_flashlight_anchor_position("
    orientation = camera_block(
        donor, "    local light_direction, light_right = get_bodycam_approx_orientation(dev)", position
    )
    merged = integration.between(merged, "    local light_direction = dev.cam_dir", position, orientation)

    # Clear the smoothing vectors on the first actor update, including save reloads.
    first_update = camera_block(donor, "function actor_on_first_update()", "function on_game_start()")
    reset = camera_block(first_update, "    smoothed_bodycam_direction = nil", "    destroy_flashlight()")
    off = "    flashlight_enabled = false\n"
    destroy = "    destroy_flashlight()"
    merged = integration.replace(merged, off + destroy, off + reset + destroy).encode()
    if hashlib.sha256(merged).hexdigest() != pins["merged"]:
        raise ValueError("Bodycam alignment differs from the verified script")
    return merged


def add_bodycam(packages, donor_root):
    pins = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))["bodycam"]
    donor = checked(donor_root / HEADLAMP_SCRIPT, pins["donor"]).decode("utf-8-sig").replace("\r\n", "\n")
    for files in packages.values():
        standard = files["HeadlampBackends/Adjustable/" + HEADLAMP_SCRIPT]
        files["HeadlampBackends/Bodycam/" + HEADLAMP_SCRIPT] = align_bodycam(standard, donor, pins)
        config = ET.fromstring(files["fomod/ModuleConfig.xml"])
        plugins = config.find(".//installStep[@name='Headlamp backend']/optionalFileGroups/group/plugins")
        choice = deepcopy(plugins.find(f"plugin[@name='{ADJUSTABLE}']"))
        choice.set("name", BODYCAM)
        choice.find("description").text = (
            "Use with Soy Adjustable Headlamps 1.0 and the Immersive Bodycam option of Soy's GFY patch. "
            "Keep GFY and its GAMMA patches installed. Choose the same backend in both Light installers."
        )
        choice.find("files/folder").set("source", "HeadlampBackends/Bodycam/gamedata")
        plugins.append(choice)
        ET.indent(config)
        files["fomod/ModuleConfig.xml"] = ET.tostring(config, encoding="utf-8", xml_declaration=True)


def installer(files, variant):
    module = ET.fromstring(files["fomod/ModuleConfig.xml"])
    info = ET.fromstring(files["fomod/info.xml"])
    name = info.findtext("Name").replace("2.2.3", VERSION)
    module.find("moduleName").text = name
    info.find("Name").text = name
    info.find("Version").text = VERSION
    info.find("Description").text = variant + ". Check the selected dependencies before enabling."
    host = module.find(".//group[@name='Required host']/plugins/plugin/description")
    host.text = "Requires GAMMA, MCM and GAMMA 3D PDA and Headlamp Animations. Match choices across both Light installers."
    plugins = module.find(".//group[@name='Laser Settings support']/plugins")
    plugins.set("order", "Explicit")
    ir = module.find(".//group[@name='UTLF IR supported dependency']/plugins/plugin[2]")
    if variant == "Choose integration":
        module.find(".//installStep[@name='Laser integration']").set("name", "Choose your setup")
        ir.set("name", ir.get("name").replace("UTLF 1.0.2", "UTLF"))
        ir.find("description").text = (
            "Requires Soy's UTLF IR Mode 1.03 and compatible NVGs. "
            "Use UTLF 1.0.2 for Classic or UTLF 1.0.3 for 3DSS and GOAT."
        )
    elif variant != "Classic":
        # The integrated rail adapter cannot run against a missing Light facade.
        plugins.remove(plugins.find("plugin[@name='No Laser Settings integration']"))
        ir.set("name", ir.get("name").replace("UTLF 1.0.2", "UTLF 1.0.3"))
    for entry in plugins:
        # A standalone rail build has one mandatory bridge. Never preselect a setup in a menu.
        setup = entry.get("name").removeprefix("Classic - ")
        if len(plugins) == 1:
            setup = SCOPES if variant == "3DSS 5.06" else GOAT
        entry.find("typeDescriptor/type").set("name", "Required" if len(plugins) == 1 else "Optional")
        entry.find("description").text = (
            SETUP_DETAILS[setup] + " Match this choice in both Light mods to avoid mixing incompatible scripts."
        )
    for key, tree in [("info", info), ("ModuleConfig", module)]:
        files[f"fomod/{key}.xml"] = ET.tostring(tree, encoding="utf-8", xml_declaration=True)
    files["VERSION"] = (VERSION + "\n").encode()
    notes = (HERE / "INSTALL.md").read_text(encoding="utf-8")
    notes = notes.replace("# Light " + VERSION, "# Light " + VERSION + " · " + variant)
    for key in files:
        if key.endswith(".md") and key != "LICENSE-NOTICES.md":
            files[key] = notes.encode() + b"\n\n---\n\n## Historical 2.2.3 reference\n\n" + files[key]


def update_display_versions(files):
    """Change version text only, before the menu splits the laser variants."""
    labels = {
        "st_one_key_lights.xml": b"<text>One Key Light 2.2.3</text>",
        "st_unified_light_rebuild.xml": b"<text>Unified Player Light Controls 2.2.3</text>",
        "unified_lights_mcm.script": b'def.version="2.1.2"',
        "bling_laser_mgi.script": b'version="2.2.3"',
        "bling_nvg_mgi.script": b'version="2.2.3"',
    }
    for path, data in files.items():
        label = labels.get(Path(path).name)
        if label is None:
            continue
        if data.count(label) != 1:
            raise ValueError("Unexpected display label in " + path)
        version = b"2.1.2" if label.startswith(b"def.version") else b"2.2.3"
        files[path] = data.replace(label, label.replace(version, VERSION.encode()))


def apply_field_lighting(files, slug, core):
    """Replace existing Light modules only. The GOAT source cue is built separately."""
    prefix = core + "/gamedata/scripts/"
    for name in SHARED + OWNED[slug]:
        target = prefix + name + ".script"
        if target not in files:
            raise ValueError("Missing Light module in the verified base: " + target)
        source = HERE / "scripts" / (name + ".script")
        files[target] = source.read_text(encoding="utf-8").encode()
    if slug == "One-Key-Light":
        # Retain the original generated menu, replacing only its status line.
        menu = prefix + "one_key_lights_menu.script"
        files[menu] = integration.replace(
            files[menu].decode("utf-8"),
            '((state.linked and "LINK "..one_key_lights_icons.route_label(state.route).." " or "")..(state.emitting and "LIT" or "DARK"))',
            'one_key_lights_display.route_text(state,self.show_locks)',
        ).encode()


def build_pair(args, manifest):
    adapters, variant = build_adapters(args)
    packages = {}
    for slug, (core, laser) in LAYOUT.items():
        base = args.base / "build" / slug
        files = {path: checked(base / path, pin) for path, pin in manifest[slug].items()}
        update_display_versions(files)
        apply_field_lighting(files, slug, core)
        controller = laser + "/gamedata/scripts/zzz_bas_laser_control.script"
        code = integration.optimize_controller(files[controller].decode("utf-8"))
        if adapters:
            code = integration.light_controller(code, bool(args.goat))
        files[controller] = code.encode()
        for name, source in adapters.items():
            files[f"{core}/gamedata/scripts/{name}.script"] = source.encode()
        installer(files, variant)
        packages[slug] = files
    return packages, variant


def menu_package(classic, options, core, laser):
    """Keep just one provider for each destination in every installer choice."""
    files = classic.copy()
    config = ET.fromstring(files["fomod/ModuleConfig.xml"])
    choices = config.find(".//group[@name='Laser Settings support']/plugins")
    laser_choice = choices.find("plugin[@name='Laser Settings 2.7 installed']")
    core_prefix = core + "/gamedata/"
    laser_prefix = laser + "/gamedata/"
    switched = {name for _, package in options for name in package
                if name.startswith(core_prefix) and package[name] != classic.get(name)}
    # A changed core file must move out of requiredInstallFiles, including
    # the original copy used by the two classic choices.
    for name in sorted(switched):
        if name in files:
            files["Integrations/Classic/" + name[len(core) + 1:]] = files.pop(name)
    for choice in choices:
        if switched.intersection(classic):
            paths = choice.find("files")
            if paths is None:
                paths = ET.Element("files")
                choice.insert(1, paths)
            ET.SubElement(paths, "folder", source="Integrations/Classic/gamedata",
                          destination="gamedata", priority="10")
        choice.set("name", "Classic - " + choice.get("name"))
    for title, package in options:
        prefix = "Integrations/" + title + "/gamedata/"
        for name, data in package.items():
            if name in switched:
                files[prefix + name[len(core_prefix):]] = data
            elif name.startswith(laser_prefix):
                files[prefix + name[len(laser_prefix):]] = data
        entry = deepcopy(laser_choice)
        label = GOAT if title == "GOAT" else SCOPES
        entry.set("name", label)
        folders = entry.find("files")
        folders.clear()
        ET.SubElement(folders, "folder", source=prefix.rstrip("/"), destination="gamedata", priority="10")
        choices.append(entry)
    ET.indent(config)
    files["fomod/ModuleConfig.xml"] = ET.tostring(config, encoding="utf-8", xml_declaration=True)
    return files


def assemble(args):
    if args.output.exists():
        raise FileExistsError("Choose a new output directory")
    manifest = json.loads(checked(args.base / "PACKAGE-MANIFEST.json", BASE_MANIFEST))
    packages, variant = build_pair(args, manifest)
    if args.menu:
        if not args.scopes:
            raise ValueError("--menu needs the rail inputs")
        plain = copy(args)
        plain.scopes = plain.utlf = plain.goat = None
        base, _ = build_pair(plain, manifest)
        rail = copy(args)
        rail.goat = None
        scopes = build_pair(rail, manifest)[0] if args.goat else packages
        variant = "Choose integration"
        for slug, (core, laser) in LAYOUT.items():
            options = [("3DSS", scopes[slug])]
            if args.goat:
                options.append(("GOAT", packages[slug]))
            combined = menu_package(base[slug], options, core, laser)
            # Render user-facing metadata once from the unchanged originals.
            for key in list(combined):
                if key.endswith(".md") or key == "fomod/info.xml":
                    combined[key] = checked(args.base / "build" / slug / key, manifest[slug][key])
            installer(combined, variant)
            packages[slug] = combined
    if args.bodycam:
        add_bodycam(packages, args.bodycam)
    # Validate all inputs and transforms before creating a single output file.
    args.output.mkdir(parents=True)
    for slug, files in packages.items():
        for relative, data in files.items():
            target = args.output / slug / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                stream.write(data)
        print(f"{slug} {VERSION} | {variant} | {len(files)} files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True, help="Reproduced Light 2.2.3 source root")
    parser.add_argument("--output", type=Path, required=True, help="New scratch directory")
    parser.add_argument("--menu", action="store_true", help="Combine available variants into one installer per mod")
    parser.add_argument("--bodycam", type=Path, help="Soy GFY patch folder installed with Immersive Bodycam")
    for option in ("utlf", "scopes", "goat"):
        parser.add_argument("--" + option, type=Path, help="Addon folder containing gamedata")
    assemble(parser.parse_args())
