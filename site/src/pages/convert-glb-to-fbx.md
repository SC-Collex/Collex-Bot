---
slug: convert-glb-to-fbx
title: Convert GLB to FBX (and Back) on Discord | Collex
h1: How do I convert GLB to FBX?
description: Convert GLB to FBX in Discord with the Collex bot. Upload the GLB, reply with !glb2fbx and get the FBX back. Also converts FBX to GLB, OBJ, STL, DAE and BLEND.
kicker: 3D model conversion
---
**To convert GLB to FBX, upload the `.glb` file to a Discord channel with the Collex bot, reply to it with `!glb2fbx`, and the bot sends back the FBX.** To go the other way, reply to an `.fbx` with `!fbx2glb`.

## Steps

1. [Add Collex](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) to your server if it is not there yet.
2. Upload your `.glb` file to a channel where Collex can read and send messages.
3. Use Discord's reply on that message and send:

```text
!glb2fbx
```

You can also attach the file in the same message as the command.

## Other conversions

Every pair works in both directions:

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

For a pair that has no direct command, convert in two steps through GLB. For example, OBJ to FBX can be `!obj2glb` followed by `!glb2fbx`.

## If the result looks wrong

- **Flat or broken model:** run `!fixglb` on the GLB first.
- **Textures mapped wrongly:** run `!uv`.
- **Faceted shading:** run `!smoothshade`.
- **Missing materials or rigs:** conversions do not always preserve everything. Open the output in your 3D software and test it.

## FAQ

**Is there a file size limit?** Results over 20 MB are zipped and sent as a temporary download link that works for 1 hour.

**Do I need Blender?** No. Collex does the conversion and returns the file.

**Is it free?** Yes.

See the [3D models guide](/guides/convert-and-fix-3d-models/), the [command reference](/commands/#3d-model-conversions) and the [FAQ](/faq/).
