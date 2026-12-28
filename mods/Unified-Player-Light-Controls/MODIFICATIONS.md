# Modified source · Light 2.3.1

## December 27, 2026 · Light 2.3.1

Bling / ProfessorMaterialistic added the presented-beam query to the existing GOAT integration. The IR headlamp uses the camera block from Soy’s IR Headlamps 1.3.1 Customizable Bodycam option. The 3DSS rail and weapon IR adapters retain their earlier source. Host versions and the origins of the integrated code are listed separately. The original authors retain their rights. Full addons, trader inventories and weapon packs are separate downloads.

### Previous integration notes

Bling / ProfessorMaterialistic · December 19, 2026

One Key and Unified retain their original control ownership. The updated Light scripts handle paused releases, blocked-action notices, GOAT laser labels and delayed NVG-linked headlamp switching. The two packages contain identical shared scripts for matching options.

**Stable 2.3.0** updates two MCM titles, the Unified MCM version and the NVG and laser MGI display versions across the applicable options. No control logic or upstream adapter changed from RC2.

## Integration changes

- **Immersive Bodycam option.** The optional `adjustable_flashlight.script` combines Light's Soy controls with the camera alignment from the Immersive Bodycam choice in Soy's Adjustable Headlamps - GFY Patch. Standard Soy and Native / G2X remain independent of this input.
- **GOAT Beta 3.1.** The modified `owc_laser_controls.script` routes a single beam to the gun or optic and reports the visible source. The modified `owc_rail_accessories.script` preserves an existing integrated lamp. The GOAT version of `utlf_core.script` uses the UTLF 1.0.3 mount path. The GOAT battery and input scripts retain GOAT's battery and attachment handling.
- **3DSS 5.06.** Both rail choices use the modified `z_3dss_utlf_laser.script` to clear old output while preserving the player's saved laser intent.
- **UTLF.** The rail variants integrate UTLF 1.0.3 or its GOAT adaptations through `utlf_input.script`, `utlf_battery.script` and `utlf_items.script`. These patches coordinate input and battery drain with Light. The GOAT option also includes the unmodified UTLF 1.0.3 `utlf_light_pose.script`. Classic retains the UTLF 1.0.2 baseline.
- **Borksy Laser Settings 2.7.** The modified `zzz_bas_laser_control.script` avoids duplicate capability checks. The rail options detect modular devices. The GOAT option also supports optic lasers.

See [source locations](SOURCE-AVAILABILITY.md) and [component licenses](LICENSE-NOTICES.md).

## Earlier Light changes

## Archived 2.2.3 notes

These older instructions apply only to their named versions. For the current setup, see [Install](INSTALL.md).

# Light controls 2.2.3

Fixes the headlamp switching on immediately before its animation reached the
switch event in the inspected ALAO + FDDA stack. White/IR output and feedback now
follow FDDA's existing event; motion and timing remain owned by FDDA.

Adds optional Scripted Lasers compatibility with Borksy Laser Settings 2.7.
Light recognizes an attached laser on the current weapon instance, keeps model
ON/OFF animation aligned with output, and retains AUTO/ADS and momentary controls.
Borksy continues to own beam/dot brightness, color and width. Existing native
lasers, sprint controls, NVG linking, sounds and saved preferences are retained.
No shader or engine change, IR-laser feature, or new keybind is introduced.

The owner confirmed the installed matched 2.2.3-rc.1 pair with Scripted Lasers 0.2
works correctly on November 2, 2026. Status: TESTED for that configuration.
Stable gameplay source is unchanged apart from display versions. 156 retained
and 16 targeted Lua 5.1/LuaJIT checks passed; this is not a claim that every gun,
installer combination or dependency-uninstall path was individually played.

## Install and order

Save and close GAMMA/MO2. Keep the previous Light pair and a pre-addon save.
Install as separate mods; when using both Light mods, update both to 2.2.3 and
keep matching FOMOD backend/integration choices. Select only installed integrations.
No Light settings reset or new game is required for the Light update.

