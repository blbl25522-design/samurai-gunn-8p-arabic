# full-screen stretch (exec'd inside patch8.py before arpatch)
n = 'Script_SurfScreenInit'
rep(n, 'global.screenWidHalf = floor(global.screenWid / 2);', '''global.screenScaleX = global.screenScale;
if (global.stretchScreen)
{
    var _ww = window_get_width();
    var _wh = window_get_height();
    if (window_get_fullscreen())
    {
        _ww = display_get_width();
        _wh = display_get_height();
    }
    global.screenWid = global.goalScreenWid;
    global.screenHei = global.goalScreenHei;
    global.screenScale = _wh / global.screenHei;
    global.screenScaleX = _ww / global.screenWid;
}
global.screenWidHalf = floor(global.screenWid / 2);''')
n = 'Object_SCREENCONTROL_Create_0'
rep(n, 'SurfScreenInit();', '''ini_open("display.ini");
global.stretchScreen = ini_read_real("display", "stretch", 1);
ini_close();
SurfScreenInit();''')
n = 'Object_SCREENCONTROL_Draw_75'
rep(n, 'halfWid = floor((global.screenWid * global.screenScale) / 2);', 'halfWid = floor((global.screenWid * global.screenScaleX) / 2);')
rep(n, '(global.zoom * global.screenWidHalf)', '((global.zoom * global.screenWidHalf * global.screenScaleX) / global.screenScale)')
rep(n, 'lengthdir_x(global.screenOff * global.screenScale,', 'lengthdir_x(global.screenOff * global.screenScaleX,')
rep(n, '(global.screenScale * lengthdir_x(', '(global.screenScaleX * lengthdir_x(', 2)
rep(n, 'ApDrawY, global.screenScale + global.zoom, global.screenScale + global.zoom,', 'ApDrawY, ((global.screenScale + global.zoom) * global.screenScaleX) / global.screenScale, global.screenScale + global.zoom,', 2)
rep(n, 'ApDrawY, global.screenScale, global.screenScale,', 'ApDrawY, global.screenScaleX, global.screenScale,')
# menu option to toggle
n = 'Object_title_Step_0'
rep(n, '    global.code[i] = "fullscreen";\n    i++;', '''    global.code[i] = "fullscreen";
    i++;
    if (global.stretchScreen)
    {
        option[i] = "STRETCH: ON";
    }
    else
    {
        option[i] = "STRETCH: OFF";
    }
    global.code[i] = "stretch";
    i++;''')
rep(n, '                case "fullscreen":', '''                case "stretch":
                    global.stretchScreen = !global.stretchScreen;
                    ini_open("display.ini");
                    ini_write_real("display", "stretch", global.stretchScreen);
                    ini_close();
                    with (HUDDRAW)
                    {
                        if (surface_exists(hud))
                        {
                            surface_free(hud);
                        }
                    }
                    snd_play(169);
                    break;
                case "fullscreen":''')
