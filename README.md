# Mario Kart Wii 3DS

A native Nintendo 3DS port of Mario Kart Wii: **dudewhat**'s original port,
continued by **MiniBandit**.

This repository contains **no Nintendo game files**. It builds an installable
CIA on your own computer from your own Mario Kart Wii disc.

It isn't an emulator. The game runs natively on the 3DS: kart physics come from
[Kinoko](https://github.com/vabold/Kinoko), a recreation of Mario Kart Wii's
physics, and rendering, audio and menus are written for the 3DS hardware.

## Features

- **Grand Prix** in 50cc, 100cc, 150cc and Mirror, with cup progression, unlocks, award ceremonies and the staff credits
- **Time Trials** with saved records, **solo and team VS**, **Balloon Battle and Coin Runners** on all ten arenas
- **All characters and vehicles**, including the unlockables and your own **3DS Miis as drivers**
- **Four licenses** with saved identities, rules, records and settings
- **Two-screen menus**, race results and maps, with the Wii's materials, animations, particles and audio restored
- **Stereoscopic 3D** on New 3DS and New 3DS XL: push the 3D slider up (down shows the sharper 800px picture)
- **Dynamic shadows** and **notification LED** effects, set per license
- Distance-based opponent detail, for demanding courses
- **Online Grand Prix** for up to 12 players: the host's cup, four races, then the award ceremony with everyone's license names. Console to console, no server; on the same Wi-Fi no code at all ([how to play online](docs/ONLINE-TESTING.md))
- Any license can have **everything unlocked**: when you make it, or later in License Settings

- **Riivolution mods** that replace files (custom tracks, textures, music, models), built in from the `mods` folder ([how](docs/MODS.md))

See [CHANGELOG.md](CHANGELOG.md) for the full list.

## What you need

- **Mario Kart Wii (USA)**, game ID `RMCE01`, dumped as `.iso`, `.wbfs` or `.rvz` (Dolphin's compressed format).
  Convert NKit dumps to ISO in Dolphin first.
- About **30 GB** of free space and an internet connection

The following dependencies are only needed if you **DON'T** want to use Docker to build.
**On Windows you can skip them:** the builder offers to install whatever is missing.
- [devkitPro](https://devkitpro.org/wiki/Getting_Started) with the 3DS tools (`3ds-dev`)
- [Python 3.11–3.14](https://www.python.org/downloads/) and [Node.js LTS](https://nodejs.org) (Python 3.15 is not supported yet)
- [Git](https://git-scm.com)
- A C++ compiler for your computer, for two small helper programs:
  - macOS: Xcode command line tools (`xcode-select --install`)
  - Windows: `winget install MartinStorsjo.LLVM-MinGW.UCRT`, then open a new window
  - Linux: `g++` or `clang++` from your package manager

On Windows, you can also unpack a portable LLVM-MinGW toolchain into
`.toolchain/llvm-mingw`, with `bin/clang++.exe` directly inside it. The Windows
launcher uses that compiler for the build window only; your system PATH is
unchanged. The `.toolchain` folder is excluded from Git.

## Building

**macOS:** double-click `Build MKW CIA.command`, drag your disc image into the
window and press Return.
If macOS says you don't have the access privileges to open it, the file lost
its permission to run (some unzip tools and single-file downloads drop it).
Open Terminal, type `bash ` (with the space), drag `Build MKW CIA.command` into
the window and press Return; this runs it the same way.

**Windows:** double-click `Build MKW CIA.bat`. If Python, Git, Node.js, a C++
compiler or devkitPro is missing, it lists them and installs them when you press
Enter (Windows asks for permission; in devkitPro's installer, tick *3DS
Development*). Then drag your disc image into the window and press Enter.

**Linux** (Intel or AMD computers only, including Chromebooks with Linux turned on):
install Python, Node.js, Git and `g++` with your package manager, then devkitPro.
On Debian, Ubuntu and ChromeOS, devkitPro's package manager is installed with
its own script first:

```bash
wget https://apt.devkitpro.org/install-devkitpro-pacman
chmod +x ./install-devkitpro-pacman
sudo ./install-devkitpro-pacman
sudo dkp-pacman -S 3ds-dev
```

Then open a new terminal, go into the builder folder (`cd` to where you
unzipped it) and run `bash "Build MKW CIA.command"`. Type or paste the path to
your disc image when asked.

**This version needs a new build.** Its converted game files changed, so build
it **in a new, empty folder** (not your old builder folder).

The first build takes a few hours. Your CIA is saved to
`build/release/mkw-3ds.cia` and the game files to `build/release/sd-card/3ds/mkw-3ds`.
If a build stops partway, run it again: finished steps are skipped. If it fails,
share `build-cia-log.txt` when asking for help.

**Mii faces:** license portraits and Mii drivers use the 3DS's Mii resource. The
game asks your console for its own copy. If yours doesn't show them, put your
console's `CFL_Res.dat` beside the builder before building.

### Docker (suitable for any OS)

You can also generate your `.cia` file using [Docker Engine](https://docs.docker.com/engine/install/) (Linux only) or [Docker Desktop](https://docs.docker.com/desktop/) (Windows, macOS, Linux):
- Put your `.iso`, `.wbfs` or `.rvz` file inside the `mkw-rom` folder
- Open a terminal window inside the project's root and run the following command:
  ```
  docker compose run --build --rm builder bash /workspace/build-mkw-cia-docker.sh
  ```
- Every dependency will be downloaded and installed and the build script will start automatically
- If the build stops partway, run the above command again
- On an ARM computer (Apple Silicon, Windows on Snapdragon) Docker runs the builder through its x86-64 emulation, which is slower. If you built Docker's image before 0.8.0 on one, remove it first (`docker compose down --rmi all -v`)
- After the script is done running and you have copied `build/release/mkw-3ds.cia` somewhere safe (it is the only file you need), you can:
  - Remove containers/images/networks/volumes associated with this project:
    ```
    docker compose down --rmi all -v
    ```
  - Delete the whole project folder
- If you want to reclaim a little more space, you can also erase your Docker build cache:
  ```
  docker builder prune
  ```
- If you no longer need Docker, you can uninstall it as well

## Installing

You need a 3DS with custom firmware ([3ds.hacks.guide](https://3ds.hacks.guide)).

1. Copy `build/release/mkw-3ds.cia` (about 2.4 GB) to your SD card and install it with FBI, or send it with FBI's remote install. You can delete the copied CIA once it's installed.
2. Start the game once. Its first start copies the game files to `sd:/3ds/mkw-3ds` (a few minutes, only once), so quick updates can find them. Your saves in that folder are kept.
3. For sound, run DSP1 once to dump your sound firmware.

Performance varies by console and course: New 3DS aims for 60 FPS and runs in
the 40–60 range.

**If FBI can't install a CIA this big** on your console, build with `--sd-assets`: you get a small CIA, plus the `mkw-3ds` folder from `build/release/sd-card/3ds` to copy into the `3ds` folder on your SD card yourself (not the `3ds` folder itself: on a Mac, Finder can replace your card's whole `3ds` folder).

**Please don't share your built files**: they contain Nintendo's game files.
Share this builder instead.

## Quick updates (no rebuilding)

Once you've built **0.8.0 or newer** and let its first start copy the game
files to the SD card (choose **A**), updates are a small **update CIA** (about
3 MB, no game files) installed in one of these ways:

| | |
|---|---|
| **FBI**: Remote Install → Scan QR Code | <img src="docs/fbi-update-qr.png" width="160"> |
| **Universal-Updater**: Settings → Add store → scan this, then install *Mario Kart Wii 3DS (update)* | <img src="docs/universal-updater-qr.png" width="160"> |
| **Manually**: download `MKW-3DS-Update.cia` from the [latest release](../../releases/latest) and install it with FBI | |

An update is not the game: without a build from your own disc it can't run.
**A game built with 0.7.0 or older can't use these updates**: build again with
the latest builder. If an update ever needs newer game files, the game says so
on start-up: download the latest builder and build again.

## Controls

| Button | Action |
| --- | --- |
| Circle Pad | Steer and choose the direction of an item throw |
| A | Accelerate |
| B | Brake / reverse |
| R | Hop and drift; trick off a ramp (License Settings > R Tricks: Off leaves R to hopping and drifting) |
| Y / D-pad Up | Trick / bike wheelie |
| X / ZL | Look behind |
| L | Use item |
| D-pad / ZR | Boost panel trick |
| START | Pause |
| SELECT | Toggle the speedometer |
| Touch screen | Menus: tap a button. Races: switch the lower-screen map view |

Dynamic shadows and LED options are in License Settings.

## Contributing

Bug reports and suggestions go in [Issues](../../issues). Please say which
console and version you used, the mode and course, and the steps to reproduce.
Keep game assets, saves and system files out of pull requests.

## Credits

- **dudewhat**: the original Mario Kart Wii 3DS port
- **MiniBandit**: the continuation and the builder
- **Epic (Epic0522)**: Redux, the game and interface this project now uses
- **ethanseagull**: Mario Kart WiiDS
- **DarthMDev**: Old 3DS drawing performance fix, race sound fixes and menu cadence
- **Codiak540**: Old 3DS performance testing and optimisation research
- **janedoemk3ds**: Old 3DS performance research with Codiak540
- **vabold / Kinoko**: Mario Kart Wii physics
- **noclip.website**: BRRES model parsing
- **LagoLunatic / gclib**: disc and texture utilities
- **devkitPro, libctru and Citro3D**: Nintendo 3DS development and graphics libraries
- **CFL contributors**: native Mii rendering
- **Font Awesome** (CC BY 4.0): the LAN play handshake icon
- **Miccad / CadCaine** psx mode, optimising and custom loading screen

## Licence

From version 0.8.0 this project's own code is under the **MKW 3DS Licence** ([LICENSE](LICENSE)): you can read it, build it for yourself and send pull requests, but you can't publish it, publish changed versions or builds of it, or copy it into another port. Only official builds can race each other online. Versions up to 0.7.0 stay MIT. Other contributors' work and third-party parts keep their own terms: see [NOTICE](NOTICE).

ethanseagull's work stays under his MIT licence ([licenses/MIT-ethanseagull.txt](licenses/MIT-ethanseagull.txt)).
