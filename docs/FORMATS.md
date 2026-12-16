# Collex supported formats

This reference lists file formats that appear in Collex's registered public commands and describes the operations exposed by those commands. It does not imply that every feature of a format is supported or preserved during conversion.

## 3D model and scene formats

| Format | Extension | Collex operations |
|---|---|---|
| GLB | `.glb` | Fixing, UV fixing, flattening/GLB-to-SC workflow, smooth shading, animation combination, conversion to FBX/OBJ/STL/DAE/BLEND |
| FBX | `.fbx` | Conversion to GLB/DAE/BLEND; smooth-shading workflow |
| OBJ | `.obj` | Conversion to GLB/BLEND |
| STL | `.stl` | Conversion to GLB/BLEND |
| DAE | `.dae` | Conversion to GLB/FBX/BLEND/SCW |
| BLEND | `.blend` | Conversion to GLB/FBX/OBJ/STL/DAE |
| SCW | `.scw` | Conversion to DAE and SCW animation workflow |
| SC | `.sc` | Inspection, SC-to-PNG, downgrade, comparison, frame export, first-frame export, and scene GIF export |

## Texture and image formats

| Format | Extension | Collex operations |
|---|---|---|
| SCTX | `.sctx` | Conversion to PNG, decoding, conversion from PNG |
| KTX | `.ktx` | Conversion to PNG, conversion from PNG |
| PVR | `.pvr` | Conversion to PNG, conversion from PNG |
| PNG | `.png` | Output for texture/scene operations; input for KTX, PVR, and SCTX conversion |

## Data formats

| Format | Extension | Collex operations |
|---|---|---|
| CSV | `.csv` | Compression and decompression |
| JSON | `.json` | JSON-to-Discord-embed utility input |

## Format conversion map

```text
GLB  <-> FBX
GLB  <-> OBJ
GLB  <-> STL
GLB  <-> DAE
GLB  <-> BLEND
FBX  <-> BLEND
OBJ  <-> BLEND
STL  <-> BLEND
DAE  <-> BLEND
DAE  <-> FBX
SCW  <-> DAE

SCTX <-> PNG
KTX  <-> PNG
PVR  <-> PNG
```

The conversion map above lists the directions that have registered commands. Some directions use different internal conversion implementations. Results may vary depending on the source asset and the capabilities of the source/destination formats.

## Related commands

- See [COMMANDS.md](COMMANDS.md) for command syntax and aliases.
- Use `!help` or `!commands` in Discord for the bot's current command interface.
- See [GLOSSARY.md](GLOSSARY.md) for definitions of modding terms used here.
- See [FAQ.md](FAQ.md) for common questions.
