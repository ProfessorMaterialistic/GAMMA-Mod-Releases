-- GOAT owns beam materials and source selection. Light supplies the realized
-- output after AUTO, ADS, animation and momentary gating. Never copy a transient
-- output into the weapon's saved power or its per-instance mode.
function light_scope_available(wpn)
    return scope_has_laser(wpn) == true
end

function light_torch_passthrough(wpn)
    return is_owc_weapon(wpn) and laser_key() ~= bind_to_dik(key_bindings.kTORCH)
end

function light_present(wpn, enabled)
    if not is_owc_weapon(wpn) then return enabled end
    local s, gun_available, scope_available = state_of(wpn)
    if not scope_available then s.selected_scope = false end
    local use_scope = scope_available and (s.selected_scope or not gun_available)
    s.scope = enabled and use_scope == true
    s.weapon = enabled and not s.scope and gun_available == true
    local now, id = time_global(), wpn:id()
    -- Insert upstream material refresh here.
    return s.weapon
end

local function requested()
    local unified = light_compat.controller()
    if unified then return unified.get_mode("laser") ~= 0 end
    return light_backends.requested("laser")
end

local function toggle_gun_laser(wpn)
    local s, _, scope_available = state_of(wpn)
    if s.selected_scope and scope_available and requested() then return end
    s.selected_scope = false
    light_compat.manual("laser")
end

local function toggle_scope_laser(wpn)
    local s, gun_available = state_of(wpn)
    local active = requested()
    if active and (s.selected_scope or not gun_available) then
        light_compat.select("laser", false)
        return
    end
    s.selected_scope = true
    if active then
        -- Switching source while AUTO is suppressed must keep it suppressed.
        local laser = controller()
        laser.set_laser(laser.light_emitting() and 1 or 0, wpn:section())
        laser.light_feedback(true,true)
    else
        light_compat.select("laser", true)
    end
end
