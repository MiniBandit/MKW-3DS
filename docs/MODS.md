# Riivolution mods

The builder can build Wii **Riivolution** mods into the 3DS game. It converts
your disc's files into the 3DS game on your own computer, so a mod that
**replaces files** can be swapped in before that conversion.

## How

1. Copy the mod into the builder's `mods` folder, as it sits on a Wii's SD
   card: its `riivolution` folder (with the mod's `.xml`) and its data folder.
2. Run the builder as usual.
3. The first run writes `mods/choices.txt`: one line per option in the mod,
   set to the mod's default. Change a choice (or write `Disabled`) and run the
   builder again.

Adding, removing or changing mods converts every game file again, about as
long as a first build. Remove a mod (and its line in `choices.txt`) to go back:
the builder puts the disc's own files back.

## What works and what doesn't

| Works | Can't work |
|---|---|
| Custom tracks in existing course slots | Extra track slots, new cups (code patches) |
| Textures, music, sounds | New menus and gameplay changes (code patches) |
| Character and kart models | `<memory>` patches and the game's code files (`rel/`, `main.dol`) |
| Whole folders of replacements | Partial file patches (`offset`/`length`) |

The 3DS game is rewritten code, not the Wii's, so patches to the Wii's code
have nothing to apply to. The builder lists everything it skips.

A custom track converts like the disc's own: it needs to work with the
original game's objects. Tracks that rely on a mod's code changes, or on
objects the port doesn't support, may look wrong or not load.

## Online

A game built with mods says so: its version reads `0.x.y+mods`, and it races
only games built with **exactly the same mods and choices**. Quick updates
keep working; build again with your mods after a rebuild release.

## For mod makers

`tools/riivolution.py <mods folder>` lists the options, which file replaces
which, and what's skipped, without building. Supported: `<wiidisc root>`,
`<id game>`, `<options>`/`<section>`/`<option default>`/`<choice>`, `<patch root>`
with `<file disc external create>` and `<folder disc external create recursive>`,
and the `{$__gameid}`, `{$__region}`, `{$__maker}` and `<param>` path parameters.
