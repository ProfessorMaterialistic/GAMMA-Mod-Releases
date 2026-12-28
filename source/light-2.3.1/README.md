# One Key Light and Unified Player Light Controls 2.3.1

**Compatibility update for GOAT Beta 3.2 and 3DSS 5.07.** GOAT can ask which laser is actually visible after aim and AUTO suppression. The IR headlamp follows the Bodycam visual camera when available and retains its fallback. Bindings, MCM paths, saved preferences and separate installers stay the same.

This directory contains the build recipe. If you have a finished 2.3.1 installer, go straight to [install](#install). The source kit itself cannot be installed in MO2.

## Choose your setup

- Both mods need GAMMA, MCM and GAMMA 3D PDA and Headlamp Animations. Run either alone or both.
- Classic uses UTLF 1.0.2 for weapon lights, optionally with compatible laser support and Borksy Laser Settings 2.7.
- For 3DSS without GOAT, use 3DSS 5.07, UTLF 1.0.3 and Laser Settings 2.7. The GOAT option also requires GOAT Beta 3.2 and its dependencies. For GOAT 3.1 or 3DSS 5.06, stay on [Light 2.3.0](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/releases/tag/light-v2.3.0).
- Choose Native / G2X or Soy Adjustable Headlamps 1.0 to match your setup. The third choice requires Soy Adjustable 1.0, GFY with matching GAMMA patches, Immersive Bodycam and the Bodycam option of Soy’s Adjustable Headlamps GFY patch.
- Enable weapon IR only with Soy UTLF IR Mode 1.0.4 and compatible NVGs. Headlamp IR needs Soy IR Headlamps 1.3.1 and its NVG illuminator module. The camera integration targets Customizable Bodycam. The full addons, traders, weapon packs and engine are separate.

## Build the installers

You need Python 3.10 or newer and 7-Zip for this step. The build is offline. It takes an original [One Key or Unified 2.3.0 installer](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/releases/tag/light-v2.3.0) and the unmodified **Customizable Bodycam** variant of Soy’s IR Headlamps 1.3.1. Use the original `gamedata/scripts/ir_headlamp.script` from that option, before any Light overrides. Both builds require this file even if you later leave IR off, since the FOMOD contains the optional choice.

1. Extract the build kit into a new directory. Put the original installer archives and a copy of the correct `ir_headlamp.script` beside `build.py`.
2. Open a terminal there. Run the command for each mod you want. Choose a **separate new output directory** for each run. If 7-Zip is outside your path, append `--seven-zip` followed by the quoted full path to 7z.exe.
3. Check for the built .7z in the indicated folder. The builder checks exact inputs and script outputs and tests the archive. A mismatch usually means a different addon option or an already modified file. Start again with original inputs.

```sh
python -B build.py One-Key-Light-v2.3.0.7z ir_headlamp.script one-key
python -B build.py Unified-Player-Light-Controls-v2.3.0.7z ir_headlamp.script unified
```

## Install

Save, close GAMMA and keep a backup. Install each completed 2.3.1 archive into a fresh MO2 entry. Match the headlamp, laser and IR options across both packages. Disable previous Light copies and duplicate bridges. Let the new controllers win over the selected host scripts. Either order works for matching Light choices. To roll back, restore the previous pair, matching dependencies and overrides together.

## Verification and feedback

Locally validated with 96 solo selections and 48 paired selections. Lua 5.1 and LuaJIT compiled all 56 distinct scripts. The GOAT, Bodycam and both IR selections passed scripted beam, suppression, battery, holster, camera and feedback checks on each controller. Gameplay on these packages remains unconfirmed.

Try gun and optic lasers in AUTO, aim and detach, return from the PDA or a grenade throw, check battery use and NVG switching, then save and reload. Check IR alignment, detection and trader availability in your setup. [Report a problem](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/issues) with the affected mod, host versions, installer choices, weapon, optic and reproduction steps. Leave out personal paths and save data.

## Source and credits

Bling / ProfessorMaterialistic wrote the Light controllers and this GPL-3.0 build recipe. The [2.3.0 source](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/tree/light-v2.3.0/source/light-2.3.0) documents the retained integrations and original build. Thanks to the GOAT and OWC teams, the 3DSS contributors, Soy, Borksy, Verdatim, the GFY contributors, MichaelHochriegl and UTLF contributors. See the [component credits](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/blob/light-v2.3.0/mods/One-Key-Light/CREDITS.md) and the notices in the original installers. The kit supplies the Light changes only. It reads the camera code from your copy. Other authors keep their rights.
