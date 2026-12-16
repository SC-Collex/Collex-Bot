# Collex Glossary

Short definitions of terms used in Collex and in Supercell game modding.

[Back to README](../README.md) | [FAQ](FAQ.md) | [Formats](FORMATS.md)

---

## Terms

### Asset
Any game file: a model, texture, animation, sound, data table or scene.

### Alias
An alternative name for a command. For example, `!f` and `!search` are aliases of `!find`.

### Attachment
A file uploaded to a Discord message. Collex commands read attachments from the command message or from the message you reply to.

### BLEND
Blender's native project format (`.blend`).

### CN
The Chinese version of a game. In Collex, prefixes such as `cn68` select Chinese Brawl Stars data.

### CSV
A plain-text table format. Collex can compress and decompress CSV files with `!csvc` and `!csvd`.

### DAE
Collada, an open 3D interchange format (`.dae`).

### Export name
The internal name of an item inside an SC file, such as an animation or sprite. Many scene commands need one. `!scinfo` shows the export names in a file.

### Faceraw
A character face image as a transparent PNG cutout. See `!faceraw`.

### FBX
A common 3D model and animation format (`.fbx`).

### Fingerprint
A game's file index. It lists the files in a specific game version, and Collex uses fingerprint data for search, download and version comparison.

### Frame
One image of an animation. `!sc2frames` exports every frame, and `!firstframe` exports the first.

### Geo
Short for geometry. A `_geo` file holds a model's mesh. `!glbanim` identifies the geometry file by `_geo` in its name.

### GLB
A binary 3D model format (`.glb`), the main format Collex uses for model tools.

### KTX
A texture container format (`.ktx`).

### Mod
A fan-made modification of a game's content.

### OBJ
A simple 3D geometry format (`.obj`).

### Prefix
Two meanings. The **command prefix** is the character that starts a command (`!`). A **version prefix** selects a game and version in searches (`v70`, `cn68`, `cr`).

### PVR
A texture format used for mobile GPUs (`.pvr`).

### Reply
Using Discord's reply feature on a message that contains a file, so a command can process that file.

### SC
A Supercell scene and asset resource format (`.sc`). Often paired with a texture file named like `_tex.sc`.

### SCTX
A Supercell texture format (`.sctx`).

### SCW
A Supercell 3D model format (`.scw`).

### STL
A 3D geometry format common in 3D printing (`.stl`).

### Smooth shading
A rendering setting that blends lighting across faces so a surface looks smooth. See `!smoothshade`.

### Texture
An image applied to the surface of a 3D model or used as an asset's artwork.

### UV
The 2D coordinates that map a texture onto a 3D model. `!uv` repairs UV problems on a GLB.

### Version
A numbered release of a game, such as `v70` for Global Brawl Stars or `cn68` for the Chinese version.
