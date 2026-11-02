"""Narrow generated Laser Settings integration; no import-time writes."""
from tactical_patch import replace


def laser(source):
    declaration='\n-- LIGHT REBUILD: synchronous intent setter'
    source=replace(source,declaration,'''
-- Preserve native capability independently of upstream's section-only monkey patch.
local native_has_laser=has_laser
function light_has_laser(section)
    local adapter=light_compat.module("light_scripted_lasers")
    return adapter and adapter.has_laser(section,native_has_laser) or native_has_laser(section)
end
'''+declaration)
    source=source.replace('section and has_laser(section)','section and light_has_laser(section)')
    source=source.replace('if not has_laser(section) then','if not light_has_laser(section) then')
    source=replace(source,'if not (section and light_has_laser(section)) then return end',
                   'if not (section and light_has_laser(section)) then set_laser(0);return end')
    source=replace(source,'    light_output=on_off~=0','''    local weapon=light_backends.weapon()
    if on_off~=0 and (not weapon or not light_has_laser(weapon:section())) then on_off=0 end
    light_output=on_off~=0
    local adapter=light_compat.module("light_scripted_lasers")
    if adapter then adapter.present(light_output) end''')
    return source
