// Adds spr_font_ar (Latin + Arabic glyphs) from exp/arfont.png + exp/arfont.json
using System;
using System.IO;
using System.Linq;
using System.Text.Json;
using UndertaleModLib.Util;
EnsureDataLoaded();
string dir = Environment.GetEnvironmentVariable("SG1_EXP_DIR");
var json = JsonDocument.Parse(File.ReadAllText(Path.Combine(dir, "arfont.json"))).RootElement;
int H = json.GetProperty("h").GetInt32();
int maxw = json.GetProperty("maxw").GetInt32();
var rects = json.GetProperty("rects").EnumerateArray().Select(r => r.EnumerateArray().Select(v => v.GetInt32()).ToArray()).ToArray();

var pngBytes = File.ReadAllBytes(Path.Combine(dir, "arfont.png"));
var tex = new UndertaleEmbeddedTexture();
tex.Name = new UndertaleString("Texture " + Data.EmbeddedTextures.Count);
tex.TextureData.Image = GMImage.FromPng(pngBytes);
Data.EmbeddedTextures.Add(tex);

// alpha for masks
var bmp = GMImage.FromPng(pngBytes).ConvertToRawBgra();
int AW = bmp.Width;
byte[] raw = bmp.ToSpan().ToArray();

var spr = new UndertaleSprite();
spr.Name = Data.Strings.MakeString("spr_font_ar");
spr.Width = (uint)maxw;
spr.Height = (uint)H;
spr.MarginLeft = 0; spr.MarginTop = 0;
spr.MarginRight = maxw - 1; spr.MarginBottom = H - 1;
spr.OriginX = 0; spr.OriginY = 0;
spr.SepMasks = UndertaleSprite.SepMaskType.Precise;
foreach (var r in rects)
{
    var t = new UndertaleTexturePageItem();
    t.Name = new UndertaleString("PageItem " + Data.TexturePageItems.Count);
    t.SourceX = (ushort)r[0]; t.SourceY = (ushort)r[1];
    t.SourceWidth = (ushort)r[2]; t.SourceHeight = (ushort)H;
    t.TargetX = 0; t.TargetY = 0;
    t.TargetWidth = (ushort)r[2]; t.TargetHeight = (ushort)H;
    t.BoundingWidth = (ushort)maxw; t.BoundingHeight = (ushort)H;
    t.TexturePage = tex;
    Data.TexturePageItems.Add(t);
    var te = new UndertaleSprite.TextureEntry();
    te.Texture = t;
    spr.Textures.Add(te);
    var m = spr.NewMaskEntry(Data);
    int stride = (maxw + 7) / 8;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < r[2]; x++)
        {
            byte a = raw[((r[1] + y) * AW + (r[0] + x)) * 4 + 3];
            if (a > 0) m.Data[y * stride + x / 8] |= (byte)(0x80 >> (x % 8));
        }
    spr.CollisionMasks.Add(m);
}
Data.Sprites.Add(spr);
Console.WriteLine("Added spr_font_ar frames=" + spr.Textures.Count);
