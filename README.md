# Pokémon GBA Locator & Teleporter

A small tool for **Pokémon FireRed (US v1.0)** running in the **mGBA** emulator. It shows where the player is (map name and X/Y coordinates), lets you save named locations, and teleports the player to any saved location or any map in the game.

It consists of two parts:

- `pokeserver.lua` – a script that runs inside mGBA and exposes the game's memory over a local TCP socket.
- `lokalizator.py` – a standalone desktop app (Python + tkinter) that connects to the script.

[Polska wersja / Polish version](README.pl.md)

## Features

- Live player position: map name, map group/number, X and Y.
- Named locations saved to `lokacje.json` (they survive restarts).
- One-click teleport (button or double-click on the list).
- Manual teleport with a searchable list of all 425 FireRed/LeafGreen maps.
- Real warp: the game reloads the map, camera and sprites itself, so teleporting also works between different maps.

## Requirements

- **mGBA 0.10 or newer** (older versions have no Lua scripting).
- **Python 3** with tkinter (included in the standard Windows installer; no extra packages needed).
- A legally obtained **Pokémon FireRed (USA, Europe) v1.0** ROM (game code `BPRE`, CRC32 `dd88761c`).

## Setup and usage

1. Start mGBA and load your FireRed ROM.
2. Open **Tools → Scripting**, choose **File → Load script** and select `pokeserver.lua`. The scripting console should print `pokeserver nasłuchuje na porcie 8888`.
3. Run the app:
   ```
   python lokalizator.py
   ```
   (use `py lokalizator.py` if `python` is not recognised on Windows).
4. Click **Połącz** (Connect). The status should change to "Połączono" and your position appears.

Then:

- **Save a location:** stand where you want, type a name, click **Zapisz tutaj** (or press Enter).
- **Teleport to a saved location:** select it and click **Teleportuj**, or double-click it.
- **Delete a location:** select it and click **Usuń**.
- **Teleport to any map:** pick a map in the drop-down (type to filter), adjust X and Y, click **Teleportuj**.

> The interface is currently in Polish. Button labels: *Połącz* = Connect, *Zapisz tutaj* = Save here, *Teleportuj* = Teleport, *Usuń* = Delete.

## Tips and safety

- **Create a save state before teleporting** (Shift+F1 by default in mGBA).
- Teleport only from the normal overworld, not during menus, dialogues or battles.
- If the app says it is disconnected, reload the script in mGBA (close the scripting window and load the file again) and click Connect again.
- Do not load the script twice without closing the first one, because the port will be busy.
- Teleporting to an invalid map index freezes the game. Pick maps from the list.
- Unused or prototype maps (Union Room, Colosseum, "Prototype Sevii Isle", ...) may behave unpredictably.

## How it works

The Lua script opens a TCP server on `127.0.0.1:8888` and understands two line-based commands:

| Command | Reply | Description |
|---|---|---|
| `GET` | `POS <group> <map> <x> <y>` | Read the current position from SaveBlock1 |
| `WARP <group> <map> <x> <y>` | `OK` | Teleport the player |

A warp writes the destination into `SaveBlock1` (position and map) and then sets `gMain.callback2` to the game's own `CB2_LoadMap`, so the game loads the destination map as it would after a normal warp.

### Memory addresses (FireRed US v1.0)

| Symbol | Address |
|---|---|
| `gSaveBlock1Ptr` | `0x03005008` |
| `gMain` (`callback2` at +4) | `0x030030F0` |
| `gFieldCallback` | `0x03005020` |
| `CB2_LoadMap` (Thumb) | `0x0805671D` |

Other versions or games (FireRed v1.1, LeafGreen, Emerald, other languages) use different addresses. To adapt the tool, change the constants at the top of `pokeserver.lua` using the symbol files of the [pokefirered](https://github.com/pret/pokefirered) / [pokeemerald](https://github.com/pret/pokeemerald) decompilation projects. The map name table in `lokalizator.py` is specific to FireRed/LeafGreen.

## Limitations

- Tested only with FireRed US v1.0 (see requirements above).
- Teleporting changes only the player's location. It does not set story flags, so scripted events on a map may behave as if you had not progressed there yet.
- The map name list comes from a community-maintained list and may contain small naming inaccuracies.

## Files

| File | Purpose |
|---|---|
| `pokeserver.lua` | mGBA script (TCP server, position reading, warp) |
| `lokalizator.py` | Desktop app (GUI client) |
| `lokacje.json` | Created automatically; your saved locations |

You may want to add `lokacje.json` to `.gitignore`.

## Credits

- [mGBA](https://mgba.io/) and its Lua scripting API.
- The [pret](https://github.com/pret) decompilation projects and the Complete Fire Red Upgrade symbol tables, used to verify memory addresses.
- The community FireRed/LeafGreen map list used for map names.

## Disclaimer

This is an unofficial fan project and is not affiliated with Nintendo, Game Freak, The Pokémon Company or the mGBA project. Pokémon and related names are trademarks of their respective owners. No ROMs or copyrighted game data are included; you must supply your own legally obtained copy of the game.

## License

Add a license of your choice (for example MIT) before publishing.