Scripted Lasers is optional and installed separately: [Verdatim's inspected 0.2
source](https://github.com/Verdatim25/Scripted-Lasers/tree/f86afec535c3868af7c89e2a37f7b4c838b36419). Select Laser Settings integration in Light for this combination.
In MO2's left pane, Light's laser overrides must win over Scripted Lasers and
Borksy Laser Settings. Keep existing later compatibility patches in their
established order and check the winning files. Light must provide
`zzz_bas_laser_control.script` and `ver_laser_control_monkey_patch.script`.
ALAO may retain its `actor_effects.script`; the new adapter uses installed FDDA.
No complete Scripted Lasers package, attachment models or textures are bundled.

## Quick check and rollback

Check White/IR headlamp switch timing and sounds, then an attached laser's ON/OFF,
AUTO/ADS, momentary release and detach behavior. Keep upstream Debug and Enable
Keybinds disabled for normal play to avoid its positioning controls.

For Light rollback, close GAMMA/MO2, disable both new entries and re-enable the
previous matched pair. Removing Scripted Lasers is a separate save concern:
its cleanup/migration is unverified, so restore a pre-addon save when rolling it
back. Preserve newer saves separately; merely disabling it is not verified repair.
The newer rangefinder HUD and every supported weapon variant are outside this
acceptance claim. Full [requirements and installation](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/tree/main/mods).

## Historical source and modification records

# Modified source — Light 2.2.3

Bling / ProfessorMaterialistic adds narrow first-party FDDA switch-event and
Scripted Lasers adapters. Light retains pending intent; FDDA retains its motion
and event timing. Upstream Scripted Lasers owns attachment state; the integration
uses that state and Borksy remains the shader writer. A generated Borksy facade
patch preserves native capability and synchronizes optional model animation.
The replacement toggle shim avoids upstream duplicate/inverted model feedback.
No upstream model/texture/audio, attachment manager or FDDA implementation is
copied into this update. Existing component notices remain applicable.

## Earlier modifications

# Modified source — Light 2.2.2

Bling / ProfessorMaterialistic corrects disabled-modifier input dispatch in
one_key_lights_input.script and adds sprint/shortcut guidance to the maintained
MCM presentation module and help generator. Physical chord tracking remains
separate from the selected action route. No backend, sound, shader or third-party
component changes. Earlier credits and scoped redistribution notices are retained.
The owner authorized release after automated validation; gameplay is not yet verified.

## Retained earlier modifications

# Modified source — Light 2.2.1

Bling / ProfessorMaterialistic extends the shared weapon-light availability gate
to known in-hand inspection, reload, misfire and mode/launcher switch states.
Named constants document the inspected engine state definitions. Power, equipment,
NVG and native HUD suspension remain authoritative. No third-party component or
asset is added; existing integrations, author credits and licenses are retained.
Stable promotion preserves the accepted 2.2.1-rc.1 gameplay code except labels.

## Retained earlier modifications

# Modified source — Light 2.2.0

Bling / ProfessorMaterialistic maintains the Light controls, shared compatibility
adapters, tactical temporary-state module and original radial artwork. Original
upstream authors retain their credits and copyrights.

2.2 adds grouped modifier gestures, threshold-based Momentary Hold, persistent
Tap/Double availability, temporary restoration and sound feedback, radial profiles
and presentation choices. The Laser Settings slot handler uses its existing setter
so its cached output flag matches OFF commands. Optional diagnostics observe
bounded output state without changing saved intent or shader settings.

UTLF remains the official 1.0.2 integration baseline. The earlier firing and ADS
availability corrections, GAMMA headlamp animation bridge, Soy IR/headlamp adapters
and Borksy laser integrations are retained. No new third-party component or asset
is introduced. Stable promotion preserves rc.7 gameplay bytes except version labels.
