# Samurai Gunn 1: 8 players + per-player colours + unlocks.
# Reads decompiled GML from dump/CodeEntries, writes patched copies to mod/.
import os, re, sys
SRC = "dump/CodeEntries"
DST = 'mod'
os.makedirs(DST, exist_ok=True)
files = {}

def get(name):
    if name not in files:
        files[name] = open(os.path.join(SRC, f'gml_{name}.gml'), encoding='utf-8').read()
    return files[name]

def rep(name, old, new, count=1):
    s = get(name)
    n = s.count(old)
    if count is not None and n != count:
        sys.exit(f'{name}: expected {count} of {old!r}, found {n}')
    files[name] = s.replace(old, new)

def loops(name, var, count):
    rep(name, f'for ({var} = 0; {var} <= 3; {var}++)', f'for ({var} = 0; {var} <= 7; {var}++)', count)

# ---------- globals / init ----------
n = 'Object_SCREENCONTROL_Create_0'
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)', 6)
rep(n, 'for (i = 0; i <= 4; i++)', 'for (i = 0; i <= 10; i++)')
rep(n, 'global.pteam[i] = i;', 'global.pteam[i] = i % 5;')
rep(n, 'global.teamno = 4;', '''global.teamno = 9;
global.pcolor[0] = make_color_rgb(232, 40, 40);
global.pcolor[1] = make_color_rgb(60, 130, 255);
global.pcolor[2] = make_color_rgb(60, 220, 60);
global.pcolor[3] = make_color_rgb(255, 220, 40);
global.pcolor[4] = make_color_rgb(255, 140, 20);
global.pcolor[5] = make_color_rgb(190, 80, 255);
global.pcolor[6] = make_color_rgb(40, 230, 230);
global.pcolor[7] = make_color_rgb(255, 110, 200);
global.pcolor[8] = c_white;''')
rep(n, 'SaveLoadSettings(0);\n', 'SaveLoadSettings(0);\nif (file_exists("windowed.txt"))\n{\n    global.fullScreenMode = 0;\n    window_set_fullscreen(false);\n}\n')

for n in ('Script_ButtonInit', 'Script_ButtonUpdate'):
    rep(n, 'for (p = 0; p <= 4; p++)', 'for (p = 0; p <= 8; p++)')
rep('Script_InitPlayerStats', 'for (i = 0; i <= 4; i++)', 'for (i = 0; i <= 10; i++)')

n = 'Script_AutoConfig'
rep(n, 'onGamePad <= 3', 'onGamePad <= 11')
rep(n, 'while (playerSet <= 3)', 'while (playerSet <= 7)')
rep(n, '    players++;\n    playerSet = i;', '    if (i > 7)\n    {\n        break;\n    }\n    players++;\n    playerSet = i;')
rep(n, 'playerSet = players;', 'playerSet = min(players, 8);')
rep(n, '''    if (global.joystickMode == 1)
    {
        global.KJump[playerSet] = 32769;''', '''    if (global.joystickMode == 0 && global.KJump[playerSet] == 112)
    {
        global.jid[playerSet] = onGamePad;
        global.usejoystick[playerSet] = 1;
        global.KJump[playerSet] = 1;
        global.KSword[playerSet] = 0;
        global.KGun[playerSet] = 2;
        global.KBack[playerSet] = 3;
        global.configName[playerSet] = "GAMEPAD (" + string(onGamePad + 1) + ")";
        global.configStyle[playerSet] = 15;
    }
    if (global.joystickMode == 1)
    {
        global.KJump[playerSet] = 32769;''')

# ---------- AI slot 4 -> 8 ----------
n = 'Script_charstart'
rep(n, '    p = 4;', '    p = 8;')
rep(n, 'global.jid[p] = 4;', 'global.jid[p] = 8;')
rep('Script_PlayerInit', 'if (p >= 4)', 'if (p >= 8)')
rep('Script_setrumble', 'tempp <= 3', 'tempp <= 7')
n = 'Object_reviverghost_Step_0'
rep(n, 'living[3] = 0;', 'living[3] = 0;\n        living[4] = 0;\n        living[5] = 0;\n        living[6] = 0;\n        living[7] = 0;\n        living[8] = 0;')
rep(n, 'if (p == 4)', 'if (p == 8)')

