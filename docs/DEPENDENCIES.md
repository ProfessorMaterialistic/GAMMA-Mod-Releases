# Light dependency sources

For **Light 2.3.1**, see the [setup and build guide](../source/light-2.3.1/README.md). The new rail choices target 3DSS 5.07 and GOAT Beta 3.2. Optional IR hosts are Soy UTLF IR Mode 1.0.4 and IR Headlamps 1.3.1. The table below records the **2.3.0** baseline.

[One Key requirements](../mods/One-Key-Light/COMPATIBILITY.md) · [Unified requirements](../mods/Unified-Player-Light-Controls/COMPATIBILITY.md)

These are separately installed dependencies. The Light packages include modified compatibility scripts/UI, **not complete upstream packages, engine executables, weapon models, sounds or preset assets**. Dependency download permission does not clear redistribution of modified copies.

| Dependency | Verified baseline / relationship | Authoritative source |
| --- | --- | --- |
| Anomaly | Host; exact numbered host version not independently pinned by Light acceptance | [Official Anomaly download/install](https://anomalymod.com/download-install/) |
| GAMMA | Required host environment | [Official GAMMA project](https://github.com/Grokitach/Stalker_GAMMA) / [installation wiki](https://github.com/Grokitach/Stalker_GAMMA/wiki) |
| MCM / RavenAscendant | Required Light configuration; separately pinned standalone version not established | [Official ModDB addon](https://www.moddb.com/mods/stalker-anomaly/addons/anomaly-mod-configuration-menu) |
| Modded Exes | 2.1 retest: MT-TEST 2026.08.04 / xrCore 10100 in the specific owner Bodycam/MT environment; matching gamedata, DX11-AVX on an AVX CPU. Historical 2.0: MT-TEST 2026.09.07 / xrCore 10074 | [Official engine project](https://github.com/themrdemonized/xray-monolith) / [releases](https://github.com/themrdemonized/xray-monolith/releases); newer release is not automatically a tested substitute |
| GAMMA 3D PDA and Headlamp Animations | Required animation component, before Light overrides | [GAMMA source component](https://github.com/Grokitach/Stalker_GAMMA/tree/main/G.A.M.M.A/modpack_addons/G.A.M.M.A.%203D%20PDA%20and%20Headlamp%20Animations) |
| UTLF / MichaelHochriegl | Weapon lights need supported registrations. Choose the version for your setup. | [Classic 1.0.2](https://github.com/MichaelHochriegl/Stalker.Anomaly.Universal.Tactical.Light.Framework/releases/tag/v1.0.2) · [3DSS or GOAT 1.0.3](https://github.com/MichaelHochriegl/Stalker.Anomaly.Universal.Tactical.Light.Framework/releases/tag/v1.0.3) |
| Soy Adjustable Headlamps | 1.0, conditional for Adjustable backend | [Official MIT-labelled author upload](https://www.moddb.com/mods/stalker-anomaly/addons/adjustable-flashlight-v); exact archive checksum matched |
| Soy UTLF IR Mode | 1.03 with matching UTLF and NVGs, conditional for weapon IR | [Official Proprietary-labelled author upload](https://www.moddb.com/mods/stalker-anomaly/addons/soys-ir-mode-for-universal-tactical-light-framework); exact archive checksum matched; the modified integration has separate GPL-compatible redistribution permission and scoped notices |
| Soy IR Headlamps | 1.3.0 with NVG illuminator, conditional for IR headlamp | [Official MIT-labelled author upload](https://www.moddb.com/mods/stalker-anomaly/addons/ir-headlamp); exact locally tested same-version archive differs from current upload. [Recorded author thread](https://discord.com/channels/912320241713958912/1532841384732659873) remains a discovery link |
| Borksy Laser Settings | 2.7, conditional for laser integration; requires MCM and compatible BaS/laser support | [Official author release](https://www.moddb.com/mods/laser-settings/downloads/laser-settings-v2-7) |
| Scripted Lasers / Verdatim | Optional 0.2 integration with Laser Settings 2.7; install separately, Light laser scripts must win; keep pre-addon save | [Inspected upstream](https://github.com/Verdatim25/Scripted-Lasers/tree/f86afec535c3868af7c89e2a37f7b4c838b36419) |
| MGI | Optional GUI launchers | [Modular GUI Interface](https://www.moddb.com/addons/modular-gui-interface-mgi) |
| Native / G2X | Installer alternative, using separately installed presets | No extra Soy dependency. Exact preset package URL not verified; retain the supported GAMMA setup rather than substituting an arbitrary package |
| Companion Light mod | Optional. Use matching 2.3.0 FOMOD choices. | [Both installers and source](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/releases/tag/light-v2.3.0) |
| 3DSS | 5.06 for either rail setup. Requires UTLF 1.0.3 and Laser Settings 2.7. | [3D Shader Scopes for GAMMA](https://www.moddb.com/downloads/3d-shader-scopes-for-gamma) |
| GOAT | Beta 3.1 and its requirements in addition to the 3DSS setup | [GAMMA community](https://discord.gg/stalker-gamma) · Look for GAMMA Overhaul for Attachable Tacticoolness. |
| Soy GFY Immersive Bodycam | Optional headlamp alignment with Soy Adjustable 1.0, GFY and its applicable GAMMA patches, Immersive Bodycam and the matching Soy GFY patch option. | [Setup guide](../source/light-2.3.0/INSTALL.md) |
| Better Beef’s NVGs | Optional tuning. Also requires the original Beef’s NVGs. | [Author page](https://www.moddb.com/mods/stalker-anomaly/addons/better-beefs-nvg-indiesunpraiser) |

## Version limits

The installers include the compatibility scripts for your selections. Install the host addons separately. Check the versions on the download pages before updating. A newer upload can differ even if the version number matches. The [input fingerprints](../source/light-2.3.0/inputs.json) identify the 2.3.0 builder inputs. See [the tested configuration](../source/light-2.3.0/INSTALL.md) for gameplay coverage.
