# SimulatedFlamesEmbersXD - changelog

Written as changes happen, not reconstructed afterwards (rule 61). Each version carries its
**version-ledger status**, so this file cannot quietly claim more than the ledger does:

* **working** - observed running in game
* **untested** - built and packaged, not yet confirmed
* **failed** - built but crashed or malfunctioned; the number was reclaimed
* **scratch** - a hypothesis-test build that never held a real number

## 1.0.0 - 2026-12-01 - untested

### Added
- Our own flame colour palette (textures\EmbersHD\gradients\mx_gradflame01.dds): yellow cores with orange edges, dimmer toward the cards' edges.
- Flame shapes for Embers XD's Embers HD flames (textures\EmbersHD\mx_fireatlas06.dds), rendered from our own simulated campfire: side views of its flame and hot-gas channels, stacked into the 512x4096 strip the flame cards scroll through.

### Known
- Textures only: fires whose meshes come from another mod and do not use the Embers HD atlas (for example a particle patch that restores the vanilla fire textures) keep their old look.