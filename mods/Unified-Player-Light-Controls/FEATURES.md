# Unified Player Light Controls

## Set your light modes

Use **Light Linking** in MCM to pair white and IR devices with NVG state. Keep them separate if you want independent switching. Headlamps support OFF and ON. Supported weapon lights and lasers also offer AUTO. A linked IR device that cannot emit stays dark.

## Switch laser sources

With GOAT, select the gun or optic for a single active beam. Removing an attachment clears its output while retaining your saved mode. GOAT manages attachments, materials and batteries. Add One Key to see the active source in its Quick Menu.

Borksy Laser Settings retains control of beam appearance. Native / G2X headlamps use their own beam settings. Soy Adjustable adds its own tuning.

The gesture and Quick Menu controls below require One Key Light.

## One Key gestures and profiles

Assign tap, double tap, hold and momentary hold to the base key or to an enabled Alt, Ctrl or Shift group. Use one modifier at a time. Apply changes and reopen **Controls** to refresh the group rows. The **Anomaly Torch Binding** page lets you clear or restore the engine binding if a tap toggles the headlamp twice.

Momentary Hold replaces only Hold on that route. It starts after the Hold Threshold (300 ms by default). Choose Weapon Light, Weapon Light + Laser, Laser, White Light or IR. The generic weapon actions follow your NVG state. Releasing restores your previous lighting. Changing NVG state or losing the device cancels a temporary hold. Release the key and hold again to start a new one. Temporary headlamps and IR lasers are outside this feature.

The Quick Menu has three profiles with configurable order, visibility, icons, accent colors and 25 themes. Profiles leave your bindings alone. Enable movement while the menu is open if you want to keep moving. You can cycle a device mode, use the two-step menu or enable right-click to switch between OFF and the previous ON or AUTO setting. Battery indicators depend on the device. Text remains available if the icons fail to load.

## Unified modes and linking

- **OFF** keeps the device dark. **ON** needs equipment, power and a valid weapon or headlamp state.
- **AUTO** follows aim restrictions on supported weapon lights and lasers. Use the ADS or canted-sight restrictions if desired. A selected AUTO mode can have no visible beam. The aim restriction pauses drain while it hides the beam.
- Headlamps use **OFF / ON**. In **Light Linking**, link white and IR channels to NVGs or keep the channels separate. The linked route chooses white with NVGs stowed and IR with NVGs deployed. If IR is unavailable, the linked device stays dark.
- **Headlamp** and **Weapon Light** use the linked routes. Explicit white and IR actions select that channel directly. The two channels share one emitter and keep separate tuning. Laser modes can follow the weapon and tuning can follow a weapon family.
- MGI launchers and Better Beef’s NVG tuning are optional. Native / G2X headlamps use their own beam settings. Soy Adjustable adds its own controls.

## During play

Reloading and inspecting a supported weapon can keep its light active. Opening inventory or the PDA can also retain the light while the weapon attachment remains valid. Holstering suspends output. FDDA still owns animation timing on supported setups. Scripted Lasers 0.2 uses Laser Settings 2.7 for the beam appearance.

[Choose your setup](COMPATIBILITY.md) · [Install and check](INSTALL.md)
