Riivolution mods (optional)

Put Wii Mario Kart Wii mods here to build them into your 3DS game. Copy them
as they sit on a Wii's SD card: the "riivolution" folder with the mod's .xml
file, and the mod's own folder next to it. For example:

  mods/riivolution/MyMod.xml
  mods/MyMod/...

Then run the builder. It writes choices.txt here with each of the mod's
options: change a choice there and run the builder again.

What works: mods that replace the game's files, such as custom tracks in
existing slots, textures, music, and character and kart models.
What can't work: patches to the Wii's game code (extra track slots, new
menus, gameplay changes). The 3DS game is rewritten code, not the Wii's.
The builder lists anything it skips.

Adding, removing or changing mods converts every game file again (about as
long as your first build). A game built with mods races online only with
games built with the same mods.

More: docs/MODS.md
