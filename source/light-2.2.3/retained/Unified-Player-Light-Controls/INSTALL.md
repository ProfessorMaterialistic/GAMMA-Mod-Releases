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
