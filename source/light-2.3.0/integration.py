"""Generate Light adapters from verified local inputs. No installation side effects."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one source anchor: {old.splitlines()[0]}")
    return text.replace(old, new)


def between(text, start, end, replacement):
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Unexpected source between {start!r} and {end!r}")
    a = text.index(start)
    b = text.index(end, a)
    return text[:a] + replacement + text[b:]


def laser_sources(text):
    # Preserve the installed material invalidation logic verbatim, including
    # secondary optics. Only the power-selection policy belongs to Light.
    start = text.index("    if now < rescan_until")
    stop = text.index("\nend\n\n-- Forwards set_laser", start)
    selection = (HERE / "source_selection.lua").read_text(encoding="utf-8")
    selection = replace(selection, "    -- Insert upstream material refresh here.", text[start:stop])
    text = between(text, "-- Laser Settings' toggle feedback:", "local function pass_through_torch",
                   selection + "\n\n")
    text = between(text, "local function weapon_has_laser(wpn)", "local function any_laser(wpn)",
                   "local function weapon_has_laser(wpn)\n    return wpn and controller().light_has_gun_laser(wpn:section()) == true\nend\n\n")
    text = between(text, "local function set_saved_flag(id, on)", "-- This weapon's two lasers.", "")
    text = replace(text, "    if s.weapon and not gun then", """    -- Import the selected optic from older GOAT save records before gating output.
    if s.selected_scope == nil then s.selected_scope = s.scope == true end
    if s.weapon and not gun then""")
    text = replace(text, "local function patched_press(key)\n", """local function patched_press(key)
    if light_compat.owns_key(key) then return end
""")
    text = replace(text, "if held and held:id() == id then toggle_gun_laser(held) end",
                   "if held and held:id() == id and not light_compat.owns_key(key) then toggle_gun_laser(held) end")
    text = replace(text, "local function patched_release(key)\n", """local function patched_release(key)
    if light_compat.owns_key(key) then
        if key == laser_key() then
            RemoveTimeEvent("owc_laser_hold", "owc_laser_hold")
            handled_press = false
            controller().laser_change_state = false
        end
        return
    end
""")
    text = between(text, "    original_has_laser = api.has_laser", '    UnregisterScriptCallback("on_key_press"', "")
    text = between(text, "    -- Replaces Laser Settings", "    installed = true", "")
    text = replace(text, "set_laser_wrapped=%s", "light_present=%s")
    text = replace(text, "tostring(api and api.set_laser == patched_set_laser)", 'tostring(type(light_present) == "function")')
    text = between(text, "-- OWC-only laser input:", "local BLANK_TEXTURE",
                   "-- Light 2.3 integration. GOAT routes the beam and Light owns input and power.\n")
    for line in ('local TOGGLE_SETTLE_MS = 400 -- Laser Settings applies a toggle 100 ms later',
                 'local reconcile_after = 0', 'local original_has_laser', 'local original_set_laser',
                 'local switch_sound = sound_object("interface\\\\inv_torch")'):
        text = replace(text, line + "\n", "")
    # Return the capability snapshot with this decision. Never reuse it across frames.
    return replace(text, "    return s\nend", "    return s, gun, scope\nend")


def optimize_controller(text):
    # The scripted adapter already consults native capability before checking
    # the attachment. A negative result used to query the native config twice.
    text = replace(text, "return adapter and adapter.has_laser(section,native_has_laser) or native_has_laser(section)",
                   "if adapter then return adapter.has_laser(section,native_has_laser) end\n    return native_has_laser(section)")
    text = replace(text, '    laser_trace("setter", tostring(on_off)..":"..tostring(section))',
                   """    local diagnostic = light_compat.module("light_laser_diagnostics")
    if diagnostic and diagnostic.active() then
        diagnostic.sample("setter", tostring(on_off)..":"..tostring(section))
    end""")
    return text


def light_controller(text, goat):
    text = replace(text, "function light_has_laser(section)", """function light_has_gun_laser(section)
    local weapon = light_backends.weapon()
    local rail = light_compat.module("z_3dss_utlf_laser")
    if weapon and weapon:section() == section and rail and rail.has_laser(weapon) then return true end""")
    if not goat:
        return replace(text, "function light_has_gun_laser(section)", "function light_has_laser(section)")
    text = replace(text, "-- LIGHT REBUILD: synchronous intent setter", """function light_has_laser(section)
    if light_has_gun_laser(section) then return true end
    local weapon = light_backends.weapon()
    local goat = light_compat.module("owc_laser_controls")
    return weapon and weapon:section() == section and goat and goat.light_scope_available
        and goat.light_scope_available(weapon) == true or false
end

-- LIGHT REBUILD: synchronous intent setter""")
    text = replace(text, "if on_off~=0 and (not weapon or not light_has_laser(weapon:section()))",
                   "if on_off~=0 and (not light_backends.weapon_emission_ready(weapon) or not light_has_laser(weapon:section()))")
    text = replace(text, "    if adapter then adapter.present(light_output) end", """    local gun_output = light_output
    local goat = light_compat.module("owc_laser_controls")
    if goat and goat.light_present then gun_output = goat.light_present(weapon, light_output) end
    if adapter then adapter.present(gun_output) end""")
    text = replace(text, "function actor_effects.Hit_TorchToggle()\n", """function actor_effects.Hit_TorchToggle()
    local goat = light_compat.module("owc_laser_controls")
    if goat and goat.light_torch_passthrough and goat.light_torch_passthrough(light_backends.weapon()) then
        return TorchToggle()
    end
""")
    return text


def rail_profiles(text):
    text = replace(text, "    local function rail_profile(sec, p)", """    -- A retained registration pack can provide a complete integrated lamp on
    -- a gun whose optic accepts a rail light. UTLF supports one lamp per gun.
    local before_rail_profiles
    local function integrated(profile)
        return profile and (not profile.is_modular or profile.gamma_hybrid or profile.mode == "hybrid")
    end
    local function integrated_on(w)
        return w and before_rail_profiles and integrated(before_rail_profiles(w:section()))
    end
    local upstream_rail_gun = light.rail_gun
    function light.rail_gun(w)
        if integrated_on(w) then return false end
        return upstream_rail_gun(w)
    end
    local function rail_profile(sec, p)
        if integrated(p) then return p end""")
    text = replace(text, "        local profile_for_section = utlf_registry.profile_for_section",
                   "        local profile_for_section = utlf_registry.profile_for_section\n        before_rail_profiles = profile_for_section")
    text = replace(text, "    function light.install_default(w, sec, opts)\n",
                   "    function light.install_default(w, sec, opts)\n        if integrated_on(w) then return false end\n")
    return replace(text, "    function light.attach(w, item, opts)\n",
                   '    function light.attach(w, item, opts)\n        if integrated_on(w) then return nil, "This weapon already has an integrated light" end\n')


def utlf_laser(text):
    return replace(text, "        if control.saved_lasers then control.saved_lasers[last_weapon]=false end",
                   "        -- A model/weapon change drops the old emission. Light retains per-weapon intent.")
