# Convert and fix 3D models

Convert models between formats, fix flat GLBs and combine a model with an animation.

**You need:** a model file. You can get one with `!find` and `!send`.
**Commands used:** `!glb2fbx` and the other conversion commands, `!fixglb`, `!uv`, `!smoothshade`, `!glbanim`

[Back to guides](README.md)

---

## 1. Convert a model

Reply to the model (or attach it) and run the matching command.

```text
!glb2fbx
```

Every direct conversion has a command named `<from>2<to>`:

| Formats | Commands |
|---|---|
| GLB and FBX | `!glb2fbx`, `!fbx2glb` |
| GLB and OBJ | `!glb2obj`, `!obj2glb` |
| GLB and STL | `!glb2stl`, `!stl2glb` |
| GLB and DAE | `!glb2dae`, `!dae2glb` |
| GLB and BLEND | `!glb2blend`, `!blend2glb` |
| FBX and BLEND | `!fbx2blend`, `!blend2fbx` |
| OBJ and BLEND | `!obj2blend`, `!blend2obj` |
| STL and BLEND | `!stl2blend`, `!blend2stl` |
| DAE and BLEND | `!dae2blend`, `!blend2dae` |
| FBX and DAE | `!fbx2dae`, `!dae2fbx` |
| SCW and DAE | `!scw2dae`, `!dae2scw` |

For a pair that has no direct command, convert in two steps through GLB.

## 2. Fix a flat or broken GLB

```text
!fixglb
```

Reply to the `.glb`. Collex converts it into a proper 3D structure. To go back to the flattened layout, use `!glb2sc`.

## 3. Fix texture mapping

If textures are mapped wrongly, run the UV fix on the GLB:

```text
!uv
```

## 4. Smooth the shading

```text
!smoothshade
```

Reply to a `.glb` or `.fbx`.

## 5. Add an animation

`!glbanim` combines a geometry GLB with an animation GLB. The geometry file is identified by `_geo` in its name, and the other file is used as the animation. Attach both files in one message and run:

```text
!glbanim
```

You can also let Collex fetch them by name or by search result number:

```text
!glbanim v67 colette_geo colette_win
!glbanim 1 2
```

You do not need to run `!fixglb` first.

## 6. Check the result

Conversions may not keep every material, rig or animation feature. Open the output in your 3D application and test it.

## Troubleshooting

| Problem | Fix |
|---|---|
| Model is flat | Run `!fixglb` |
| Textures look wrong | Run `!uv`, and apply a texture from `!tex` |
| Shading looks faceted | Run `!smoothshade` |
| `!glbanim` fails | Make sure the geometry file name contains `_geo` and that you attached both files |

## Related

- [Supported formats](../FORMATS.md)
- [Commands](../COMMANDS.md#3d-model-processing)
- [FAQ](../FAQ.md#4-3d-models)
