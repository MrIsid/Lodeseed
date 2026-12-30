# Lodeseed

A fast Minecraft seed finder with a map, for Windows, macOS and Linux. You choose what should be near spawn, and Lodeseed searches for seeds that have it.

It is one program file with nothing else to install.

## What it does

- **Search** for structures, biomes, spawn, strongholds and End towers by distance, and for the loot of buried treasures, shipwrecks, ruined portals and desert temples.
- **Estimate** how long a search will take, before and during it.
- **Look at a seed** on a map of the overworld or the nether, with its structures and, for 1.21 and newer, what is in many of their chests.
- **Keep seeds** in collections, and save searches as workspace files.

Press Ctrl+K in the window to find any command, or to jump to a seed, a structure or coordinates.

## Known limits

- For versions before 1.21, shipwreck, ruined portal and desert temple loot is approximated.
- About 1 ruined portal in 8 holds other loot in the game than Lodeseed calculates, mostly those buried in caves.
- Chests of shipwrecks on beaches are not calculated.

## Building

You need [Rust](https://rustup.rs) and a C compiler.

```
git clone --recurse-submodules https://github.com/MrIsid/Lodeseed
cd Lodeseed
cargo build --release
```

The program is then `target/release/lodeseed`. Without arguments it opens the window; `lodeseed --help` lists the options for searching from a terminal.

`cargo test --release` compares it with worlds and chests of the official game. With `--features c-oracle` it is also compared with the original C filters. After changing the dependencies, run `python3 tools/licenses.py`.

## Coming from GoATS

Lodeseed was called GoATS in its first versions. It takes over your settings, tabs and collections at the first start, and opens `.goats` workspace files.

## Credits

Lodeseed grew out of [GoATS](https://github.com/AeroAstroid/GoATS-filter) by AeroAstroid. Its filters were rewritten in Rust from that C program, which is still here to test against: `main.c`, `filters`, `logic` and `util`, described in [docs/original-goats.md](docs/original-goats.md).

- **Cubitect**: [Cubiomes](https://github.com/Cubitect/cubiomes), which generates the biomes and structures.
- **AndyNovo**: the [FSG filters](https://replit.com/@AndyNovo), whose logic GoATS followed.
- **Emil Ernerfeldt**: [egui](https://github.com/emilk/egui), which draws the window.
- **JelleJurre**: [seed-checker](https://github.com/jellejurre/seed-checker), used by the original lava checker.
- **Al3xanDE_17**, who inspired GoATS.

Lodeseed is under the [MIT license](LICENSE). The licenses of everything inside the program are in [THIRD-PARTY-LICENSES.txt](THIRD-PARTY-LICENSES.txt) and under Help > Licenses.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
