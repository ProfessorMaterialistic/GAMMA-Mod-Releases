# One Key Light and Unified Player Light Controls 2.3.0

**Stable source and build guide.** Use One Key for gestures and the quick menu, Unified for automatic modes and linking, or both with matching installer choices. If you already have the ready-to-install archives, skip the build steps and see [installation and rollback](INSTALL.md).

## What changed in 2.3.0

- Releasing the key during a pause clears a pending hold. A completed double tap also clears its modifier before the next Quick Menu gesture.
- Unified rechecks linked headlamp output when an animation finishes. A delayed switch can no longer turn white light back on after you move to infrared.
- One Key shows **GUN LIT** or **OPTIC LIT** for an active GOAT laser when the source is known. **Quick Menu → Show locks and blocked action notices** controls the new hints.

Stable updates the installer and display labels without changing RC2 gameplay. The author confirmed gestures, linking, headlamp operation, gun and optic lasers, white and infrared switching, and weapon return after grenades in one custom game setup with both RC2 mods. The owner used GOAT, Soy with Immersive Bodycam and both IR options. Additional weapon, trade, texture and grenade patches are outside this build. Other combinations still need in-game checks.

## Choose your setup

Both mods require GAMMA, MCM and GAMMA 3D PDA and Headlamp Animations. The local build creates one FOMOD per mod. With `--menu`, each installer offers all the choices available from your inputs.

| Your setup | Installer choice |
| --- | --- |
| No Laser Settings | Classic without laser integration |
| Laser Settings 2.7 on the older setup | Classic with Laser Settings |
| 3DSS 5.06, UTLF 1.0.3 and Laser Settings 2.7 | 3DSS without GOAT |
| All three plus GOAT Beta 3.1 | GOAT Beta 3.1 + 3DSS 5.06 |

Classic uses UTLF 1.0.2 for weapon lights. The GOAT choice routes one beam to the gun or optic. Removing an attachment clears the beam while preserving the saved power mode. GOAT retains control of attachments, materials and batteries.

Choose Native / G2X or Soy Adjustable Headlamps 1.0. A third headlamp choice adds the camera alignment from **Soy's Adjustable Headlamps - GFY Patch**. That choice requires Soy Adjustable 1.0, GFY with the applicable GAMMA patches, the Immersive Bodycam setup and the GFY patch's Immersive Bodycam option. The owner used Immersive Bodycam 2.1.1.

Select the two optional IR patches only if you have their dependencies. Soy UTLF IR Mode 1.03 needs UTLF and compatible NVGs. Soy IR Headlamps 1.3.0 requires its NVG illuminator module. Scripted Lasers 0.2 is optional for its supported attachments.

## Build from your own files

Use Python 3.10 or newer. Start in the folder containing `source` in a clean checkout or extracted source archive. Run the first command once to reproduce the [2.2.3 base](../light-2.2.3/README.md). Replace the example addon folders with the roots containing each addon's `gamedata`. Choose a new output directory.

```sh
python -B source/light-2.2.3/reproduce.py
python -B source/light-2.3.0/prepare.py --base source/light-2.2.3 --scopes "3DSS" --utlf "UTLF" --goat "GOAT" --bodycam "Soy GFY Patch" --menu --output build/light-menu
```

Point `--bodycam` at the GFY patch folder containing the Immersive Bodycam variant of `gamedata/scripts/adjustable_flashlight.script`. The full menu offers 48 choices per mod. Omit `--bodycam` and its folder to keep the original 32 choices.

Omit `--goat` for the menu without GOAT. Omit all addon flags and `--menu` for Classic only. For a single rail configuration, specify its addon folders without `--menu`. Check the [input fingerprints](inputs.json). A missing or changed input stops the build.

Archive **the contents** of each generated mod folder separately, with `fomod` at the archive root. See [installation, limitations and rollback](INSTALL.md).

## Check the installer

For a full comparison, generate three builds without `--menu`. Use no rail flags for `reference/classic`, both `--scopes` and `--utlf` for `reference/scopes`, and all three rail flags for `reference/goat`. The last one is needed only for a menu containing GOAT. Supply the same `--bodycam` folder to each build when checking the optional alignment. The verifier takes a flag without a folder. Omit that flag on builds without Bodycam.

```sh
python -B source/light-2.3.0/verify.py build/light-menu menu --reference reference --bodycam
```

This compares each menu choice with the corresponding single-configuration build and checks that the two mods share identical files. Follow the [gameplay checklist](INSTALL.md#install-check-and-roll-back) for the combination you use.

## Credits and scope

Bling / ProfessorMaterialistic developed the Light controls. The 2.3.0 Light modules carry the same [GPL-3.0 terms](../light-2.2.3/GPL-3.0.txt) as the original Light modules. The existing [credits](../light-2.2.3/CREDITS.md), [license notices](../light-2.2.3/LICENSE-NOTICES.md) and [source information](../light-2.2.3/SOURCE-AVAILABILITY.md) apply to their respective components. The recipe uses the [original published source](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/tree/2d06a9c1f0664d54093cbb49064d9274eca47d16/source/light-2.2.3). External addons keep their own terms.

Thanks to the GAMMA Overhaul for Attachable Tacticoolness team, the [3DSS authors](https://www.moddb.com/downloads/3d-shader-scopes-for-gamma), MichaelHochriegl and [UTLF contributors](https://github.com/MichaelHochriegl/Stalker.Anomaly.Universal.Tactical.Light.Framework/tree/v1.0.3), Borksy for Laser Settings and Verdatim for Scripted Lasers. Soy and the GFY compatibility patch contributors provide the Immersive Bodycam alignment. The GOAT, 3DSS and GFY compatibility scripts are included by permission in the installer options. Install the full addons separately. The source recipe reads the required inputs from your own copies.
