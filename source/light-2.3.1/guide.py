"""Carry the original credits and licenses forward with the 2.3.1 compatibility notes."""
# Copyright 2026 Bling / ProfessorMaterialistic. SPDX-License-Identifier: GPL-3.0-only

REPO = "https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases"
CHANGES = """GOAT Beta 3.2 can now read which laser is actually shining. A saved ON setting no longer counts as a visible beam when aiming or AUTO suppresses it. The IR headlamp uses the Bodycam visual camera pose when available and keeps the previous fallback otherwise."""
CHECKS = """Locally validated. This version still needs in-game feedback on aiming, optic removal, PDA and grenade return, battery drain, IR alignment and save loading. Report the weapon, optic, light mode, host versions, installer choices and steps to reproduce."""
HOSTS = """Use 3DSS 5.07 with GOAT Beta 3.2, or choose the matching standalone 3DSS or Classic route. For the optional IR integrations, use Soy UTLF IR Mode 1.0.4 and Soy IR Headlamps 1.3.1 with the NVG illuminator. The camera integration targets the Customizable Bodycam variant. Keep 2.3.0 for the older GOAT 3.1 and 3DSS 5.06 setup."""
SOURCE = f"""# Light 2.3.1 source

The installer includes readable scripts. The [2.3.1 build recipe]({REPO}/tree/light-v2.3.1/source/light-2.3.1) checks the original [2.3.0 installer]({REPO}/releases/tag/light-v2.3.0) and the matching Soy IR Headlamps 1.3.1 Bodycam script. It adds the GOAT query and replaces only the IR camera block. Keep the [credits](CREDITS.md), [licenses](LICENSE-NOTICES.md) and [change record](MODIFICATIONS.md) with the result.

The original [2.3.0 source]({REPO}/tree/light-v2.3.0/source/light-2.3.0) and [2.2.3 base]({REPO}/tree/2d06a9c1f0664d54093cbb49064d9274eca47d16/source/light-2.2.3) provide the retained modules, original drawing code, integration recipes and licensing information. The rail adapters use [UTLF 1.0.3](https://github.com/MichaelHochriegl/Stalker.Anomaly.Universal.Tactical.Light.Framework/tree/v1.0.3).
"""
ATTRIBUTION = """## December 27, 2026 · Light 2.3.1

Bling / ProfessorMaterialistic added the presented-beam query to the existing GOAT integration. The IR headlamp uses the camera block from Soy’s IR Headlamps 1.3.1 Customizable Bodycam option. The 3DSS rail and weapon IR adapters retain their earlier source. Host versions and the origins of the integrated code are listed separately. The original authors retain their rights. Full addons, trader inventories and weapon packs are separate downloads."""


def update_guides(package):
    name = package.name.replace("-", " ")
    title = name + " 2.3.1"
    readme = (package / "README.md").read_text(encoding="utf-8")
    summary = readme.split("\n\n")[1]
    guides = {
        "README.md": f"""# {title}

{summary}

{CHANGES}

Review [requirements](COMPATIBILITY.md), [installation and rollback](INSTALL.md) and [controls](FEATURES.md). Choose matching options if you use both Light mods.

[Release notes](RELEASE-NOTES.md) · [Changelog](CHANGELOG.md) · [Credits](CREDITS.md) · [Licenses](LICENSE-NOTICES.md) · [Source](SOURCE-AVAILABILITY.md)
""",
        "RELEASE-NOTES.md": f"# {title}\n\n{CHANGES}\n\n{HOSTS}\n\n{CHECKS}\n\n[Install or roll back](INSTALL.md)\n",
        "SOURCE-AVAILABILITY.md": SOURCE,
    }
    for filename in ("CHANGELOG.md", "LICENSE-NOTICES.md", "CREDITS.md", "MODIFICATIONS.md",
                     "INSTALL.md", "COMPATIBILITY.md"):
        old = (package / filename).read_text(encoding="utf-8")
        heading, body = old.split("\n", 1)
        heading = heading.replace("2.3.0", "2.3.1")
        if filename == "CHANGELOG.md":
            body = "\n## 2.3.1 · December 27, 2026\n\n" + CHANGES + "\n" + body
        elif filename == "COMPATIBILITY.md":
            body = body.replace("5.06", "5.07").replace("Beta 3.1", "Beta 3.2")
            body = body.replace("IR Mode 1.03", "IR Mode 1.0.4").replace("IR Headlamps 1.3.0", "IR Headlamps 1.3.1")
            body = body.replace("its illuminator module.", "its illuminator module. Use the Customizable Bodycam variant for camera alignment.")
            body = body.replace("blob/light-v2.3.0/", "blob/light-v2.3.1/")
        elif filename == "INSTALL.md":
            body = "\n" + HOSTS + "\n\n" + CHECKS + "\n" + body
        else:
            body = "\n" + ATTRIBUTION + "\n\n### Previous integration notes\n" + body
        guides[filename] = heading + "\n" + body
    for filename, content in guides.items():
        (package / filename).write_bytes(content.encode("utf-8"))
