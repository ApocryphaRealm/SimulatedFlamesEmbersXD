Simulated Flames for Embers XD {VERSION}
=========================================

New flame shapes and a new flame colour for Embers XD's "Embers HD" flames. The shapes come from a fluid
simulation of a real campfire layout (round logs in a stone ring), rendered from the side and stacked into the strip
the flame cards scroll through. The colour is our own palette: yellow cores with orange edges.

Requirements
- Embers XD (Nexus 37085), installed with the "Embers HD Flames" flame style.

Install
- Install with your mod manager and let it overwrite Embers XD (place it after Embers XD).

What it replaces
- textures\EmbersHD\mx_fireatlas06.dds - the flame shapes.
- textures\EmbersHD\gradients\mx_gradflame01.dds - the flame colour palette.
No meshes and no plugin. Uninstalling it restores Embers XD's own look.

Compatibility
- Any mod that edits Embers XD's meshes keeps working (they still read these two textures).
- A mod that replaces the fire meshes with ones using other textures shows its own flames for those fires.

How it is made (tools\)
- vdb_project.py (run inside Blender for its OpenVDB module) reads the simulation's per-frame volumes and integrates
  the flame and hot-gas channels along four horizontal directions.
- build_textures.py picks 15 frames and views, crops each flame, tones it, stacks them into a vertically tiling
  512x4096 strip and writes our palette, then encodes both with texconv (BC7 / BC3 with mipmaps).

Credit
- Embers XD by mindfIux, whose flame meshes these textures are drawn on.
