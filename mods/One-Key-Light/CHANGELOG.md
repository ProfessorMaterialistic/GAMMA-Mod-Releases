# One Key Light changelog

## 2.3.1 · December 27, 2026

GOAT Beta 3.2 can now read which laser is actually shining. A saved ON setting no longer counts as a visible beam when aiming or AUTO suppresses it. The IR headlamp uses the Bodycam visual camera pose when available and keeps the previous fallback otherwise.

## 2.3.0 · December 19, 2026

Releasing the key while paused clears a pending hold. A completed double tap leaves the Quick Menu ready for the next gesture. Optional notices explain blocked actions. The menu can identify a lit gun or optic laser with GOAT.

The stable promotion updates the version labels in MO2, MCM and supported MGI pages. RC2 gameplay and bindings are unchanged.

Both installers add the optional Soy GFY Immersive Bodycam alignment alongside Classic and rail integrations. GOAT can use one gun or optic beam at a time. A weapon with an integrated light keeps that light when a rail becomes available.

[Source changes](MODIFICATIONS.md)

## Previous releases

The instructions below describe older versions. Use the [2.3.0 install guide](INSTALL.md) for current options.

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

## Earlier releases

# Light controls 2.2.2

Fixes light commands being ignored while a disabled modifier is held, such as
Shift for sprinting. Normal Tap, Double Tap, Hold and Momentary Hold now remain
available. Explicitly enabled modifier bindings still take priority, including
actions set to None. Saved settings and bindings are preserved.

MCM now includes a short sprinting note: disable Shift Actions to use your normal
controls while holding Shift. If Shift is also your active Quick Menu shortcut,
change its modifier or disable that shortcut. The existing shortcut remains
available when all modifier action groups are disabled.

Retains 2.2.1 reload/animation continuity, headlamp animations, sounds, laser fixes,
NVG linking and temporary-state restoration. No laser/SSS or engine changes.
Unified is provided as a matched 2.2.2 package; its gameplay scripts are unchanged.

Validation: 156 automated Lua 5.1/LuaJIT checks passed on the sprint-fix candidate.
The final MCM help and stable packages pass additional focused checks. The owner
authorized publication; the sprint fix has NOT yet been verified in-game.

## Updating

Save and close GAMMA/MO2. Install the new archives as separate mods, retaining
the previous pair for rollback. If using both mods, update both to 2.2.2 and keep
matching FOMOD backend/integration choices and existing load-order positions.
Select only installed integrations. Keep your settings; no new game/reset needed.
Requirements, credits and licenses are unchanged. Full installation details:
https://github.com/ProfessorMaterialistic/GAMMA-Mod-Releases/tree/main/mods

Check light gestures and the quick menu while sprinting, then Momentary Hold
release/cancel, NVG linking, headlamp animation, clicks and reload continuity.
To roll back, close the game/MO2, disable the new pair and re-enable the old pair.

## Previous releases

# Light controls 2.2.1

Weapon lights now stay available during reloads, inspection, misfire clearing and
supported fire-mode/launcher switching. These in-hand animations previously could
briefly detach the light and recreate it afterward.

Inventory/PDA keeps the light where the same equipped weapon and attachment remain
valid. Actual holstering or replacement with a non-weapon HUD item still uses the
framework's normal suspension and recovery. Fully holstered illumination is not
introduced. AUTO still follows its aiming policy; OFF stays OFF.

All 2.2.0 controls are retained: Tap, Double Tap, Hold, Momentary Hold, modifiers,
radial profiles/themes, NVG linking, saved modes and existing sounds/animations.
Laser controller, SSS settings, shader behavior and existing laser fixes are unchanged.
This update does not claim to fix a separately reported laser-not-turning-on issue.

The owner confirmed the installed matched 2.2.1-rc.1 pair works correctly on
October 25, 2026. Stable 2.2.1 changes version labels and documentation only.
112 focused Lua 5.1/LuaJIT checks passed on the candidate. Other weapon/engine
combinations are not universally certified.

If using both Light mods, update both to 2.2.1 and keep matching installer choices.
Save and close the game/MO2 before updating. Keep your existing settings, bindings
and a pre-update save. No new game or settings reset is required by this patch.

## Previous releases

# Light controls 2.2.0

Momentary Hold now keeps Tap and Double Tap available. Hold the key past the
existing Hold Threshold to activate temporary lighting; release to restore the
previous state. Only normal Hold on that modifier route is replaced. Choose
None to restore normal Hold. Short taps never briefly activate a temporary light.

## What's new

