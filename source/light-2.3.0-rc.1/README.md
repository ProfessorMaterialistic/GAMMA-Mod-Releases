# One Key Light and Unified Player Light Controls 2.3.0-rc.1

**Source preview · Gameplay acceptance pending.** The two mods share a version and work independently in the offline fixtures. One Key handles gestures and the quick menu. Unified adds advanced power modes, automatic behavior and linking. Use the same choices if installing both.

## Choose your setup

The local build creates one FOMOD per mod. The laser step offers exactly the configurations you built.

| Your setup | Installer choice |
| --- | --- |
| No Laser Settings | Classic without laser integration |
| Laser Settings 2.7 on the previous stack | Classic with Laser Settings |
| 3DSS 5.06, UTLF 1.0.3 and Laser Settings 2.7 | 3DSS without GOAT |
| All three plus GOAT Beta 3.1 | GOAT Beta 3.1 + 3DSS 5.06 |

The GOAT choice lets the gun and the optic share one beam. Switching source preserves the requested mode while aiming. Removing an attachment clears physical output without erasing the weapon's saved power. Light reuses the gun and scope capability results within a single presentation call. GOAT retains its own attachment, material and battery handling.

## Build from your own files

Use Python 3.10 or newer. Begin at the root of a clean release repository checkout. Run the first command once to reproduce the [2.2.3 base](../light-2.2.3/README.md). Replace the example addon folders with the roots containing each addon's `gamedata`. Choose a new output directory.

```sh
python -B source/light-2.2.3/reproduce.py
python -B source/light-2.3.0-rc.1/prepare.py --base source/light-2.2.3 --scopes "3DSS" --utlf "UTLF" --goat "GOAT" --menu --output build/light-menu
```

Omit `--goat` for the menu without GOAT. Omit all addon flags and `--menu` for Classic only. For a single rail configuration, specify its addon folders without `--menu`. Source identifiers are in [inputs.json](inputs.json). A missing or changed input stops the build. Never replace a hash just to accept a different addon.

Archive **the contents** of each generated mod folder separately, with `fomod` at the archive root. The locally generated variants include material from your own addons. Keep them local. See [installation, limitations and rollback](CANDIDATE.md).

## Check the installer

For a full comparison, generate three single-configuration builds into `reference/classic`, `reference/scopes` and `reference/goat` using the flags above without `--menu`. The last one is needed only for the GOAT menu. Then run

```sh
python -B source/light-2.3.0-rc.1/verify.py build/light-menu menu --reference reference
```

This checks each labeled choice against the mapped game files in the corresponding standalone build. It also compares the shared files between the two mods. It does not start the game. Native input, beam placement, battery behavior, transitions and persistence still need in-game confirmation.

## Credits and scope

Bling / ProfessorMaterialistic developed the Light controls. The existing [credits](../light-2.2.3/CREDITS.md), [license notices](../light-2.2.3/LICENSE-NOTICES.md) and [source information](../light-2.2.3/SOURCE-AVAILABILITY.md) apply to their respective components. The recipe uses the [original published source](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/tree/2d06a9c1f0664d54093cbb49064d9274eca47d16/source/light-2.2.3). It does not relicense external addons.

Thanks to the GAMMA Overhaul for Attachable Tacticoolness team, the 3DSS authors, MichaelHochriegl and UTLF contributors, Borksy for Laser Settings and Verdatim for Scripted Lasers. Install their required files separately. This source preview contains no new third-party runtime files or generated game assets.
