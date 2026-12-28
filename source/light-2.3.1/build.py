"""Build Light 2.3.1 from an original 2.3.0 FOMOD and the matching Soy camera source."""
# Copyright 2026 Bling / ProfessorMaterialistic. SPDX-License-Identifier: GPL-3.0-only
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from guide import update_guides

BASES = {
    "One-Key-Light": "3b593db891b5785525633b2b94842625ff7f0c423b5d3b8491afead2a525169a",
    "Unified-Player-Light-Controls": "6947c5bb77939ac02b5933e1002bfe1f2db58a9209ab254ba8478f69f228d11a",
}
SOY_CAMERA = "3688753c2d7c77e52c04bdbab59a19d11fe3f86ca838386b4c2e6aef5c525fa0"
LASER = Path("Integrations/GOAT/gamedata/scripts/owc_laser_controls.script")
HEADLAMP = Path("Compatibility/Headlamp_IR/gamedata/scripts/ir_headlamp.script")
DISPLAY_FILES = {
    "st_one_key_lights.xml", "st_unified_light_rebuild.xml", "unified_lights_mcm.script",
    "bling_laser_mgi.script", "bling_nvg_mgi.script",
}

# The GOAT accuracy check needs the final emitter after suppression. Looking
# only at saved power would incorrectly report a beam during an AUTO blackout.
QUERY = b"""-- GOAT 3.2 device accuracy queries the applied beam, not saved intent.
function laser_state(wpn)
    if not is_owc_weapon(wpn) then return false, false end
    local source = light_output_source(wpn)
    return source == "weapon", source == "optic"
end

"""


def require_digest(content, expected, label):
    if hashlib.sha256(content).hexdigest() != expected:
        raise ValueError(f"Unexpected {label}. Check the version and installer options.")


def add_beam_query(script):
    anchor = b"function light_present(wpn, enabled)"
    if script.count(anchor) != 1 or b"function laser_state(" in script:
        raise ValueError("Unexpected GOAT laser API")
    newline = b"\r\n" if b"\r\n" in script else b"\n"
    return script.replace(anchor, QUERY.replace(b"\n", newline) + anchor)


def camera_block(script):
    start = b"-- Script-only Bodycam approximation state."
    end = b"function is_ir_enabled()"
    if script.count(start) != 1 or script.count(end) != 1:
        raise ValueError("Unexpected IR Headlamp camera layout")
    first = script.index(start)
    return script[first:script.index(end, first)]


def update_controls(root, donor):
    laser = add_beam_query((root / LASER).read_bytes())
    old = (root / HEADLAMP).read_bytes()
    # Take only camera orientation. Keep the Light controller responsible for
    # linking, input and power, and leave the weapon replacement API to GOAT.
    lamp = old.replace(camera_block(old), camera_block(donor))
    require_digest(laser, "b4c179285a891153f78233ef30150cce1a2eba5d739f5de48983d09dba652814", "laser result")
    require_digest(lamp, "9ebc234aed6e8db9504aab212a5bb1948aee0d3f490bf6ba16892fac18d2ad20", "IR result")
    (root / LASER).write_bytes(laser)
    (root / HEADLAMP).write_bytes(lamp)


def update_installer(root):
    for path in root.rglob("*"):
        if path.name in DISPLAY_FILES:
            data = path.read_bytes()
            if data.count(b"2.3.0") != 1:
                raise ValueError(f"Unexpected version label in {path.name}")
            path.write_bytes(data.replace(b"2.3.0", b"2.3.1"))
    for filename in ("info.xml", "ModuleConfig.xml"):
        path = root / "fomod" / filename
        data = path.read_bytes().replace(b"2.3.0", b"2.3.1")
        for old, new in ((b"3DSS 5.06", b"3DSS 5.07"), (b"GOAT Beta 3.1", b"GOAT Beta 3.2"),
                         (b"IR Mode 1.03", b"IR Mode 1.0.4"), (b"IR Headlamps 1.3.0", b"IR Headlamps 1.3.1")):
            data = data.replace(old, new)
        ET.fromstring(data)
        path.write_bytes(data)
    (root / "VERSION").write_bytes(b"2.3.1\n")


def build(archive, headlamp, output, seven_zip):
    if output.exists():
        raise FileExistsError("Choose a new output folder")
    data = archive.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    slug = next((name for name, pin in BASES.items() if pin == digest), None)
    if not slug:
        raise ValueError("Supply an original One Key or Unified 2.3.0 installer")
    donor = headlamp.read_bytes()
    require_digest(donor, SOY_CAMERA, "Soy IR Headlamps 1.3.1 Customizable Bodycam script")
    # Extract only the bytes just checked. Never modify a game or mod folder.
    with TemporaryDirectory() as work:
        base = Path(work) / "base.7z"
        base.write_bytes(data)
        package = Path(work) / slug
        subprocess.run([seven_zip, "x", str(base), "-o" + str(package), "-bso0"], check=True)
        update_controls(package, donor)
        update_installer(package)
        update_guides(package)
        output.mkdir(parents=True)
        result = output / f"{slug}-v2.3.1.7z"
        subprocess.run([seven_zip, "a", "-t7z", "-mx=9", "-bso0", str(result.resolve()), "."],
                       cwd=package, check=True)
        subprocess.run([seven_zip, "t", "-bso0", str(result.resolve())], check=True)
        print("Built", result)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("installer", type=Path, help="Original 2.3.0 installer (.7z)")
    cli.add_argument("headlamp", type=Path, help="Soy 1.3.1 Customizable Bodycam ir_headlamp.script")
    cli.add_argument("output", type=Path, help="A new folder for the finished 7z")
    cli.add_argument("--seven-zip", default=shutil.which("7z") or shutil.which("7zz"))
    args = cli.parse_args()
    if not args.seven_zip:
        cli.error("Specify the path to 7z or 7zz with --seven-zip")
    build(args.installer, args.headlamp, args.output, args.seven_zip)
