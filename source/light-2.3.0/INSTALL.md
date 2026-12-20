# Light 2.3.0

Install One Key for gestures and the quick menu, Unified for automatic modes and linking, or both at this exact version with matching installer choices. Existing bindings, save keys and MCM pages are retained.

One Key cancels a pending hold when you release the key while paused. Unified prevents a delayed headlamp animation from switching white light back on after a linked switch to infrared. One Key can show what blocked an action and whether an active GOAT laser comes from the gun or optic. Toggle the notices in **Quick Menu → Show locks and blocked action notices**.

The stable build keeps the same gameplay as RC2 and updates the version labels. The author confirmed gestures, linking, headlamp operation, gun and optic lasers, white and IR switching, and weapon return after grenades in game on one custom setup with both RC2 mods. That setup used GOAT, the optional Immersive Bodycam alignment and both IR choices. The player's extra weapon, trade, texture and grenade patches are outside this build. Other combinations still need gameplay checks.

## Requirements and setup

Start with GAMMA, MCM and GAMMA 3D PDA and Headlamp Animations. Match the headlamp and IR choices to your installed addons. Choose Native / G2X or standard Soy Adjustable Headlamps 1.0 unless you have the Bodycam setup below.

The optional **Soy Adjustable Headlamps 1.0 with Immersive Bodycam** choice uses the alignment from Soy's Adjustable Headlamps - GFY Patch. It needs Soy Adjustable 1.0, GFY with applicable GAMMA patches, Immersive Bodycam and the GFY patch installed with its Immersive Bodycam option. Let Light provide the merged `adjustable_flashlight.script`. The owner used Immersive Bodycam 2.1.1.

- Classic uses UTLF 1.0.2 for weapon lights. Select the laser option only with Laser Settings 2.7. It reduces duplicate capability checks and avoids preparing traces while diagnostics are idle. Use it without GOAT.
- The 3DSS variant adds modular laser detection with 3DSS 5.06, UTLF 1.0.3 and Borksy Laser Settings 2.7.
- The GOAT variant also needs GAMMA Overhaul for Attachable Tacticoolness Beta 3.1 and its dependencies. It routes one beam to the gun or optic and keeps attachment selection separate from saved power. GOAT handles battery changes. Use Scripted Lasers 0.2 for its attachment types.

## Install, check and roll back

With the game closed, install into fresh MO2 folders in a separate test setup. Keep each dependency's normal order. Let these packages win their shared script conflicts over the selected dependencies. Disable older Light versions and obsolete Light overrides, including any separate GOAT laser bridge. Use 2.3.0 for both mods. Keep old releases disabled.

Check a hold across pause and resume, switch NVGs while a white light is turning on, and inspect the laser label after detaching an optic. Also check gestures, AUTO under aim, holstering, reload, charge transfer and save/load. Other versions, attachment packs and visual placement are unverified.

To undo, disable the new packages and restore the older pair, its matching dependencies and previous overrides together. Keep your saves and settings. Keep the credits and license notices with their components. The GOAT, 3DSS and Soy GFY integrations carry permission for the included scripts. The original authors retain their rights over the underlying addons.
