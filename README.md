# Samurai Gunn: 8 players + Arabic (مود ٨ لاعبين + تعريب)

A mod for **Samurai Gunn** (the first game, Steam app 239090, GameMaker Studio 1).

> This repository contains **only the patch scripts**. It does not contain any game files or
> decompiled game code. You need your own copy of the game, and the build step patches it.

## What it adds
- **8 local players.** The join screen has 8 slots, and the HUD, score tallies and end-of-round stats support 8.
- **Team mode** works with 8 players.
- **A colour per player**: red, blue, green, yellow, orange, purple, cyan and pink.
  - A coloured arrow over each head.
  - A glowing, pulsing **halo** in the player's colour, or the team colour when teams are on.
- **A different spawn point per player.** When a level has fewer spawns than players, extra ones are generated on solid ground, away from spikes and water, spread as far apart as possible. The showdown is unchanged.
- **Everything unlocked**: all factions, including the guest characters, and the highest survival difficulty.
- **Arabic UI.** Main menu, options, controls, pause menu, join screen, faction names and the help ticker are translated, in a proportional Arabic pixel font with correctly joined letters.
- **Stretch to full screen** (Options → تمديد الشاشة). This removes the black side bars on 16:9 screens.
- **DirectInput controllers** (PS4-style and generic pads) are detected automatically. So are pads plugged in while the game is running.

## Requirements
- Samurai Gunn (Steam), Windows.
- [UndertaleModTool](https://github.com/UnderminersTeam/UndertaleModTool) **CLI v0.9.x** (`UndertaleModCli.exe`).
- Python 3.10+ with `pip install -r requirements.txt`.
- Git Bash (to run `build.sh`).
- The Tahoma Bold font (`C:\Windows\Fonts\tahomabd.ttf`, which ships with Windows).

## Build and install
```bash
pip install -r requirements.txt
UTMT="C:/tools/utmt/UndertaleModCli.exe" GAME="C:/Program Files (x86)/Steam/steamapps/common/Samurai Gunn" ./build.sh
```
The script does the following:
1. Backs up `data.win` to `_backup_original/`.
2. Decompiles the game's code, patches it, builds the font, and writes the modded `data.win` into the game folder.

## Uninstall
Copy `_backup_original/data.win` back over `data.win`, or use Steam's **Verify integrity of game files**.

## Notes and troubleshooting
- If the controllers don't respond, delete `%LOCALAPPDATA%\SamuraiGunn\SGsettings.dat`. The game then re-detects the pads.
- The stretch setting is stored in `%LOCALAPPDATA%\SamuraiGunn\display.ini`.
- Build output goes to `work/build.log`.
- Still in English: the stats screen, level names and credits.
- The mod was tested in game with 8 players on one level (Canyon).
- In this form, `build.sh` and `src/export_font.csx` were written for this release but were not run end to end. If a step fails, open an issue.

## Files
| File | Purpose |
|---|---|
| `src/patch8.py` | The main patcher. It covers 8 players, colours, unlocks, controllers, the HUD and the join screen, and it runs the other patchers. |
| `src/stretch.py` | Full-screen stretch option. |
| `src/spawnhalo.py` | Extra spawn points and the player halo. |
| `src/arpatch.py`, `src/artr.json` | The Arabic UI strings and where they are placed. |
| `src/arfont.py` | Builds the Arabic and Latin pixel-font atlas. |
| `src/post.csx`, `src/import.csx`, `src/export_font.csx` | UndertaleModTool scripts. |

## Credits
- Samurai Gunn by Teknopants / Beau Blyth. Buy the game, and this mod needs it.
- [UndertaleModTool](https://github.com/UnderminersTeam/UndertaleModTool), [arabic-reshaper](https://github.com/mpcabd/python-arabic-reshaper), [python-bidi](https://github.com/MeirKriheli/python-bidi), Pillow.
- **AI disclosure:** this mod was written with Claude Code (Anthropic, Claude Opus), directed and tested by the repository owner. No AI-generated art or audio is used.

## License
MIT for the scripts in this repository (see `LICENSE`). Samurai Gunn and its assets belong to their owners.
