# Install, update or remove Light 2.3.1

Use 3DSS 5.07 with GOAT Beta 3.2, or choose the matching standalone 3DSS or Classic route. For the optional IR integrations, use Soy UTLF IR Mode 1.0.4 and Soy IR Headlamps 1.3.1 with the NVG illuminator. The camera integration targets the Customizable Bodycam variant. Keep 2.3.0 for the older GOAT 3.1 and 3DSS 5.06 setup.

Locally validated. This version still needs in-game feedback on aiming, optic removal, PDA and grenade return, battery drain, IR alignment and save loading. Report the weapon, optic, light mode, host versions, installer choices and steps to reproduce.

1. Save and close the game. Keep the previous mods and a backup save. Confirm the [required host files](COMPATIBILITY.md) are installed.
2. In MO2, install the 7z archive as a new mod. Leave older versions disabled for rollback. Disable older Light compatibility overrides that duplicate the selected laser bridge.
3. Select your headlamp, laser setup and IR options. If using both Light mods, update both and choose identical options. Enable the new entries and disable all older versions.
4. Let the new Light mods win shared script conflicts over the selected dependencies. Either order works for the matched pair. For the Immersive Bodycam choice, let Light win over the GFY headlamp patch and disable obsolete standalone Light camera overrides. Keep any separately required animation patches in their intended positions. Verify their individual file conflicts after updating.
5. Check the MCM pages and your existing bindings before playing. Keep a pre-update save until you finish the checks below.

The Light update needs no new game or settings reset. Install dependencies first, including supported weapon registrations after UTLF. In the MO2 left pane, let the chosen Light integrations win. Check later compatibility overrides individually. Avoid a competing No Laser While ADS controller.

## Quick check

Try a tap, a double tap and a hold if you use One Key. Release a hold while paused and resume. With Unified, switch NVGs during a headlamp animation. Check that the old beam stays off. With GOAT, switch from gun to optic and detach the optic. Check holstering, reloading, battery changes and a save/load cycle.

## If something looks wrong

- **No beam** — Check power, the active weapon, attachment support and the selected laser source. Try ON to rule out an AUTO aiming restriction. An unavailable linked IR light stays dark.
- **Wrong beam or alignment** — Recheck the setup in both installers. Verify that the Light scripts win over their host files. Remove duplicate laser bridges from the active order. Keep separate animation fixes that your setup needs. If ALAO supplies `actor_effects.script`, verify headlamp timing before replacing it.
- **One key toggles twice** — Check for a duplicate Anomaly Torch binding. Clear it in One Key if needed. Restore the engine binding before removing One Key if you previously cleared it.

For a bug report, include the Light versions, FOMOD choices, weapon, optic, NVG state and steps to reproduce. Remove usernames, private paths and save data. [Report a problem](https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/issues)

## Remove or roll back

With the game closed, disable the new entries and restore the previous versions together with their compatible dependencies and overrides. Keep newer saves separately. Removing an external addon such as Scripted Lasers can affect saves. Use a pre-addon save if you roll it back.