n = 'Object_CONTROL_Other_4'
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)', 4)
rep(n, 'ds_grid_create(2, 4)', 'ds_grid_create(2, 8)')
rep(n, 'global.playing[4] = 1;', 'global.playing[8] = 1;')
rep(n, 'global.plives[4]', 'global.plives[8]', 2)

n = 'Object_CONTROL_Step_0'
rep(n, 'global.plives[4]', 'global.plives[8]', 3)
rep(n, 'global.pdeaths[4]', 'global.pdeaths[8]', 1)
rep(n, 'playerAs <= 3', 'playerAs <= 7')
rep(n, 'playerCheck <= 3', 'playerCheck <= 7')
rep(n, 'other.p <= 3', 'other.p <= 7', None)
rep(n, '(p != 4 || (p == 4 && killerp != 4))', '(p != 8 || (p == 8 && killerp != 8))')
rep(n, 'killerp <= 3', 'killerp <= 7', 2)
rep(n, 'pc <= 3', 'pc <= 7')
rep(n, 'for (_p = 0; _p <= 3; _p++)', 'for (_p = 0; _p <= 7; _p++)', 2)
rep(n, 'pCheck <= 3', 'pCheck <= 7')
rep(n, 'for (c = 0; c <= 3; c++)', 'for (c = 0; c <= 7; c++)')
rep(n, 'for (var i = 0; i <= 3; i++)', 'for (var i = 0; i <= 7; i++)', 2)
rep(n, 'ds_grid_create(2, 4)', 'ds_grid_create(2, 8)', 2)
rep(n, 'for (var yy = 0; yy <= 3; yy++)', 'for (var yy = 0; yy <= 7; yy++)', 2)
rep(n, 'for (v = 0; v <= 3; v++)', 'for (v = 0; v <= 7; v++)')
rep(n, 'for (var yy = 1; yy <= 3; yy++)', 'for (var yy = 1; yy <= 7; yy++)')
rep(n, 'for (a = 0; a <= 3; a++)', 'for (a = 0; a <= 7; a++)')
rep(n, 'global.points[killer] > 0 && killer <= 3', 'global.points[killer] > 0 && killer <= 9')

# spawn: allow two players per spawn point when there are not enough
SPAWN_OLD = '''                    target = instance_find(spawn, floor(random(instance_number(spawn))));
                    var _taken = target.taken;
                    while (_taken == 1)
                    {
                        target = instance_find(spawn, floor(random(instance_number(spawn))));
                        _taken = target.taken;
                    }
                    with (target)
                    {
                        taken = 1;
                        with (instance_create(x + 8, y + 8, char))'''
SPAWN_NEW = '''                    var _minTaken = 999;
                    with (spawn)
                    {
                        if (taken < _minTaken)
                        {
                            _minTaken = taken;
                        }
                    }
                    target = instance_find(spawn, floor(random(instance_number(spawn))));
                    var _taken = target.taken;
                    while (_taken > _minTaken)
                    {
                        target = instance_find(spawn, floor(random(instance_number(spawn))));
                        _taken = target.taken;
                    }
                    with (target)
                    {
                        var _sox = 0;
                        if (taken > 0)
                        {
                            _sox = 12 * taken;
                            if (collision_point(x + 8 + _sox, y + 8, wall, 1, 1))
                            {
                                _sox = -_sox;
                            }
                            if (collision_point(x + 8 + _sox, y + 8, wall, 1, 1))
                            {
                                _sox = 0;
                            }
                        }
                        taken += 1;
                        with (instance_create(x + 8 + _sox, y + 8, char))'''
