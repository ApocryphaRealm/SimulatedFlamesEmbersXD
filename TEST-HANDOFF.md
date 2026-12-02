# Simulated Flames for Embers XD 1.0.0 - in-game test (Njordlinger Test)

Build: `7. current test builds\Skyrim - Simulated Flames for Embers XD\Simulated Flames for Embers XD 1.0.0`
(already installed in `D:\modlists\Njordlinger\mods\Simulated Flames for Embers XD`, enabled just above
`Embers XD 3.3.0 FOMOD [Patch]`). Textures only: no plugin, no DLL, no INI.

Same profile change, tested together: Embers XD 3.1.0 -> 3.3.0 (`+Embers XD 3.3.0 FOMOD [Patch]`, `-Embers XD FOMOD
[Patch]`, `-Embers XD FOMOD - patches [Patch]`; plugin names unchanged; 3.3.0's Eli's Breezehome and Survival Mode
patches are inside the new folder). Backup of the profile files: `profiles\Njordlinger Test\_backup-embersxd33-*`.

## Steps (AFTER pass - mod enabled)
1. Load any save, `coc WhiterunBanneredMare`. EXPECT: no crash on load; the inn's central firepit burns.
   Screenshot the firepit from about 3 m at eye height (shot A1).
2. Stand in an open spot, face a wall about 4 m away, `player.placeatme 35F49` (Campfire01Burning, Embers XD's
   campfire mesh) then step back about 3 m and screenshot (A2). EXPECT: flames are yellow in the middle and orange at
   the edges, rising shapes, no white or untextured cards, no black squares, no hard horizontal seam scrolling up.
3. `player.placeatme 33DA9` (FXfireWithEmbersLight, Embers XD fxfirewithembers02) a few metres to the side,
   screenshot (A3). Same EXPECT as step 2.
4. Record 5 s of frames of the A2 fire if the batch can (gamelink see), to show the shapes rising and looping.
5. `tfc` off, turn the camera to see the fires from the side (90 degrees) (A4). EXPECT: still filled flames (the cards
   cross), no edge-on slivers worse than before.

## BEFORE pass (same steps, for the side-by-side)
If the batch has a second launch: untick `Simulated Flames for Embers XD` only (Embers XD 3.3.0 stays), repeat steps
1-3 at the same spots and camera (B1-B3). If not, B shots can come in the next combined run; the A shots alone settle
pass/fail.

## Pass / fail
- PASS: A2/A3 show our flames (yellow core, orange edge) on Embers XD's cards, no texture errors, no crash.
- FAIL: white/purple/black cards, a visible seam in the rising flames, or a crash on step 1-3.
- Note: the Bannered Mare firepit (A1) may keep the vanilla look - its mesh is won by `test CS Particle Patch 1.5.2`
  or PGPatcher output, which do not read the Embers HD atlas. That is a known limit, not a fail.

## Send back
A1-A4 (+ B1-B3), the frames of step 4, and any line in the Crash Logger / SKSE logs naming EmbersHD or mx_fire.
