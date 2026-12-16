---
slug: brawl-stars-3d-models
title: How to Get Brawl Stars 3D Models (GLB, FBX, OBJ) | Collex
h1: How do I get Brawl Stars 3D models?
description: Get Brawl Stars 3D models with the Collex Discord bot: search with !find, download with !send, fix flat GLBs with !fixglb and convert to FBX, OBJ or BLEND.
kicker: Brawl Stars 3D models
---
**To get Brawl Stars 3D models, use the Collex Discord bot.** Search for the model with `!find`, download it with `!send`, fix flat GLBs with `!fixglb`, and convert the result to FBX, OBJ, STL, DAE or BLEND with a conversion command.

New to Collex? [Add it to your server](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) first.

## Step 1: Find the model

Model geometry files usually have `geo` in their name. Search for the brawler and `geo`:

```text
!find shelly geo
```

Add a version prefix to search a specific game version, for example `v43` for Global Brawl Stars or `cn68` for the Chinese version:

```text
!find v43 shelly
!find cn68 colette
```

## Step 2: Download it

Each search result has a number. Download one or several:

```text
!send 1
!send 1 2 3
```

You can also send by file name, for example `!send shelly_geo.glb`.

## Step 3: Fix a flat or broken model

Some models are flat or broken. Reply to the `.glb` file with:

```text
!fixglb
```

If textures are mapped wrongly, run `!uv`. For smoother lighting, run `!smoothshade`.

## Step 4: Convert it for your software

Reply to the model with the command for your target format:

| You need | Command |
|---|---|
| FBX (game engines, many 3D tools) | `!glb2fbx` |
| OBJ | `!glb2obj` |
| STL (3D printing) | `!glb2stl` |
| DAE (Collada) | `!glb2dae` |
| BLEND (Blender project) | `!glb2blend` |

See the [full guide to converting and fixing 3D models](/guides/convert-and-fix-3d-models/).

## Step 5: Textures and animations

- Get the texture with `!tex colette`. See the [asset guide](/guides/find-and-download-assets/).
- Add an animation with `!glbanim`. It combines a geometry GLB (identified by `_geo` in its name) with an animation GLB, for example `!glbanim v67 colette_geo colette_win`.

## Things to know

- **Fidelity:** conversions may not preserve every material, rig or animation feature. Test the result in the application you plan to use.
- **Rights:** game assets belong to their respective owners. Collex is an independent tool and is not affiliated with Supercell. Check Supercell's fan content rules before sharing or publishing anything made from them.

## FAQ

**Which formats can I get?** GLB is the main format, and Collex converts to FBX, OBJ, STL, DAE and BLEND. See [supported formats](/formats/).

**Does it work for Clash Royale?** Yes, search the Clash Royale collection with the `cr` prefix, for example `!find cr glb`.

**Why is my model flat?** Run `!fixglb` on the GLB. To go back, use `!glb2sc`.

More answers are in the [FAQ](/faq/).
