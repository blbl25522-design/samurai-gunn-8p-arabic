# Arabic UI: applied by patch8.py (exec'd with its rep/get/files in scope)
import json, re
import arabic_reshaper
from bidi.algorithm import get_display
HARAKAT = re.compile('[ً-ٰٟ]')
def vis(s):
    return get_display(arabic_reshaper.reshape(HARAKAT.sub('', s)), base_dir='R')
TR = json.load(open('artr.json', encoding='utf-8'))['vis']
V = {k: vis(v) for k, v in TR.items()}
def q(k):
    return '"' + V[k] + '"'

# font
fmap = json.load(open('exp/arfont.json', encoding='utf-8'))['map']
ar = fmap[63:]
rep('Object_SCREENCONTROL_Create_0', 'global.f_font = font_add_sprite(spr_font, 32, 0, 0);',
    'var _fm = "";\nfor (var _fc = 32; _fc <= 94; _fc++)\n{\n    _fm += chr(_fc);\n}\n_fm += "' + ar + '";\n'
    'global.f_font = font_add_sprite_ext(spr_font_ar, _fm, 1, 0);')

# label + value  ->  value + label (right-to-left)
files['Script_ArCat'] = 'return string(argument1) + argument0;\n'

def lit(name, eng, count=None):
    rep(name, '"' + eng + '"', q(eng), count)

t = 'Object_title_Step_0'
for k in ['START', 'OPTIONS', 'CONTROLS', 'CREDITS', 'QUIT', 'MODE: KILLS', 'MODE: LIVES',
          'TEAMS: OFF', 'TEAMS: ON', 'TEAM KILLS: ON', 'TEAM KILLS: OFF', 'PETALS', 'AUTO-CONFIG',
          'PLAYER 1', 'PLAYER 2', 'PLAYER 3', 'PLAYER 4', 'COMMON', 'UNCOMMON', 'VERSUS',
          'MASTER OF THE HOUSE', 'SHOWDOWN SHOGUN', 'SURVIVAL', 'CONTROLS AUTO-CONFIGURED']:
    lit(t, k, None)
rep(t, 'option[i] = "RETURN";', 'option[i] = ' + q('RETURN') + ';', None)
rep(t, 'var bloodModeSay = "BLOOD";', 'var bloodModeSay = ' + q('BLOOD') + ';')
for k in ['KILLS: ', 'LIVES: ', 'CAMERA LOCK: ', 'CONTROLLER RUMBLE: ']:
    rep(t, 'option[i] = "' + k + '";', 'option[i] = ' + q(k) + ';', None)
rep(t, 'option[i] += string(global.endpoints);', 'option[i] = string(global.endpoints) + option[i];')
rep(t, 'option[i] += "ON";', 'option[i] = ' + q('ON') + ' + option[i];', 2)
rep(t, 'option[i] += "OFF";', 'option[i] = ' + q('OFF') + ' + option[i];', 2)
rep(t, 'fullscreensay = "ON";', 'fullscreensay = ' + q('ON') + ';')
rep(t, 'fullscreensay = "OFF";', 'fullscreensay = ' + q('OFF') + ';')
s = get(t)
for k in ['BLOOD MODE: ', 'SOUND VOLUME: ', 'MUSIC VOLUME: ', 'FULLSCREEN: ', 'JOYSTICK MODE: ',
          'JUMP: ', 'SWORD: ', 'SHOOT: ', 'RETURN: ', 'UP: ', 'DOWN: ', 'LEFT: ', 'RIGHT: ', 'PLAYER ']:
    pat = re.compile(r'"' + re.escape(k) + r'" \+ (.+?);$', re.M)
    s, n = pat.subn(lambda m: 'ArCat(' + q(k) + ', ' + m.group(1) + ');', s)
    assert n > 0, k
s, n = re.subn(r'option\[i\] \+= ": " \+ (.+?);', r'option[i] = \1 + " :" + option[i];', s)
assert n == 5, n
for k in TR:
    if len(k) > 25:
        assert s.count('"' + k + '"') == 1, k
        s = s.replace('"' + k + '"', q(k))
files[t] = s