rep(n, SPAWN_OLD, SPAWN_NEW)

rep('Object_CONTROL_Step_1', 'for (p = 0; p <= 3; p++)', 'for (p = 0; p <= 7; p++)')
rep('Object_levelselect_Step_0', 'for (var p = 0; p <= 3; p++)', 'for (var p = 0; p <= 7; p++)')
# unlock every AI difficulty
rep('Object_levelselect_Step_0', '''                global.maxDifficulty = ds_grid_get(global.levelDifficultyGrid, global.levelx, global.levely);
                global.aiDifficulty = global.maxDifficulty;''', '''                global.maxDifficulty = 5;
                global.aiDifficulty = max(1, ds_grid_get(global.levelDifficultyGrid, global.levelx, global.levely));''')

n = 'Object_SCREENCONTROL_Step_1'
rep(n, 'repeat (4)\n    {\n        gamepad_set_vibration', 'repeat (8)\n    {\n        gamepad_set_vibration')
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)', 3)
rep(n, 'for (a = 0; a <= 3; a++)', 'for (a = 0; a <= 7; a++)')

n = 'Script_EndGameCheck'
rep(n, 'for (yy = 0; yy <= 3; yy++)', 'for (yy = 0; yy <= 7; yy++)')
rep(n, 'for (pcount = 0; pcount <= 3; pcount++)', 'for (pcount = 0; pcount <= 7; pcount++)', 2)
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)', 2)
rep(n, 'global.plives[4]', 'global.plives[8]', 2)
rep('Script_ShowdownCheck', 'for (var i = 0; i <= 3; i++)', 'for (var i = 0; i <= 7; i++)', 4)

n = 'Object_title_Step_0'
rep(n, 'for (p = 0; p <= 3; p++)', 'for (p = 0; p <= 7; p++)')
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)', 7)
# controls menu: players 5-8
rep(n, '''    global.code[i] = "pconfig4";
    vertSpace[i] = 4;
    i++;''', '''    global.code[i] = "pconfig4";
    i++;
    for (var _cp = 4; _cp <= 7; _cp++)
    {
        option[i] = "PLAYER " + string(_cp + 1);
        if (global.configName[_cp] != "")
        {
            option[i] += ": " + global.configName[_cp];
        }
        global.code[i] = "pconfig" + string(_cp + 1);
        i++;
    }
    vertSpace[i - 1] = 4;''')
rep(n, '''                case "pconfig4":
                    snd_play(169);
                    menu = 2;
                    player = 3;
                    select = 1;
                    break;''', '''                case "pconfig4":
                    snd_play(169);
                    menu = 2;
                    player = 3;
                    select = 1;
                    break;
                case "pconfig5":
                case "pconfig6":
                case "pconfig7":
                case "pconfig8":
                    snd_play(169);
                    menu = 2;
                    player = real(string_char_at(global.code[select], 8)) - 1;
                    select = 1;
                    break;''')
n = 'Object_title_Draw_0'
rep(n, 'for (var i = 0; i <= 3; i++)', 'for (var i = 0; i <= 7; i++)', 2)

# ---------- HUD: 8 tally positions, coloured by player ----------
n = 'Object_HUDDRAW_Step_1'
rep(n, 'global.plives[4]', 'global.plives[8]', 2)
rep(n, 'for (var pl = 0; pl <= 3; pl++)\n    {\n        if (global.playing[pl] == 1)\n        {\n            p = pl;\n            getteamval();',
    '''for (var pl = 0; pl <= 7; pl++)
    {
        var _ci = pl % 4;
        var _in = 0;
        if (pl >= 4)
        {
            _in = 30;
        }
        side = 1;
        vside = 1;
        xx = 8 + _in;
        yy = 8;
        if ((_ci % 2) == 1)
        {
            side = -1;
            xx = global.screenWid - 8 - _in;
        }
        if (_ci >= 2)
        {
            vside = -1;
            yy = global.screenHei - 8;
        }
        if (global.playing[pl] == 1)
        {
            p = pl;
            getteamval();
            if (global.noteams == 1)
            {
                tcolor = global.pcolor[pl];
            }''')
