# Light 2.3.1 requirements

Both mods need Anomaly / GAMMA with matching engine gamedata, MCM, and GAMMA 3D PDA and Headlamp Animations. Each Light mod can run independently. Install the required addons and assets separately. Weapon lights also need supported weapon registrations and an engine that supports scripted attachment lights.

| Choose your setup | Install separately |
| --- | --- |
| Classic - No Laser Settings integration | UTLF 1.0.2 for weapon lights. Use without GOAT or the 3DSS rail adapter. |
| Classic - Laser Settings 2.7 installed | The Classic setup plus Borksy Laser Settings 2.7 with compatible BaS laser support. |
| 3DSS 5.07 without GOAT | 3D Shader Scopes for GAMMA 5.07, UTLF 1.0.3 and Laser Settings 2.7. |
| GOAT Beta 3.2 + 3DSS 5.07 | All three rail dependencies above plus GAMMA Overhaul for Attachable Tacticoolness Beta 3.2 and its requirements. |

[Dependency sources and downloads](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/blob/light-v2.3.1/docs/DEPENDENCIES.md)

## Other options

- Choose **Native / G2X** for the engine headlamp. Install any G2X presets separately. Choose **Soy Adjustable Headlamps 1.0** only with the matching addon.
- Choose **Soy Adjustable Headlamps 1.0 with Immersive Bodycam** only with Soy Adjustable 1.0, GFY and its applicable GAMMA patches, the Immersive Bodycam setup, and **Soy's Adjustable Headlamps - GFY Patch** installed with its Immersive Bodycam option. The alignment was selected with Immersive Bodycam 2.1.1. Let Light provide the merged `adjustable_flashlight.script`. These extra dependencies apply only to this choice.
- Enable the IR weapon-light patch only with Soy UTLF IR Mode 1.0.4, the matching UTLF version and compatible NVGs.
- Enable the IR headlamp patch only with Soy IR Headlamps 1.3.1 and its illuminator module. Use the Customizable Bodycam variant for camera alignment.
- Scripted Lasers 0.2 is optional. For its attachments, select a Laser Settings route. Leave its positioning controls and Debug off during regular play. The Light overrides should provide both `zzz_bas_laser_control.script` and `ver_laser_control_monkey_patch.script`.
- No IR-laser feature, custom engine, full camera addon or weapon-pack fixes are included. Other attachment packs, rangefinder overlays, engine builds and custom overrides may require additional compatibility checks.

[Installation](INSTALL.md) · [Authors and source links](CREDITS.md)
