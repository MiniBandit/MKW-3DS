# Changelog

# 0.8.4: 3D is back, PSX look and mods

A quick update for 0.8.0 to 0.8.3: scan the QR code with FBI (this needs the game files that the first start copied to the SD card), or build again with the new builder. Everyone racing online together needs 0.8.4. Riivolution mods and your own loading picture are built in by the builder, so they need a build.

- **Stereoscopic 3D is back** (New 3DS and New 3DS XL): push the 3D slider up for 3D, and down for the sharper 800px picture. 800px Mode has been on by default since 0.8.0 and ignored the slider (#145). The screen can't show both at once, so 800px, its Bloom and the CRT look pause while 3D is on.
- **Unlock Everything** (License Settings): a license you already use can have every character, kart, bike, cup and Mirror unlocked. Before, only a new license was asked.
- **PSX look** (Settings page, New 3DS): a preset with the first PlayStation's blocky, unsmoothed textures at 400px and lighter detail. Made by **[CadCaine](https://github.com/CadCaine)**. It is new: its frame rate on consoles isn't measured yet, its look doesn't show in the Settings sample, and after a PSX race the menus' 3D models may keep it. Changing an option in Custom keeps PSX on; choose another preset to turn it off.
- **Your own loading picture** (also by CadCaine): `python3 tools/set_loading_background.py picture.jpg` before a build shows it on about one race load in ten, `--always` on every one.
- **Racing a staff ghost** in Time Trials works again: it stopped with "Load Failed: Opponent Graphics" because the ghost's file went to the wrong racer (#121). Watching a replay was not affected.
- **HOME Menu icon:** the Wii save file's icon (Mario in his kart), made from your disc (#72).
- **Riivolution mods** (experimental): put a Wii mod in the builder's `mods` folder and build. Mods that replace files work: custom tracks in existing slots, textures, music, character and kart models. Patches to the Wii's code can't apply and are listed as skipped. Choices go in `mods/choices.txt`; a modded game races online only with the same mods (docs/MODS.md, #140).
- Bikes shrink whole when struck by lightning (or grow with a Mega Mushroom): the front fork stayed full size, most visible on the Flame Runner (#140).
- **R Tricks option** (License Settings): **Off** leaves R to hopping and drifting, as on the Wii; Y and the D-pad still trick (#140).
- Thanks to **Bowsercaddye** and **CadCaine** for helping test.

# 0.8.3: online Grand Prix

A quick update for 0.8.0 and 0.8.1: scan the QR code with FBI (this needs the game files that the first start copied to the SD card), or build again with the new builder. Everyone racing online together needs 0.8.3.

- Builder update (14 December, same game): no longer downloads cfl-tool, whose GitHub repository is gone, so builds stopped asking for a GitHub username and password and failing (#141); downloads never ask for a login now. A folder reused from an older builder moves its noclip copy to the right revision instead of stopping with "unexpected revision" (#144).
- **Online is a Grand Prix:** the host chooses a cup and everyone races its four courses, with points carried from race to race, then the cup's award ceremony plays on every console. After the ceremony the host chooses the next cup. The lobby says which race is next ("Race 2 of 4, Moo Moo Meadows"). Online needs everyone on this version (network protocol 6).
- **Players' names on the results:** the results board and the award ceremony show each player's license name instead of their character's name (online, every player's; offline, yours).
- **Start a new license completed:** a new license asks "Unlock everything?". **Yes** unlocks every character, kart, bike, cup, the mixed karts-and-bikes classes and Mirror, so progress isn't lost to a rebuild; **No** starts fresh.
- **What's new after an update is back:** the first start after an update lists what it adds on the upper screen until A is pressed, as it did up to 0.6.0.

# 0.8.1: online fixes

A quick update for 0.8.0: scan the QR code on the release page with FBI (this needs the game files that 0.8.0's first start copied to the SD card), or build again with the new builder. Everyone racing together needs 0.8.1.

- **Joining on a real console:** joining a race failed on the 3DS with "Can't go online: the network port is in use". The game asked the console for any free port, which the emulator allows; it now picks the port itself.
- **Same Wi-Fi, no code:** the host now announces its race on the Wi-Fi twice a second, so it shows up on the joiner's number pad by itself: press **Y** (or OK with nothing typed).
- **A code typed on the host's own Wi-Fi works:** the joiner spots that the host is on the same Wi-Fi and calls it there, instead of going out to the internet and back, which many home routers don't allow.
- **Over the internet, just the host's code:** the host asks its router to let players in (UPnP, as game consoles do), so most players get in with the host's code alone. When a router doesn't allow it, the lobby says so and **Add a Player** works as before.
- **Clearer online screens:** shorter instructions; a race on the same Wi-Fi with another version of the game says so instead of not showing up; "no internet" when the console isn't connected; "The host has gone" when the host's console switches off during a race, instead of waiting in the lobby for ever.
- A player who joins while the host is racing waits and joins the next race, instead of being turned away.
- An Old 3DS has a minute (was 30 seconds) to load a course before an online race starts without it.
- **First start asks before copying** the game files to the SD card (#136): **A** copies them, so quick updates install in seconds; **B** plays from the CIA and saves the 2.4 GB. Hold **Y** while the game starts to be asked again.

# 0.8.0: online multiplayer

Needs a new build: the builder now copies the staff ghosts from your disc, and the menus have new labels.

- **One CIA to install:** the builder makes a single `mkw-3ds.cia` with the game files inside (about 2.4 GB). Install it with FBI and start it once: its first start copies the game files to `sd:/3ds/mkw-3ds` (a few minutes, only once) so quick updates can find them. No folder to copy. For a small CIA plus a folder instead, build with `--sd-assets`.
- **The builder reads RVZ disc images** (Dolphin's compressed format) directly; no need to convert to ISO.
- **Smaller, faster-loading game files:** `race.pak` and `menu.pak` hold their files in the order the game reads them, LZ4-compressed (lossless), so `race.pak` drops from about 1.8 GB to 1 GB and one SD read covers several files. Every movie is compressed frame by frame.
- **Movies at full rate:** the opening and both staff rolls play at 59.94 fps, as on the Wii.
- **Instant unpause on New 3DS:** the race stays loaded while paused when the pause menu fits beside it.
- **Time Trial ghosts replay exactly:** a ghost's Mushrooms now fire on the same frame as on the Wii. Checked on a computer: 63 of the disc's 64 staff and expert staff ghosts finish on their exact time beside you (the Grumble Volcano staff ghost is the exception). Ghosts you saved before this version may drift where they used a Mushroom.
- **Time Trials start as on the Wii:** no course preview, straight to the camera swinging round your kart.
- **Controls:** Circle Pad up/down dives in the air, as the Wii's stick does; steering has a round dead zone and full lock at the rim and on diagonals; R tricks off boost ramps, half-pipes and zippers too.
- **Blue Shells always launch forward**, whatever the stick or a CPU's throw says.
- **Shells no longer vanish beside the road:** a Green or Red Shell (most often one thrown backwards) disappeared when it touched the invisible edge of the course. Now, as on the Wii, it only goes when it falls off the course.
- **Grumble Volcano:** the falling ground uses its own 100cc and 50cc timings in those classes.
- The speedometer (SELECT) is remembered per license.

- **Faster menus and races:** each frame is built while the last one draws; the next race in a Grand Prix or VS set reuses the racers, items and effects already loaded; course textures keep more of the Wii's detail and go to video memory by priority; every opponent at full detail on New 3DS; CPUs drift by hand as on the Wii; GP, VS and Battle pause as on the Wii (Continue Game, Quit Game) with the race frozen behind; the course preview fades in and out; Wario's Gold Mine carts, Moonview Highway's rails, Cataquacks and Blue Shells at merges behave as on the Wii; the Old 3DS runs every course.

- **Online multiplayer:** a new Online button on the main menu. Host a race or join one by typing the host's 16-digit code on a number pad, in menus made from the Wii game's own Wi-Fi screens: the Wi-Fi menu buttons, the friend code pad and the room's player cards with everyone's driver and license name. Up to 12 players race VS on the host's course. The consoles connect straight to each other, so there's no server to pay for or go down. After a race, the host picks the next course while everyone else waits in the lobby. Online races can't be paused, as on the Wii. A player who can't reach another directly gets their kart through the host. If a player goes quiet, their kart races on as a CPU until they come back.
- **Online races agree:** every console decides its own item roulette, the items it throws and whether its own kart is hit, and tells the others, so everyone sees the same items and hits. The results use each console's own finishing time, so every screen shows the same order; a player who drops out is placed last.
- **Online races start together and the other karts move smoothly:** the host names a start time half a second ahead and every console begins its countdown at that moment by its own clock, so nobody's GO! comes early. Each console replays the other karts' paths a fraction of a second behind (about 0.04 s on a good connection, more on a poor one) instead of moving them to each position as it arrives, so they no longer jump or stutter on uneven Wi-Fi.
- **Same Wi-Fi, no code:** a player on the host's Wi-Fi sees the host's race on the number pad and presses **Y** to join it.
- Online after a race: the host's lobby stays open while it picks the next course, so the others are back in when it gets there; a joiner whose host has left is told so; a trick is never lost to a dropped packet.
- **Official builds only:** consoles only race consoles with the same official build.
- **Licence:** everything new in 0.8.0 and later is under the MKW 3DS Licence (licenses/MKW3DS-LICENSE.txt): you can read it, build it for yourself and contribute to it, but not publish it, copy it into another port or share builds containing it. Earlier versions stay MIT; see NOTICE.
- **Time Trial ghosts** (with ThePhilosophicalOne's retail-accuracy work): race the staff ghost, the expert staff ghost or your own best run, or race alone; **Y** watches a ghost's replay. Ghosts are see-through, start with you, never draft or collide, and slow down and fade out after their finish.
- **Windows builder installs what it needs:** double-click `Build MKW CIA.bat` and it offers to install anything missing (Python, Git, Node.js, a C++ compiler with winget, and devkitPro with its own installer).
- **Docker build** (sgrontflix's pull request): build the game with one command on any computer that has Docker. On ARM computers it runs the x86-64 image through Docker's emulation (#129).
- **Retail race camera** (from ThePhilosophicalOne's pull request): the original game's chase camera, with its wall avoidance, the field of view widening on boosts, the lag when you're blown up, the half-pipe swing and the look-behind view (X or ZL); Bullet Bill and cannon views as before.
- **Closer to the original game** (also from ThePhilosophicalOne's work): racers respawn on the original grid of places around the respawn point; CPUs far from every player skip most course objects, as on the Wii; objects only react to a kart that isn't already spinning or tumbling; Rainbow Road's star rings; the original stuck-recovery and moving-road rules.
- The lap counter and Lakitu use the highest lap reached: reversing over the finish line no longer takes a lap off.
- Wario's Gold Mine: the item boxes on the minecart line move at the carts' speeds.
- The course preview skips on A only, from its second second, so a press carried over from the menus can't skip it.
- **Settings page** (the Wii's Settings button on the license screen): presets, or Custom with Texture Quality, Bloom, Opponent Detail, 800px Mode and Minimap 30/60 fps, with a live preview on the upper screen; a **CRT look** (L+SELECT in a race). It replaces the Graphics option. Old 3DS keeps the light settings.
- **Timer** and **Map** in License Settings: the race time on the lower screen Off, Minimal or Full, and a map that turns with your kart (the new default) or stays fixed. The whole-course view (tap the lower screen) stays fixed.
- **Sound** follows System Settings: mono, stereo or surround. In surround, sounds behind you come from behind.
- Pressing A while already holding R no longer hops: R drifts when you press it with A held, and brakes otherwise.
- Mirror: the lower-screen map lines up with the karts and items on it.
- **Coconut Mall:** the big Pianta between each pair of escalators is back.
- Circle Pad: a released pad resting slightly off centre no longer keeps steering.
- Notification LED: Waluigi's second colour is purple.
- Builder (Windows): a C++ compiler installed with winget, MSYS2, llvm-mingw or w64devkit is found even when it isn't on PATH; the menu movie step no longer fails when a virus scanner holds its files.
- **Staff ghost unlocks:** beating a course's staff ghost time in Time Trials now counts, so the expert staff ghost appears and the unlocks that need them (Funky Kong among them) trigger (#132).
- **Every game file is packed:** the game folder on the SD card is three packs (`menu.pak`, `race.pak`, `stream.pak`) and the program. The first start copies those few big files instead of about 1,900 small ones, which on a 3DS took tens of minutes. The copy screen shows its speed and the minutes left; after it, the game reads the copy on the SD card, which is faster than reading from inside the CIA (thanks to Codiak540's measurements in pull request #40). 0.7.0's old game folders move to `sd:/3ds/mkw-3ds/old-files` (delete it on a computer to free about 2.7 GB). This also ends Windows' "0x80070052" copy error (#128).
- **Smoother frames:** frames paced to the screen (no microstutter from replaced frames), course triangles reordered for the 3DS's vertex cache, racer models welded, and course objects reset as the race starts.
- **Race loading picture:** while a race loads, the top screen shows a still from your disc's own opening movie with the logo and a bouncing "LOADING...", made from your disc by the builder.
- Old 3DS and New 3DS: an opponent that runs out of memory loading in full detail is loaded in low detail instead of the race failing ("Load Failed: Opponent Graphics", #121).
- **Builder:** Windows on ARM laptops (Snapdragon) can build, using the x64 tools through Windows' own emulation (#129). The step that crashed on some Windows PCs at "runtime voice tables" no longer needs the unicorn package (#130).
- Thanks to **ethanseagull** (Mario Kart WiiDS) for his work in this release.

Known issues:
- The Wii's staff ghosts can drift from their run (the expert staff ghost goes off course on some tracks). Ghosts you record on the 3DS replay exactly.
- Online play has been tested with two consoles; races with more players are new.

# 0.7.0: Redux merge

Epic's Mario Kart Wii 3DS Redux is now the game, by her permission, on top of this project's builder and quick updates. Every player must build again in a new, empty folder.

- **Every mode:** Grand Prix in 50cc, 100cc, 150cc and Mirror with award ceremonies and the staff credits; Time Trials; solo and team VS; Balloon Battle and Coin Runners on all ten arenas.
- **All characters and vehicles**, including the unlockables, and your own 3DS Miis as drivers.
- **Four licenses** with saved settings, records and unlocks.
- **Epic's two-screen menus**, race results and maps, with the Wii's materials, animations, particles and audio.
- **Dynamic shadows** and **notification LED** effects, set per license.
- Wario Bike handlebar position; Swoopers' bodies in Dry Dry Ruins.
- Old 3DS: Rainbow Road, Dry Dry Ruins, Bowser's Castle, Waluigi Stadium and Koopa Cape load again.
- Builder: rebuilt around Redux's converted files; the CIA is small and the game reads its files from the SD card (`--embed-assets` keeps them in the CIA).
- Builder: a fresh build no longer stops at the course material overlay; devkitPro is found on any drive; folder paths with non-English letters, out-of-date devkitPro and synced folders are explained; failed movie frames are retried; Python package errors are shown; long steps report that they are still running; a click no longer freezes a Windows console; Linux instructions.
- Old 3DS: opponents use low-detail models when memory runs short, so races load instead of crashing; big file reads no longer split the heap; a 128 KiB main stack replaces the one that overflowed at start-up.
- Staff credits still play without the console's Mii resource.
- Builder update (same version): Windows packaging no longer stops at the last step with "Invalid menu movie path"; the builder checks for the C++ compiler at the start; Linux instructions cover devkitPro's install script (Intel or AMD computers only).
- Builder update (same version, 14 November): Windows tries each C++ compiler it finds and uses one that works; a virus scanner holding a movie frame no longer stops the build; Python 3.11 gets a NumPy that supports it (Evan-H-Rosenthal, #127).

Changes retained on top of the existing port, grouped by feature; withdrawn experiments, packaging-only revisions and unfinished investigations are excluded.

## Interface and menus

- Updated HOME banner conversion tools while keeping source inputs external to the repository.
- Bounded menu background residency, reclaimed retired models before replacement loads and retried failed backgrounds to prevent disappearing mode models.
- Restored the Grand Prix trophy's original diffuse lighting, weighted metal reflections and wood-base opacity.
- Restored the Time Trials stopwatch's metal and glass material combinations and reflection transforms.
- Restored the VS flagpole's environment mapping and the flag fabric's original lighting and tint.
- Restored both Battle balloon material combinations, including their reflections, intermediate clamps and mixed opacity.
- Restored the original title prompt, fades, looping glow and button confirmation feedback.
- Fixed missing title prompts, borders and confirmation controls caused by incomplete preloading.
- Restored menu movement, scaling, opacity and selection animations through the original layout hierarchy.
- Fixed transparent controls failing to reappear when deselected.
- Fixed duplicated Main Menu titles and incorrect bindings between text and glow layers.
- Rearranged menu content across both screens and corrected title, description, button and model placement.
- Fitted menu text proportionally instead of squeezing long labels horizontally.
- Corrected the size and proportions of Main Menu titles such as Single Player and Mario Kart Channel.
- Applied Main Menu confirmation squash and stretch to the glow while preserving the text and shadow proportions.
- Corrected the horizontal width of the Mario Kart Channel title on the bottom screen.
- Restored native menu fonts, text shadows, selection colors and button confirmation feedback.
- Fixed missing strokes, clipped text and incomplete digits caused by font atlas trimming.
- Standardized text clarity across race descriptions, Grand Prix results and Time Trials information.
- Corrected license card scaling, centering and title-screen preview proportions.
- Added the missing transitions between the title screen, license selection and Main Menu across both screens.
- Used the most recently selected existing license card on the title screen while retaining its light sweep.
- Added title background randomization under the established selection conditions.
- Corrected character and vehicle preview positions, name bars and performance lists.
- Used the corresponding original model animations and voices for character and vehicle confirmations.
- Corrected vehicle confirmation rotation counts, the final orientation and continuity when returning from drift selection.
- Fixed missing decorative-model entrance and exit motion at character selection boundaries.
- Kept identical decorative models continuous between adjacent pages.
- Restored selected cup emblems growing, rising and displaying their names.
- Centered cup emblems and labels using the icons' visible bounds.
- Corrected transition distances and return speeds between cup selection, course selection and confirmation.
- Fixed cup emblems briefly reappearing and top-screen text remaining during race confirmation.
- Added fades to the small preview movie, course name and full-screen movie on Grand Prix confirmation.
- Corrected character and vehicle movement around the confirmation window for random and sequential course selection.
- Restored the appropriate buttons and backgrounds for race confirmation, quitting and error messages.
- Fixed underlying menu text showing through message windows.
- Fixed bright edges and vertical seams in the scrolling striped background.
- Fixed mismatched upper and lower rings in the loading tire animation.
- Restored mode-specific pause controls, entrance animations and confirmation feedback.
- Fixed missing text, borders or backgrounds after repeatedly opening the pause menu.
- Prepared commonly used pause and quit-confirmation assets in advance.

## Licenses, rules and records

- Restored the omitted Mii Outfit B unlock-message entry so subsequent rewards display their correct text and models without changing saved unlock flags.
- Added persistent loading and saving for four license slots.
- Saved the most recently used license slot and restored it on startup.
- Saved each license identity with its corresponding Mii data.
- Retained backup loading and error messages for corrupted saves and failed writes.
- Combined shared license data reads to avoid reading the same save separately for all four slots at startup.
- Replaced save CRC32 calculations with a lookup table.
- Fixed early pages such as the title screen overwriting saved rules with defaults.
- Saved VS and Battle rules separately for each license and restored them on startup.
- Preserved valid rule selections when returning from the rules page, following the original behavior.
- Fixed failed rule saves updating the in-memory cache too early and preventing retries.
- Consolidated rule persistence when leaving the page.
- Fixed incomplete race-state resets when restarting certain modes.
- Corrected visibility and navigation for locked characters, vehicles and cups.
- Set the default engine class to 50cc when entering Grand Prix.
- Disabled the speedometer by default in every mode.
- Corrected transparency, animation and the stopwatch graphic behind Best Time on the Time Trials records page.
- Corrected Time Trials HUD placement, result descriptions and record digits.
- Saved dynamic shadow settings, LED mode and LED brightness per license.

## Miis and character models

- Preserved original color values in transparent face texels across race, menu and award expressions to prevent black facial patches.
- Replaced the question-mark result icon with the selected Mii portrait on individual and team result boards.
- Added native 3DS Mii selection and portrait rendering.
- Corrected license-card Mii portrait orientation, proportions, lighting and frame coverage.
- Fixed edited Miis incorrectly failing to save.
- Preserved native Mii hairstyle, facial-feature and accessory parameters.
- Opened the system Mii list after selecting Mii Outfit A or Mii Outfit B.
- Kept the selected racing Mii independent of the license's bound Mii.
- Added Mii racing bodies and seating poses for the corresponding size, gender and outfit.
- Added Mii vehicle resources for racing, vehicle selection, teams and award ceremonies.
- Used the appropriate native head, expressions, colors, portraits and voices for each Mii.
- Fixed Mii Outfit B unlock indices being confused with race character IDs.
- Fixed vehicle selection models disappearing after choosing a Mii.
- Restored Mii character and vehicle confirmation voices.
- Fixed the Mii race name incorrectly displaying Rosalina.
- Fixed vertical navigation targets not matching the visible Mii button positions.
- Waited for character selection to finish rendering after the Mii selector returned before playing the confirmation animation.
- Fixed Mii glasses and other transparent accessories rendering as opaque rectangles.
- Applied consistent transparency cutouts to Mii accessories in dynamic shadow and bloom captures.
- Restored Mii head lighting, highlights and Star color handling.
- Corrected the personal Mii's placement, neck connection and hair occlusion in the staff credits group photo.
- Fixed normal steering selecting incorrect facial expressions and blinking producing black faces.
- Fixed intermittent Toadette braid physics jitter and pose updates.
- Fixed black polygons around Funky Kong's trouser cuffs.
- Fixed Pokey's eyes appearing to have a white overlay.
- Fixed Rosalina's Luma appearing gray during the award ceremony.

## Race flow, cameras and CPU drivers

- Corrected the paired hallway Thwomps' return path and final turn angle on N64 Bowser's Castle.

- Stopped the lightning shrink timer from repeatedly triggering the damage animation after the initial reaction ends.
- Restored cup, course, mode and engine-class information during course intros.
- Extended intro text coverage to Battle arenas.
- Corrected clipping and placement of intro text, LAP, GO and result digits.
- Fixed the bottom-screen wide-angle intro camera clipping into terrain in certain scenes.
- Fixed camera clipping during the Dry Dry Ruins intro.
- Added smooth transitions for camera pitch changes during races.
- Smoothed entry into and exit from the Bullet Bill camera.
- Set the cannon-flight camera pitch to 1 degree.
- Distinguished normal airborne bike poses from cannon-flight poses.
- Fixed ordinary falls incorrectly using the horizontal cannon-flight pose.
- Added the rear-view camera and corrected its position, target and orientation.
- Increased the neutral dead zone for small analog stick movements.
- Adjusted trick and wheelie button mappings and added the corresponding ZR action.
- Required at least 80% downward stick input to throw an item backward.
- Fixed ordinary race collision feedback and certain obstacle hit callbacks being incorrectly cleared.
- Added driving, avoidance and stuck-recovery handling for the corresponding CPU difficulty levels.
- Corrected random CPU character and vehicle assignments using the original selection rules.
- Fixed some CPU drivers slowing down when the player braked.
- Corrected CPU recovery conditions near walls and flowing water.
- Corrected CPU trick eligibility across ordinary takeoff, jump pads and damage states.
- Fixed post-race driving on GCN DK Mountain following stale route state and repeatedly hitting walls.
- Restored GP and VS starting-grid order and inheritance of the previous race's finishing positions.
- Preserved the current starting positions when restarting a race.
- Fixed lap-sign Lakitu failing to appear in certain races.
- Added terrain clipping prevention for the wrong-way Lakitu.
- Fixed the wrong-way Lakitu retaining an abnormal floating trajectory after an uphill section.
- Added terrain clipping prevention to lap-sign Lakitu movement on complex terrain.

## Award ceremonies and staff credits

- Restored live diffuse lighting and rotating metal reflections for all nine award trophies while retaining their gold, silver and bronze material frames.
- Moved the award trophy and its emitter left with the result-page exit transition before hiding them off-screen.
- Added Grand Prix award scenes, camera rails, actors and trophy presentation.
- Added driving, expressions, crowds and scene animations to award ceremonies.
- Added missing rainbow, smoke, confetti and firework effects to award scenes.
- Fixed award scenes failing to load because of resource-directory ordering.
- Prepared award camera rails in advance to avoid allocating memory during camera cuts after the heap was locked.
- Corrected award content, text and team results across both screens.
- Reduced repeated processing of non-player models and lighting in award scenes.
- Fixed award scenes using the old incorrect rainbow material.
- Added the movies and subtitles for the normal and full endings' staff credits.
- Corrected staff subtitle control order, movie framing and group photo placement.
- Reduced both staff movies to approximately 30 fps while preserving the original audio and subtitle clock.
- Fixed crashes when entering a race after viewing the staff credits and returning to the title screen.

## Offline Battle modes

- Added offline Balloon Battle and Coin Runners across all ten arenas.
- Added the missing Battle mode, arena selection, team assignment and rules pages.
- Added CPU, vehicle, item, arena-order and win-target settings to Battle rules.
- Added balloon damage, stealing, loss, respawning and scoring.
- Restored balloon attachment points and physics constraints relative to the vehicle body pose.
- Fixed balloons shaking, jumping unpredictably or floating upward continuously.
- Blocked vehicle input while the racer was hidden after losing all balloons.
- Restored the blackout and respawn transition after losing all balloons.
- Added coin spawning, airdrops, drops, collection, stealing and recycling states.
- Added arbitration and deferred submission for competing attempts to collect the same coin.
- Fixed mismatches between coin collision positions, visual offsets and CPU target positions.
- Added coin ground binding, water states and arena-specific height offsets.
- Corrected stationary coin rendering and coin attachment to moving platforms.
- Added coin spawn scaling, rotation, collection and stealing effects.
- Restored the three-dimensional coin stack and column layout in Coin Runners.
- Added Battle CPU navigation, target selection, item use and starting behavior.
- Added live Battle rankings, individual scores, team totals and cumulative results.
- Fixed the same round's score being added again when re-entering the results flow.
- Restored controls, looping animations and team-score changes for both Battle result pages.
- Fixed overlapping Battle results, incorrect mode labels and engine-class text.
- Restored the appropriate Battle ending and team victory or defeat music.
- Changed the white fill of bottom-screen ranking digits to each team's color while preserving the black outline.
- Restored the original red and blue team-score colors on the top screen.
- Fixed overlapping character portraits on the Teams page.
- Fixed the Battle minimap to the full-arena view.
- Fixed forward-thrown Fake Item Boxes immediately hitting their owner in Battle.

## Items and course objects

- Destroyed Red Shells that remain locked onto a racer after that racer finishes.
- Added missing animation banks and state transitions for course objects.
- Fixed invalid poses caused by interpolation reading beyond the final animation frame.
- Added missing vehicle and item hit handling for objects including bats, Piranha Plants, cannonballs and rolling iron balls.
- Restored hit and recovery handling for wooden crates, factory blocks and other breakable objects.
- Added hiding, recovery and fragment resources for DK rocks destroyed by items.
- Restored target-facing behavior and hit feedback for the Piranha Plants on GCN Mario Circuit.
- Added reactions and recovery when Moonview Highway traffic was hit by powered-up racers or items.
- Restored Chain Chomp mouth morph animations.
- Added leaf-pile scattering, recovery and item drops.
- Restored the original hit feedback when powered-up racers contacted course obstacles.
- Added attachment relationships for moving platforms, bridges, disks and carried items.
- Corrected collision and CPU traversal when the bridge changed on DS Delfino Square.
- Corrected coins and items riding large rotating disks.
- Fixed SNES Ghost Valley walls losing collision on later laps without changing visually.
- Made SNES Ghost Valley ghosts face the camera using their billboard rules.
- Fixed stationary Thwomp Desert quicksand making vehicles and CPU drivers bounce continuously.
- Fixed Thwomp Desert quicksand incorrectly triggering jump tricks.
- Made vehicles sink into the terrain when falling into the center of Thwomp Desert.
- Fixed Grumble Volcano Fire Snakes disappearing before contacting a racer.
- Corrected Thunder Cloud model selection, scale and height above the player and opponents.
- Restored the Thunder Cloud face, lightning parts and flash timing.
- Corrected the overly dark lighting on the Thunder Cloud's lightning model.
- Expanded item warnings to cover more dangerous items and powered-up racers.
- Corrected item warning icon movement, direction and red flashes.
- Added the corresponding warning sounds beyond the existing shell alerts.
- Corrected Bullet Bill route progression and ground following on GBA Bowser Castle.
- Corrected Bullet Bill successor waypoint selection using the original branch order.
- Fixed Bullet Bill weaving and direction handling on sloped terrain.
- Made Bullet Bill ignore the appropriate obstacle collisions while retaining racer-hit feedback.
- Fixed items remaining held during cannon flight when they should have been cleared.
- Corrected dropped-item lifetimes, capacity-based recycling and landing states.

## Scene materials and rendering

- Restored the original white environment highlights in the Thunder Cloud's eyes.

- Restored the original lava color layers on N64 Bowser's Castle, including lava pillars and splash models.

- Restored spectators' original light-texture combinations and kept their lighting maps fixed.
- Restored the original internal lighting alpha for Peach Beach Nokis and a Bowser Castle crowd material to correct their dark appearance.
- Kept spectator crowds at their near-model appearance to prevent distance-dependent lighting changes.
- Restored the original GX lighting channels and environment reflections for racing characters and vehicles.
- Preserved source normals during GPU skinning and applied the corresponding normal transforms.
- Restored original course lighting, fog and supported layered material combinations.
- Fixed missing blue-purple layers and scrolling textures on half-pipe trick panels.
- Corrected boost-panel transparency, color combinations and independent texture coordinates.
- Corrected the sky-cloud blending equation on Peach Beach.
- Corrected Mario Circuit sky texture seams and Daisy Circuit cloud sampling.
- Restored the fixed sky rainbow and corrected its material binding.
- Fixed reflected Coconut Mall tree trunks failing to show their intended light color.
- Restored layered materials and environment reflections on supported statues.
- Fixed statues such as those on Daisy Circuit losing shading after lighting optimizations.
- Fixed Wario's Gold Mine flags to dark baked lighting.
- Used the same flag model at near and far distances to prevent color changes at LOD transitions.
- Fixed certain Maple Treeway models appearing white because of incorrect environment-reflection combinations.
- Added missing water materials on courses including Daisy Circuit, DS Delfino Square and Dry Dry Ruins.
- Restored original bloom parameters and adjusted composition strength and tint for the 3DS display.
- Adapted the relevant scene and menu presentation to the 400x240 aspect ratio.
- Corrected shared resources, depth and render state between the two stereoscopic views.
- Added and organized mipmap chains for static scene textures.
- Corrected distant-texture mip transitions and sampling artifacts on hardware.
- Applied targeted sampling adjustments to selected Mushroom Gorge and N64 DK's Jungle Parkway road surfaces and DS Delfino Square signs.
- Applied start-line sampling rules to the actual geometry without affecting grass and walls sharing the same texture atlas.
- Restored separate opaque and translucent drawing for course objects.
- Corrected color and alpha translation for grass, transparent objects and layered surfaces.
- Corrected live-screen capture, orientation, texture formats and stereo-eye state.
- Limited course-screen captures to scene content so countdowns and HUD elements were excluded.
- Restored missing Funky Stadium screens and Block Plaza dynamic displays.
- Added moving roads, bridges and course objects to the dynamic minimap.
- Corrected inverted minimap item icons, explosion-ring orientation and portrait outlines.
- Regenerated Bowser's Castle rotating-corridor minimap frames without the roof.

## Particles and visual effects

- Restored the original large and small statue fire effects and proximity triggers on N64 Bowser's Castle.

- Added missing vehicle particles for starts, burnouts, drifting, landings and road contact.
- Added missing activation and stopping conditions for leaf-area and chimney particles.
- Restored layered start smoke emission and rear-wheel contact conditions.
- Added CPU boost flames, drift sparks and wheelie wind effects.
- Corrected inward-drifting bike spark direction and placement along the inner side.
- Added missing bike brake smoke, scraping sparks and surface-specific dust.
- Added the relevant paths for shallow-water wakes, submerged bubbles, wheel sprays and spinning water splashes.
- Corrected the relationship between original water-contact states and particle emission positions.
- Added missing Fake Item Box fragments, power-up smoke and electrical effects.
- Restored the original texture combinations for Bob-omb and Blue Shell explosion cores.
- Restored fixed environment lighting on explosion cores to prevent them appearing too white after dynamic lighting was removed.
- Made blue smoke trigger on every valid Blue Shell explosion.
- Added missing lava-pillar splash effects on Bowser's Castle and Grumble Volcano.
- Added lava effects to grouped eruption vents in the latter part of Bowser's Castle.
- Added missing cannon smoke on GCN DK Mountain and Maple Treeway.
- Added the corresponding cannon-flight particles and speed presentation.
- Fixed phase jumps in Rainbow Road debris and star particles.
- Made boost panels and boost ramps clear ink from the screen.
- Added fades to Blooper's screen-darkening effect.

## Dynamic shadows and tire contact shadows

- Added dynamic silhouette shadows for the player's character, vehicle, tires and accessories.
- Used the course sun or the corresponding fixed light source to determine shadow direction.
- Fixed distant scenery bounds distorting the calculated light direction on courses such as Coconut Mall.
- Reversed Moonview Highway shadow direction and applied the established length cap.
- Added tire-layout contact patches for karts, three-wheelers and bikes.
- Adjusted contact patch length, width and placement for tire width and vehicle type.
- Fixed bike contact patches being too short.
- Matched contact patch color and coverage to the dynamic shadow.
- Fixed bright edges around tire contact patches and their boundaries with dynamic shadows.
- Added contact patch fades for takeoff, landing and state changes.
- Set the contact patch ground-clearance cutoff to 25.
- Disabled tire contact patches during pit, water and lava rescue states.
- Disabled tire contact patches when vehicle roll exceeded 40 degrees.
- Kept only the rear tire contact patch during bike wheelies.
- Disabled contact patches on specified vertically moving platforms and suspension bridges.
- Retained contact patches on working horizontal platforms such as those on Grumble Volcano and Toad's Factory.
- Limited contact patch projection stretching to prevent abnormal elongation in bowls.
- Capped dynamic shadow stretching at 1.5 times its reference length.
- Fixed a second, mirrored shadow appearing on the opposite side of DK Summit bowls.
- Fixed missing and fragmented shadows on flat roads, slopes, road decals and road-to-grass seams.
- Fixed missing dynamic shadows in hazard areas, on sand and on moving terrain.
- Fixed missing shadows and floating contact patches on Grumble Volcano moving platforms.
- Projected shadows onto the underlying terrain when driving through snow instead of onto the snow surface.
- Faded shadows smoothly when Rainbow Road sections changed road opacity.
- Added shadows for lap-sign, wrong-way and rescue Lakitu.
- Combined overlapping Lakitu and vehicle dynamic shadows without darkening the overlap twice.
- Fixed oversized Lakitu static shadows when dynamic shadows were disabled.
- Fixed bright borders where Lakitu and vehicle shadows merged.
- Fixed crashes when pressing START to open the pause menu after the shadow changes.
- Added a per-license dynamic shadow option enabled by default.

## Sound and music

- Made menu music replacement atomic and retired detached music instances to prevent overlapping BGM after settings changes.
- Kept audio automation on a continuous audio-thread clock during saves and loading while preserving game-controlled sound expiry.
- Raised audio refill priority and split scene reads into smaller pieces with active-stream refills between them.
- Restored the original voice ranges, fallback behavior and parameters for character and vehicle confirmations.
- Added missing sounds for damage, wall impacts, vehicle collisions and selected course obstacles.
- Added missing special collision sounds such as Coconut Mall traffic impacts.
- Restored course animal, moving-object and animation-linked sounds.
- Corrected cow and cowbell event routing and playback.
- Restored water ambience, splash sounds and selected short finish cues.
- Fixed ADPCM loop crackling in the second-lap cue and its rising high-note tail.
- Fixed duplicated opening-movie audio and asynchronous PCM queue ordering.
- Reduced the opening movie to approximately 30 fps while retaining its original audio track.
- Fixed opening audio repeating when multiple licenses existed.
- Adjusted the balance between sound effects and music to reduce excessive volume and distortion.
- Added the ordinary Bob-omb explosion echo and extended the audible range of the corresponding explosion sounds.
- Increased the playback priority of Lightning audio.
- Fixed item-box pickup sounds interrupting crowd cheers.
- Kept result music playing during loading after a race.
- Prevented ordinary sounds from the next race mixing into result-page loading.
- Managed sound instances by player category and event requirements.
- Added distance priority and stealing hysteresis for dense positional sound playback.
- Adjusted sound competition in response to truncation during simultaneous effects on Chain Chomp Wheel.
- Moved character voices and required sound resources to on-demand caching.
- Retained audible events outside the camera view, including item warnings from behind.

## Notification LED and settings

- Added item and key-event effects for the 3DS notification LED.
- Added Off, Items, Items + Events and Items + Events + Drifts modes.
- Added LED brightness adjustment from 50% to 100% and disabled LED effects by default.
- Fixed the brightness menu showing only 0 and 100.
- Made all game-owned LED effects fade out when ending or being canceled.
- Assigned drift effects the lowest LED priority.
- Prioritized Rainbow Road's final lap, item warnings, electric hits, other item effects, ordinary hits and drift effects in that order.
- Used pure red for ordinary damage while retaining item-specific damage colors.
- Used pure green for Green Shell hits.
- Used pure blue for Blue Shell launches and pure blue-to-white transitions for Blue Shell hits.
- Used yellow for Lightning, Thunder Cloud and electric-obstacle hits.
- Matched orange-red item-warning flashes to the corresponding warning cadence.
- Fixed item warnings overriding the following damage flash.
- Added an extra three-frame delay to damage LED effects.
- Added audio-start acknowledgments for boosts and item events with matching sounds.
- Unified Mushroom, Golden Mushroom and dropped Mushroom LEDs to trigger three frames after actual activation.
- Cycled Mushroom and boost-panel colors through yellow, pink, red and purple.
- Matched each single-boost LED cycle to the corresponding boost duration.
- Distinguished single Golden Mushroom activations from repeated rapid use.
- Added the corresponding sustained color cycles for Star, Mega Mushroom and Bullet Bill.
- Added gray to the existing Mega Mushroom and Bullet Bill palettes.
- Flashed orange-red with each POW cue.
- Matched Thunder Cloud LEDs to model flashes and followed activation with the yellow electric-hit effect.
- Triggered a white flash when a Blooper affecting the player was activated.
- Used a smooth rainbow gradient for Rainbow Road's final lap.
- Cycled drift colors while charged sparks were visible and flashed cyan or orange on release.
- Used the original texture's magenta countdown and blue start colors for the starting lights.
- Replaced the blue start effect with a red damage flash on burnout.
- Added two-color character confirmation effects sampled from specified locations on Standard Kart textures.
- Delayed the second character color until the first had fallen to 10% brightness.
- Applied the specified colors and ordering for King Boo, Toad, the Mario family, Yoshi and Toadette.
- Replaced nearly red character theme colors with pure red.

## Loading, memory and performance

- Reorganized VRAM, ordinary heap and LINEAR memory use for course textures and models.
- Reduced repeated character skinning, normal processing and rigid-part calculations.
- Added visibility culling for models, mesh sections and rigid parts.
- Reused identical poses and render state for consecutive matching materials.
- Shared shadow captures and related dynamic resources between both eyes at the same simulation tick.
- Reduced duplicate live-screen captures and intermediate buffers.
- Loaded effect and sound resources according to the current scene and actual dependencies.
- Avoided keeping unrelated effect libraries resident while retaining required recursive child-effect resources.
- Optimized spatial queries and submission for tire contact patches.
- Decoupled input and physics updates from contact patch drawing decisions.
- Disabled unnecessary runtime logs and diagnostic output in release builds.
- Added checkpoint-based indoor and outdoor visibility regions for Bowser's Castle.
- Added model fingerprints to castle region data and fell back to full drawing on a mismatch.
- Switched castle visibility regions at the entrance after the rotating corridor and near the final loop.
- Added the original low-detail character and vehicle models for opponents.
- Selected opponent LODs using distance, field of view and vehicle scale with switching hysteresis.
- Progressively omitted opponent front wheels and driver models at the farther LOD tiers.
- Kept full-detail models for the player, intros and results.
- Merged LOD models into race.pak and shared duplicate texture references.
- Fixed greatly increased course-loading, pause and resume times after LOD integration.
- Sampled player lighting textures every five simulation ticks and interpolated between samples.
- Used fixed lighting for static scenery and opponent materials that did not need dynamic updates.
- Restored full lighting for Item Boxes and Fake Item Boxes within the specified near range and blended the distance transition.
- Switched thrown items to their corresponding fixed-lighting path.
- Reduced temporary work in stable lighting-texture sampling and sound-distance sorting.
- Added adaptive animation update budgets with hysteresis for opponents and crowds.
- Exempted the player's own pose and head-turning animations from adaptive frame reduction.
- Retained per-tick updates for the player's effects while allowing lower update rates for opponents and scenery.
- Cached firebar texture phases within a bounded loading-time budget instead of synchronously reading each phase during racing.
- Adjusted worker-thread core assignments and priorities on New 3DS.
- Added atomic state rechecks after rendering-buffer wait timeouts.
- Cached identical vertex layouts, buffer configurations and texture-combiner register state to reduce duplicate GPU commands.
- Reused unchanged texture and floating-point uniform state to avoid submitting identical data again.
- Fixed missing shadow spatial-index restoration after resuming from pause making the rest of the race consistently heavier.
- Kept the static course loaded during pause while releasing reloadable drivers, vehicles and active-object resources.
- Moved the oversized renderer object off the main-thread stack to fix a startup crash.
- Prepared license portraits earlier to reduce loading stalls during the title transition across screens.

# 0.6.0: two-screen menus and Epic's race overhaul

Needs a new build: the converted game files changed.

**Two-screen menus (MiniBandit)**
- The Wii menu buttons and art are on the lower screen, with touch: tap a button to choose it.
- The highlighted choice is shown large on the top screen (characters, vehicles, cups and courses).
- The Wii menus' striped background, title bar and Back button.
- Course tour: during the fly-over before a race, the lower screen shows the whole course with the camera moving along it.
- The pause and end-of-race menus' buttons are on the lower screen (touch), with the frozen race behind the pause menu.
- The main menu's group frames no longer flash.

**Race overhaul (Epic0522)**
- Course materials, texture filtering and mipmaps closer to the Wii; Mario Circuit's rainbow; scrolling water.
- Driver and vehicle animation, look targets and attachments; the normal falling animation instead of the cannon one.
- Rosalina's Luma.
- Bike scrape sparks, standstill A+B smoke and charge sparks, cannon streaks, surface, water and creature effects.
- Course objects: traffic, penguins, bats, Piranha Plants, falling rocks, crates, Chain Chomp, Lakitu.
- Items: collision, lifetime and guidance; held items kept through cannons; item boxes follow moving road.
- CPU drivers: steering, drifting, avoiding obstacles, recovering when stuck; the Wii's roster rules.
- Save data with four licenses, checksums and backups; unlocks and best times carried over.
- Race, object, item and voice sound fixes; faster drawing of opponents and course objects.
- Mii statue portraits on five courses.

**Fixes**
- Circle Pad up/down tilts the kart in the air (#56).
- The lightning-hit pose no longer plays for the whole time you're shrunk (#64).
- The cannon launch pose no longer plays on every jump (#39); Toad's Factory conveyor boxes are drawn (#44); the driver's wheelie voice plays again.
- Menu cadence (DarthMDev, #41); Balloon Battle and builder fixes (#47, #53).
- Old 3DS: course objects switch to low detail sooner and fewer particles are drawn, after Codiak540's Old 3DS tests.

**Builder**
- Converts the credits movies, so the credits could come later as a quick update.
- Building from an exFAT or FAT drive on macOS works (hidden `._` files were read as game files).
- Fresh builds no longer stop at step 8 or 9 (missing Mii portrait files #80, and a Moo Moo Meadows cow export error).
- The launchers reinstall the Python packages whenever the build environment can't import them (#79).

**The race overhaul in detail (Epic0522's list)**

**Rendering and course materials**
- Preserve original texture filtering, LOD bias and complete mip chains in VRAM.
- Correct alpha, depth and back-face culling behavior in world materials.
- Keep selected driveable mesh surfaces at LOD0 to preserve fence and grating detail.
- Apply the accepted LOD0 exception to Moonview Highway cutout materials.
- Restore Mario Circuit's distant rainbow and correct sky texture bindings.
- Preserve authored course UV animation and object material animation tracks.
- Retain flat water geometry with scrolling textures.
- Correct bloom edge handling and compositing while retaining the main project's existing intensity and tint.
- Include offline default Mii textures for course billboards and vehicles, plus 30 statue portraits across five courses.

**Drivers, vehicles and effects**
- Correct in-race driver and vehicle animation, look targets, attachments and Toadette's braids.
- Use the normal motorcycle falling animation for ordinary falls.
- Apply Blooper darkening to both the driver and vehicle.
- Adjust effect attachment points for giant and shrunken racers.
- Include Rosalina's Luma companion behavior and required resources.
- Restore inside-drifting motorcycle body scrape sparks, including Dolphin Dasher.
- Restore stationary A+B wheel-spin smoke and charge sparks.
- Restore cannon streaks and associated course effects.
- Correct surface, landing, water, opponent and creature effect handling.
- Resolve recursive effect and texture dependencies into course-specific banks.

**Course objects, items and cameras**
- Integrate targeted collision, damage and animation corrections for traffic, penguins, bats, Piranha Plants, falling rocks, iron balls and crates.
- Keep Lakitu's lap-sign presentation above nearby ground during its motion.
- Restore Chain Chomp mouth animation and wrong-way sign flashing.
- Correct item collision, lifetime, guidance and discarded-item recovery behavior.
- Preserve held items through cannon launches.
- Make item boxes follow deforming driveable surfaces, including Bowser's Castle and Rainbow Road.
- Correct Rainbow Road debris and stardust animation timing.
- Correct race camera collision, sweep history and respawn camera reset.

**CPU drivers and race data**
- Integrate CPU steering, drift, obstacle avoidance and stuck-recovery corrections across difficulty levels and Grand Prix conditions.
- Correct post-finish automatic driving behavior.
- Use the original random algorithm and character/vehicle eligibility rules for CPU rosters.
- Avoid duplicate CPU characters and respect weight-class and vehicle restrictions.
- Keep the generated roster across restarts and subsequent races in a series.
- Integrate race configuration, team scoring, race records, Grand Prix telemetry, rank calculation and cup-result data.
- Persist earned unlock flags at the race-save boundary without adding notification pages.

**Save data**
- Add the RKSD0006/RKPD save backend with four license slots.
- Validate checksums and support backup recovery and temporary-file publication.
- Preserve unknown save fields, other license slots and existing ghost data.
- Import legacy best-time data.
- Skip unchanged writes, use 128 KiB I/O chunks and share the initial core save read across startup consumers.
- Preserve an imported Wii Mii identity when no native Mii sidecar is available.
- Keep save settings independent of menu presentation types.

**Audio and resource management**
- Integrate race, object, item, environment and character-voice corrections.
- Load and release audio wave resources as needed and correct short-loop playback handling.
- Carry results music through blocking Next and Next Race loads.
- End carried results music when the existing menu music starts.
- Integrate resource-load cleanup, retry and scene-release safety fixes.

**Rendering performance**
- Use fixed lighting for opponents while retaining their material shading.
- Reuse skinning results and draw data where applicable.
- Improve static-model culling, material submission and buffer reuse.
- Cache course-screen capture and visibility work.

epic
# 0.5.2: Windows quick-update fix

- Windows builds made with 0.5.0 or 0.5.1 are no longer refused by the quick update ("game files are from a different builder").
- Everything from 0.5.1.

# 0.5.1: crash fix and the first quick update

- Fixed the crash every time the game is closed.
- Fixed the race-start sound on OK, and no hop or drift sounds after finishing (DarthMDev).
- After an update, the game shows what's new once, on the first launch.
- Quick updates are a normal CIA update installed over the game: saves and SD files stay.

# 0.5.0: one last rebuild

Needs a new build.

- New graphics by Epic0522: richer lighting, kart shadows, water, effects and menu highlights.
- 50cc (karts only) and 100cc (bikes only) Grand Prix, with the original game's speeds.
- Grand Prix: races 2 to 4 no longer run short of memory (freezes, missing Lakitu).
- Lakitu: one screen wipe and one rescue after a fall, no second grab.
- Old 3DS: smoother drawing (DarthMDev).
- SD card: about 4,800 files instead of 24,900, much faster to copy, and no more "Error 0x80070052" when copying.
- The first launch shows what's new on the lower screen (once per version).
- Builder: works on Linux (#18); a clear message for modified or Wiimmfi discs (#16); less memory used on PCs with many cores.

# 0.4.1: builder fixes

- Windows: no more `FileNotFoundError ... build\host-tools\sprite-scales.json` at the menu archive step.
- macOS with Python from python.org: no more `CERTIFICATE_VERIFY_FAILED` when downloading the packaging tools; it falls back to macOS's own `curl` (downloads are still checksum-checked).

# 0.4.0: quick updates

- Convert the disc once: after that, updates are a small update CIA (about 2 MB, no Nintendo files) installed from the 3DS with FBI's QR code, Universal-Updater or the release page.
- The builder makes an SD card folder (`build/release/sd-card/3ds`) with the game files, which updates reuse.
- If an update needs newer game files, the game says so at start-up.
- The update CIA has its own simple icon.

# 0.3.5: builder reliability

- Windows no longer needs `clang++`: the menu step's helper ships with the builder.
- Updating in the same folder works: each step remembers which version of the code made it, so steps that changed are redone (an update could skip them before, such as the 12-vehicle conversion).
- Readable Windows logs: `build-cia-log.txt` is normal UTF-8 text, and progress shows as it happens.
- Building on any drive: packaging copies files on drives without hard links (exFAT and FAT32 USB drives).
- A clear message when the disc path doesn't exist.
- Time Trials: best times save even when the `3ds/mkw-3ds` folder doesn't exist on the SD card.

# 0.3.4: Windows build fix

- Windows: the build no longer stops at packaging (`pack_race_assets.py` ... `ValueError: Invalid menu movie path`); the packaging steps handle Windows file paths throughout.

# 0.3.3: Windows build fix

- Windows: the build no longer stops at the menu step (`cook_menu_ui.py` ... `KeyError: 'assets/menu-ui/MenuSingle_U/message/Menu.bmg'`); file paths are recorded the same way on every system.
- The builder says when it's unpacking the disc (a few silent minutes) and numbers each conversion step.

# 0.3.2: Windows build fixes

- The build no longer stops at `node tools/bundle_cooker.mjs` (Windows file paths broke the model-exporter bundling).
- Text files are read and written as UTF-8 on Windows too.
- Linking no longer risks Windows' command-line length limit.

# 0.3.1: builder fixes

- The Windows builder works, with clean, readable output.
- A clear message for unsupported discs, such as Mario Kart Wii Europe (RMCP01): only the USA version (RMCE01) works.
- Trying again with the right disc works: the next run replaces the old disc's extraction.
- NKit images are detected, with instructions to convert them to a normal ISO in Dolphin.

# 0.3.0: first release of this continuation

**New since dudewhat's original port**
- Grand Prix (150cc): the cup's four courses in order, with points and standings.
- Time Trials: solo, a Triple Mushroom, best time per course saved to the SD card.
- All 12 vehicles for every driver, including the unlockables.
- Speedometer on the race HUD (SELECT toggles it).
- Tricks on R off ramps (Mario Kart 7 style); X and Y also trick and wheelie.
- Smoke and dust: start-boost smoke, burnout, drift smoke, off-road dust, landing puffs.
- Model and HUD fixes, HOME Menu name and icon, the standard Nintendo 3DS start-up logo.
- Windows build support.