rep(n, '''        xx += (global.screenWid - 16);
        side *= -1;
        if (xx > global.screenWid)
        {
            xx = 8;
            yy += (global.screenHei - 16);
            vside *= -1;
        }
''', '')

# ---------- end-of-round stats: 2 columns when more than 4 ----------
n = 'Object_playerStatHUD_Other_10'
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)')
rep(n, '            y = 60 * (place - 1);', '''            y = 60 * (place - 1);
            if (global.playersThisRound > 4 && place > 4)
            {
                y = 60 * (place - 5);
                x += 210;
            }''')

# ---------- player colour marker above every samurai ----------
n = 'Object_char_Draw_0'
s = get(n)
files[n] = s + '''
if (p <= 7 && ai == 0 && dead == 0)
{
    var _mc = global.pcolor[p];
    var _my = (y - 14) + yoff;
    draw_set_color(c_black);
    draw_triangle(x - 5, _my - 2, x + 5, _my - 2, x, _my + 4, false);
    draw_set_color(_mc);
    draw_triangle(x - 3, _my - 1, x + 3, _my - 1, x, _my + 2, false);
}
'''

# ---------- join screen: 8 panels (4 x 2), 80 px wide ----------
n = 'Object_joincontrol_Create_0'
rep(n, 'for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)')
rep(n, '''with (instance_create(160, 120, playerjoin))
{
    p = 3;
    dir = 315;
    event_user(0);
}''', '''with (instance_create(160, 120, playerjoin))
{
    p = 3;
    dir = 315;
    event_user(0);
}
for (var _np = 4; _np <= 7; _np++)
{
    with (instance_create(0, 0, playerjoin))
    {
        p = _np;
        dir = choose(45, 135, 225, 315);
        event_user(0);
    }
}
with (playerjoin)
{
    image_xscale = 0.5;
}''')
# re-detect controllers whenever the select screen opens and the pad count changed
files['Script_PadCount'] = '''var _n = 0;
if (global.joystickMode == 0)
{
    joy_find();
    _n = joy_count();
}
else
{
    var _m = gamepad_get_device_count();
    for (var _i = 0; _i < _m; _i++)
    {
        if (gamepad_is_connected(_i))
        {
            _n++;
        }
    }
}
return _n;
'''
rep('Object_SCREENCONTROL_Create_0', 'global.oldNoTeams = global.noteams;', 'global.lastPadCount = -1;\nglobal.oldNoTeams = global.noteams;')
rep('Object_joincontrol_Create_0', 'fastCount = 0;', '''if (global.joystickMode == 1 && PadCount() == 0 && os_type == os_windows)
{
    global.joystickMode = 0;
    if (global.ljoyInitialized == 0)
    {
        joy_init();
    }
    joy_find();
    if (joy_count() == 0)
    {
        global.joystickMode = 1;
    }
}
var _pc = PadCount();
if (_pc != global.lastPadCount)
{
    global.lastPadCount = _pc;
    if (_pc > 0)
    {
        AutoConfig();
    }
}
fastCount = 0;''')
n = 'Object_joincontrol_Step_0'
rep(n, 'for (var _p = 0; _p <= 3; _p++)', 'for (var _p = 0; _p <= 7; _p++)', 3)
rep(n, 'for (p = 0; p <= 3; p++)', 'for (p = 0; p <= 7; p++)')