# pause menu (names are also compared, so replace everywhere consistently)
for n in ['Object_CONTROL_Other_4', 'Object_CONTROL_Step_1', 'Object_HUDDRAW_Step_1']:
    for k in ['CONTINUE', 'RESTART', 'LEVEL SELECT', 'CHARACTER SELECT', 'GO TO TITLE']:
        if '"' + k + '"' in get(n):
            lit(n, k, None)
h = 'Object_HUDDRAW_Step_1'
rep(h, '"PLAYER " + string(playerWhoPaused + 1)', 'ArCat(' + q('PLAYER ') + ', playerWhoPaused + 1)')
rep(h, '"LEVEL " + string(global.aiDifficulty)', 'ArCat(' + q('LEVEL ') + ', global.aiDifficulty)')
rep(h, 'winnerName + " WINS!"', '"!" + winnerName + " " + ' + q('WINS'))
rep('Object_title_Draw_0', '"PLAYER " + string(player + 1)', 'ArCat(' + q('PLAYER ') + ', player + 1)')

# join screen
j = 'Object_playerjoin_Draw_0'
for k in ['CHOOSE FACTION', 'TEAM', 'CHOOSE WEAPON', 'CHOOSE ANOTHER', 'KATANA', 'WAKIZASHI',
          'TANTO', 'GUN', 'BOMB', 'BAMBOO']:
    lit(j, k, None)
rep('Object_playerjoin_Other_10', '"#JOIN"', '"#' + V['JOIN'] + '"')
rep('Object_playerjoin_Other_10', '"#PRESS X"', '"#' + V['PRESS X'] + '"')
g = 'Script_getteamval'
for k in ['OTOMO', 'KUROSAWA', 'HIROSHIGE', 'HAYAO', 'KABUKI', 'NINJA', 'SUPER CRATE BOX', 'YUNG VENUZ', 'PENNY', 'SAWBONES', 'NIDHOGG', 'TOWERFALL']:
    lit(g, k, 1)
for k in ['STRETCH: ON', 'STRETCH: OFF']:
    lit('Object_title_Step_0', k, 1)
rep('Script_AutoConfig', '"NO CONFIGURATION"', q('NO CONFIGURATION'))

# end-of-round stats
st = 'Object_playerStatHUD_Other_10'
rep(st, 'strshow += " KILL";', 'strshow = ' + q('KILL') + ' + " " + strshow;')
rep(st, 'strshow += " KILLS";', 'strshow = ' + q('KILLS') + ' + " " + strshow;')
rep(st, 'strshow = " DEATH";', 'strshow = ' + q('DEATH') + ' + " ";')
rep(st, 'strshow = " DEATHS";', 'strshow = ' + q('DEATHS') + ' + " ";')
rep(st, 'string(max(0, deathIcons - 1)) + strshow', 'strshow + string(max(0, deathIcons - 1))')

# taller glyphs: wider line spacing in menus
td = 'Object_title_Draw_0'
rep(td, '            menuY += 9;', '            menuY += 12;')
rep(td, 'var optionBorder = 5;', 'var optionBorder = 3;')
rep(td, '            optionBorder = 4;', '            optionBorder = 3;')
rep(td, 'menuY + 1, 1, 1, 0, c_maroon, 1);', 'menuY + 4, 1, 1, 0, c_maroon, 1);', 2)
rep(td, 'draw_sprite(spr_selectionsword, 0, global.screenWidHalf - 16 - (strw / 2), menuY);', 'draw_sprite(spr_selectionsword, 0, global.screenWidHalf - 16 - (strw / 2), menuY + 3);')
rep(td, 'draw_sprite(spr_selectionsword, 1, global.screenWidHalf + (strw / 2), menuY);', 'draw_sprite(spr_selectionsword, 1, global.screenWidHalf + (strw / 2), menuY + 3);')
rep('Object_HUDDRAW_Step_1', '            yy += 9;\n        }\n    }\n}', '            yy += 12;\n        }\n    }\n}')
rep('Object_CONTROL_Other_4', '    yy += 9;\n}', '    yy += 12;\n}')

j = 'Object_playerjoin_Draw_0'
rep(j, 'yy = 39;', 'yy = 45;')
rep(j, 'y + yy + 7 + 9, false', 'y + yy + 11 + 12, false', 2)
rep(j, 'y + yy + 7, false', 'y + yy + 11, false', 2)
rep(j, 'yy += 9;', 'yy += 12;', 2)
