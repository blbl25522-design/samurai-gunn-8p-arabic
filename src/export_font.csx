// Exports the original spr_font frames to exp/spr_font_N.png (needed by arfont.py)
using System.IO;
using UndertaleModLib.Util;
EnsureDataLoaded();
string dir = Environment.GetEnvironmentVariable("SG1_EXP_DIR");
Directory.CreateDirectory(dir);
var spr = Data.Sprites.ByName("spr_font");
using (var worker = new TextureWorker())
{
    for (int i = 0; i < spr.Textures.Count; i++)
        worker.ExportAsPNG(spr.Textures[i].Texture, Path.Combine(dir, $"spr_font_{i}.png"), null, true);
}
Console.WriteLine("Exported spr_font frames: " + spr.Textures.Count);
