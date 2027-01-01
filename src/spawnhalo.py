# distinct spawn points + player halo (exec'd inside patch8.py)
files['Script_AddSpawns'] = '''var _need = 0;
for (var _i = 0; _i <= 7; _i++)
{
    if (global.playing[_i])
    {
        _need++;
    }
}
if (global.atShowDown)
{
    exit;
}
var _have = instance_number(spawn);
if (_have == 0 || _need <= _have)
{
    exit;
}
var _cx, _cy;
var _n = 0;
for (var _gy = 16; _gy <= (room_height - 32); _gy += 16)
{
    for (var _gx = 16; _gx <= (room_width - 32); _gx += 16)
    {
        if (collision_rectangle(_gx + 1, _gy - 15, _gx + 14, _gy + 14, wall, false, true))
        {
            continue;
        }
        if (!collision_rectangle(_gx + 3, _gy + 16, _gx + 12, _gy + 18, wall, false, true) && !collision_rectangle(_gx + 3, _gy + 16, _gx + 12, _gy + 18, jumpthrough, false, true))
        {
            continue;
        }
        if (collision_rectangle(_gx - 8, _gy - 8, _gx + 24, _gy + 24, spikes, false, true) || collision_rectangle(_gx - 8, _gy - 8, _gx + 24, _gy + 24, deathspikes, false, true) || collision_rectangle(_gx - 8, _gy - 8, _gx + 24, _gy + 24, spikemaker, false, true) || collision_rectangle(_gx - 8, _gy - 8, _gx + 24, _gy + 24, water, false, true))
        {
            continue;
        }
        _cx[_n] = _gx;
        _cy[_n] = _gy;
        _n++;
    }
}
repeat (_need - _have)
{
    var _best = -1;
    var _bd = -1;
    for (var _k = 0; _k < _n; _k++)
    {
        var _md = 99999;
        var _tx = _cx[_k];
        var _ty = _cy[_k];
        with (spawn)
        {
            _md = min(_md, point_distance(x, y, _tx, _ty));
        }
        if (_md > _bd)
        {
            _bd = _md;
            _best = _k;
        }
    }
    if (_best < 0 || _bd < 32)
    {
        break;
    }
    instance_create(_cx[_best], _cy[_best], spawn);
}
'''
rep('Object_CONTROL_Other_4', 'random_set_seed(current_time * current_day * min(1, current_second));\nwith (spawn)',
    'AddSpawns();\nrandom_set_seed(current_time * current_day * min(1, current_second));\nwith (spawn)')

# glowing aura in the player's colour, drawn behind the samurai
n = 'Object_char_Draw_0'
rep(n, 'var CharYDraw = (floor(team) * 54) + (floor(costume) * 18);', '''var CharYDraw = (floor(team) * 54) + (floor(costume) * 18);
if (p <= 7 && ai == 0 && dead == 0)
{
    var _hc = global.pcolor[p];
    if (global.noteams == 0)
    {
        _hc = tcolor;
    }
    var _hr = 14 + (1.5 * sin(current_time / 180));
    draw_set_blend_mode(bm_add);
    draw_set_alpha(0.9 * alph);
    draw_circle_colour(x, y + yoff, _hr, _hc, c_black, false);
    draw_set_alpha(alph);
    draw_circle_colour(x, y + yoff, _hr * 0.55, _hc, c_black, false);
    draw_set_alpha(1);
    if (ghost == 1)
    {
        draw_set_blend_mode(bm_add);
    }
    else
    {
        draw_set_blend_mode(bm_normal);
    }
}''')