- Independent None / Alt / Ctrl / Shift routes, with grouped modifier controls.
- Separate Enable Alt Actions, Enable Ctrl Actions and Enable Shift Actions.
  Apply and reopen Controls to show or hide rows; disabled groups keep bindings.
- Clear device names: Headlamp and Weapon Light are linked actions. Explicit
  White Light and IR actions select a particular channel.
- Momentary Weapon Light, Weapon Light + Laser, Laser, White Light and IR choices.
  No temporary headlamp choices and no temporary entries in Tap/Double Tap lists.
- Existing ON/OFF sounds play once per changed device on momentary activation
  and normal release; holding the key does not repeat the sound.
- Quick Menu profiles, per-action visibility/order/icons, custom accent color,
  25 themes, existing animations, saved modes and native MCM Apply/Cancel.
- Retained per-weapon laser behavior and slot-change output bookkeeping fix.

Generic temporary weapon choices use White with NVGs up and IR with NVGs down,
without changing saved linking. Explicit White/IR choices retain their route.
Changing NVG state cancels the active hold; release and hold again to restart.
The combined choice uses the supported visible laser, not an IR laser.

Existing saved temporary Tap/Double bindings remain active until reassigned;
a help line identifies a legacy binding that is no longer offered in the list.
A newer explicit command takes precedence over restoring an older light state.

## Acceptance

The owner confirmed the matched rc.7 pair works correctly, including the sound
fix, on October 24, 2026. Version 2.2.0 preserves that gameplay code; promotion
changes version labels and release documentation only. The 90 focused Lua 5.1 /
LuaJIT checks also pass. This does not certify every engine, weapon or optional
configuration. No engine binary or complete dependency is bundled.

The earlier separate report of a permanently visible laser has no confirmed
renderer-level cause. The verified slot bookkeeping correction is retained;
the optional bounded laser diagnostic is off by default and never saved.

## Previous releases

# 2.1.2 — October 19, 2026

- Keep weapon lights available through supported aim-start/end states.
- Preserve OFF/ON/AUTO, firing, UTLF 1.0.2, suspension and battery behavior.
- Promote the owner-accepted matched RC pair; no speculative headlamp change.

# 2.1.1 — October 14, 2026

- Official UTLF 1.0.2 compatibility: input/battery rebase, Unified item tuning
  rebase and obsolete White/IR replacement-call removal.
- Upstream HUD/light-pose ownership retained; previous firing fix, AUTO policies,
  family persistence, controls and installer choices preserved.
- Promoted owner-accepted RC with version-label/documentation changes only.
- Real clone attachment/battery transfer and universal beam/magnifier coverage
  remain documented limitations. Older release notes below are historical.

# Changes from 2.0 to 2.1.0

- Preserve weapon flashlight emission during idle, primary fire and secondary fire
  states. Semi-auto shots no longer trigger Light's OFF/detach/recreate cycle.
- Reconcile meaningful availability changes instead of each idle/fire transition.
  Generated UTLF IR activation/recovery uses the same firing availability gate.
- Owner reports all ten gameplay tests PASS, including laser ON/AUTO and concurrent
  flashlight/laser. No separate laser shader rewrite was needed or performed.
- Coordinated 2.1.0 MCM/GUI labels, FOMOD metadata, delivery docs and archive names.

Existing gestures, radial modes/themes, native MCM navigation, linking, IR fail-dark,
headlamp animations/sounds, power/battery behavior and AUTO policies are preserved.
Headlamps remain OFF/ON; weapon/laser AUTO remains conditional on capabilities.

Final distribution adds scoped license notices and portable corresponding source.
Runtime and asset bytes are unchanged from the accepted 2.1.0 review packages.

## Historical 2.0 record

# One Key Light changelog

## 2.0 - accepted development build; public release pending

- Tap / Double Tap / Hold and Quick Light Menu with independent standalone OFF/ON controls.
- Unified integration for supported AUTO modes and explicit shared NVG linking; gesture assignments do not silently change links.
- Native MCM Controls / Quick Menu / Anomaly Torch Binding / Compatibility pages.
- Binary headlamp behavior, existing animations and backend switch sounds without duplicate retry feedback.
- Configurable radial modes, themes/icons/labels, real battery/availability information and text fallback.
- Explicit persistent vanilla Torch clear/restore with conflict protection.

Owner acceptance recorded 2026-10-01; TESTED / FINAL-FOR-NOW applies to the accepted setup. Other configurations are not implicitly certified. No repository release or tag exists yet; earlier development/package labels are not public version history.

## 2026-10-04 documentation reconciliation

Verified unchanged tested runtime and installer choices; clarified dependency sources, update/removal and release hold. Showcase recording complete; Discord posting pending. No 2.0 tag, public archive or gameplay change.
