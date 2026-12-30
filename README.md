<p align="center">
  <img src="docs/images/logo.png" width="128" alt="Lodeseed logo: a seed with a diamond inside">
</p>

<h1 align="center">Lodeseed</h1>

<p align="center">Minecraft seed finder with a map. Written in Rust, runs on Windows, Linux and macOS.</p>

<p align="center">
  <a href="https://github.com/MrIsid/Lodeseed/actions/workflows/build.yml"><img src="https://github.com/MrIsid/Lodeseed/actions/workflows/build.yml/badge.svg" alt="Build"></a>
  <img src="https://img.shields.io/badge/Minecraft%20Java-up%20to%201.21.11-4caf50" alt="Minecraft Java up to 1.21.11">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
</p>

![A search for a village and a shipwreck with 4 diamonds, with one of the seeds open on the map](docs/images/main.png)

That's a search for a village within 8 chunks of 0, 0 and a shipwreck within 9 that has at least 4 diamonds. Ten seeds took 8 seconds on an 8-core machine. The first one is `-8727474572746269028` if you want to try it: 1.21.11, ship at 64 -96.

## Finding a seed

1. Pick your Minecraft version (Java Edition, 1.0 to 1.21.11).
2. Switch on what you want near spawn. Most filters have a distance, counted in chunks from 0, 0, and some let you ask for loot.
3. Hit **Start search** (or F5) and click a seed to see it on the map.

Before you start, Lodeseed tells you roughly how long the search will take. Check that number before asking for a buried treasure with 32 iron and 6 diamonds. If no chest can hold what you asked for, it says so.

You can filter by:

| | |
|---|---|
| Overworld | villages, shipwrecks, buried treasure, ruined portals, desert and jungle temples, lava pools, magma ravines, strongholds, spawn point |
| Nether | bastions, fortresses |
| End | end cage, zero cycle tower |
| Loot | buried treasure, shipwrecks, ruined portals (enchanted items too, from 1.21), desert temples |

## Looking around a seed

Drag and scroll the map, click a structure for its coordinates and a `/tp` command. Buried treasures show what's in the chest, and from 1.21 on so do most shipwrecks, ruined portals and desert temples. There's a Nether map too, but no End map yet.

<kbd>Ctrl</kbd>+<kbd>K</kbd> gets you anywhere. Paste a seed, type coordinates like `-272 528`, or type `ship` to jump to the closest shipwreck on the map.

![Typing "ship" in the search bar](docs/images/search.png)

Seeds you like can go into a collection. You can also export them, or save the whole search as a file and open it later. And if dark isn't your thing, there are seven themes:

![The same window in the light theme](docs/images/light.png)

## Download

There's no release yet, so for now you have to build it. Install [Rust](https://rustup.rs) and a C compiler, then:

```sh
git clone --recurse-submodules https://github.com/MrIsid/Lodeseed
cd Lodeseed
cargo build --release
```

You'll get a single file, `target/release/lodeseed` (`lodeseed.exe` on Windows). It doesn't need an installer, put it wherever you like.

It also works without the window, see `lodeseed --help`.

## Can I trust the results?

Mostly. The tests compare Lodeseed with chests, structures and spawn points from the real game, but some things are still off:

- About 1 in 8 ruined portals has different loot in the game. It's usually the ones buried in caves.
- Shipwreck, portal and temple loot is only approximate before 1.21.
- Shipwrecks stuck on a beach don't show their chests.
- 1.21.5 to 1.21.10 aren't in the version list, and neither is 26.x.

If a seed doesn't match your world, [open an issue](https://github.com/MrIsid/Lodeseed/issues) with the seed, the version and the coordinates.

## Working on it

```sh
cargo test --release                      # against data from the real game
cargo test --release --features c-oracle  # also against the original C filters
python3 tools/licenses.py                 # after changing dependencies
```

## Where it comes from

Lodeseed started as a Rust port of [GoATS](https://github.com/AeroAstroid/GoATS-filter) by AeroAstroid. The C version is still in this repo because the tests run against it, and [its README](docs/original-goats.md) is worth a look if you're into tournament seeds. If you used an early build that was still called GoATS, your settings and `.goats` files carry over.

Biomes and structures come from [Cubiomes](https://github.com/Cubitect/cubiomes) by Cubitect. GoATS based much of its filter logic on AndyNovo's [FSG filters](https://replit.com/@AndyNovo) and its lava checker on JelleJurre's [seed-checker](https://github.com/jellejurre/seed-checker). The window is made with [egui](https://github.com/emilk/egui).

MIT licensed. Everything bundled in the program is listed in [THIRD-PARTY-LICENSES.txt](THIRD-PARTY-LICENSES.txt).

Lodeseed is not an official Minecraft product and isn't approved by or associated with Mojang or Microsoft.
