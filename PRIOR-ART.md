# Prior art - searched 2026-12-01

What this mod does: replaces the flame shapes (textures\EmbersHD\mx_fireatlas06.dds) and the flame colour palette
(textures\EmbersHD\gradients\mx_gradflame01.dds) that Embers XD's "Embers HD" flame cards use, with shapes rendered from
our own simulated campfire (EmberGen fluid sim export) and our own yellow-core / orange-edge palette. Meshes untouched.
The larger project (a Community Shaders feature that ray-marches 3D fire volumes) is planned separately.

## Nexus (Skyrim Special Edition), searched through the Nexus API
- "volumetric fire": 0 results.
- "flame flipbook": 0 results.
- "embergen": 0 results.
- "fire textures": Conflagration - Remastered Fire Effect Textures (138994, Iconic) - HD remaster of the VANILLA
  fire effect textures (textures\effects\...); does not cover Embers XD's own EmbersHD atlas/palette and is not
  simulation-based. Others in the list are armour/weapon retextures.
- "flames" (Visuals and Graphics): Eternal Flames (67477) and its Lux patch, Light Placer - Wall of Flames: lighting /
  placement mods, not flame visuals.
- Embers XD itself (37085, mindfIux) ships flame style options (Embers XD, CS, Burnt Orange, Golden Yellow, Embers HD,
  Inferno, Vanilla) - all photographic/painted strips; none is built from a fluid simulation.

## GitHub
- Repository searches "skyrim volumetric fire", "skyrim fire raymarch", "community shaders fire", "skyrim volumetric
  flames", "skyrim embergen", "skyrim vdb fire", "BSEffectShader fire volume", "skyrim SKSE volumetric",
  "skyrim fire shader": 0 results.
- Code search "volumetric fire skyrim", "CommonLibSSE raymarch fire": 0 results.
- Forks of community-shaders/skyrim-community-shaders with fire / flame / volum in name or description: none.

## Verdict
Nothing already does this. Closest is Conflagration (vanilla fire textures, not Embers XD's HD atlas) - compatible in
principle, as it replaces different files.