n = 'Object_playerjoin_Step_0'
rep(n, '''var xxstart = (global.screenWid / 2) - 80;
x = xxstart;
y = (global.screenHei / 2) - 60.5;
var _xx = 0;
var _yy = 0;
repeat (p)
{
    _xx += 160;
    if (_xx > 160)
    {
        _xx = 0;
        _yy += 120;
    }
}
x += (_xx - 80);
y += (_yy - 60);''', '''image_xscale = 0.5;
x = ((global.screenWid / 2) - 160) + ((p % 4) * 80);
y = ((global.screenHei / 2) - 120.5) + (floor(p / 4) * 120);''')
rep(n, 'with (instance_create(x + 80, y + 80, char))', 'with (instance_create(x + 40, y + 80, char))')
rep(n, '''        if (global.pteam[p] < 0 || global.pteam[p] >= 5)''', '''        if (global.pteam[p] < 0 || global.pteam[p] > global.teamno)''')

n = 'Object_playerjoin_Draw_0'
s = get(n)
s = s.replace('draw_sprite(sprite_index, image_single, x + lengthdir_x(len, dir), y + lengthdir_y(len, dir));',
              'draw_sprite_ext(sprite_index, image_single, x + lengthdir_x(len, dir), y + lengthdir_y(len, dir), 0.5, 1, 0, c_white, 1);')
s = s.replace('for (i = 0; i <= 3; i++)', 'for (i = 0; i <= 7; i++)')
s = s.replace('x + 80', 'x + 40').replace('(x + 72) - 8', '(x + 40) - 16').replace('x + 72', 'x + 32')
s = s.replace('x + 13', 'x + 3').replace('x + 147', 'x + 77').replace('x + 12', 'x + 2')
s = s.replace('x + 40 + 24', 'x + 40 + 22').replace('(x + 40) - 24', '(x + 40) - 22')
# fitted text for the narrow panels
s = s.replace('draw_text(x + 40,', 'DrawFit(x + 40,')
# player colour tag
s = s.replace('DrawFit(x + 40, y + 20, "P" + string(p + 1));',
              'draw_set_color(global.pcolor[p]);\n        DrawFit(x + 40, y + 20, "P" + string(p + 1));\n        draw_set_color(c_white);')
files[n] = s
assert s.count('DrawFit(') >= 8, s.count('DrawFit(')

n = 'Object_playerjoin_Other_10'
rep(n, 'sayy = "WAITING FOR P" + string(p + 1) + "#TO JOIN";', 'sayy = "P" + string(p + 1) + "#JOIN";')
rep(n, 'sayy = "PRESS X TO JOIN";', 'sayy = "P" + string(p + 1) + "#PRESS X";')

# DrawFit(x, y, str): draw text squeezed to at most 76 px wide
files['Script_DrawFit'] = '''var _s = argument2;
var _w = string_width(_s);
if (_w > 76)
{
    draw_text_transformed(argument0, argument1, _s, 76 / _w, 1, 0);
}
else
{
    draw_text(argument0, argument1, _s);
}
'''

for n0 in ['Object_SCREENCONTROL_Draw_75','Script_SurfScreenInit','Script_getteamval','Object_playerjoin_Other_10','Object_CONTROL_Step_1','Object_title_Draw_0','Object_HUDDRAW_Step_1']:
    get(n0)
exec(open('stretch.py', encoding='utf-8').read())
exec(open('spawnhalo.py', encoding='utf-8').read())
exec(open('arpatch.py', encoding='utf-8').read())

if os.environ.get('SG1_TEST'):
    rep('Object_SCREENCONTROL_Create_0', '    window_set_fullscreen(false);\n}', '    window_set_fullscreen(false);\n    window_set_size(960, 540);\n    SurfScreenInit(1);\n}')
    n = 'Object_joincontrol_Step_0'
    files[n] = '''if (keyboard_check_pressed(vk_f8))
{
    with (playerjoin)
    {
        if (joined == 0)
        {
            joined = 4;
            image_single = 1;
            global.playing[p] = 1;
            getteamval();
            with (instance_create(x + 40, y + 80, char))
            {
                p = other.p;
                PlayerInit();
            }
        }
    }
}
''' + get(n)
for name, s in files.items():
    open(os.path.join(DST, f'gml_{name}.gml'), 'w', encoding='utf-8').write(s)
print('wrote', len(files), 'files')
