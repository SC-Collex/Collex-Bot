---
slug: convert-sc-to-png
title: Convert SC Files to PNG, GIF or Frames | Collex
h1: How do I convert an SC file to PNG?
description: Convert Supercell SC files to PNG, GIF or individual frames with the Collex Discord bot. Use !sc2png, !sc2gif and !sc2frames, and inspect files with !scinfo.
kicker: Supercell SC files
---
**To convert an SC file to PNG, reply to the `.sc` file with `!sc2png` in a Discord channel where the Collex bot is present.** For an animated GIF use `!sc2gif`, and to export every frame as a separate PNG use `!sc2frames` with an export name.

## What is an SC file?

SC files are Supercell scene and asset resource files. They hold sprites, animations and related data. Many scenes are split into a scene file and a matching texture file, often named with `_tex.sc`. See the [glossary](/glossary/) for more terms.

## Commands

| Goal | Command |
|---|---|
| Render an SC file to PNG | `!sc2png` |
| Export a scene as an animated GIF | `!sc2gif` |
| Export every frame as PNG files | `!sc2frames <exportname>` |
| Extract the first frame as a face image | `!firstframe <exportname>` |
| Inspect metadata and export names | `!scinfo` |
| Downgrade an SC file to version 1 | `!scdowngrade` |
| Compare two SC files | `!scdiff` |

## Steps

1. [Add Collex](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) to your server.
2. Upload the `.sc` file, and its `_tex.sc` file if it has one.
3. Reply to the file with:

```text
!sc2png
```

## Export every frame

Find the export name with `!scinfo`, then run:

```text
!sc2frames shelly_run
```

This needs the scene and texture `.sc` files, or a combined `characters.sc`.

## Get a face from a scene

`!firstframe` extracts the first frame of a named animation as a face image:

```text
!firstframe colette_def_win
```

For the full workflow with Chinese Brawl Stars files, see the [CN faceraw guide](/guides/cn-faceraw/).

## If it fails

- Check that you replied to the message that contains the `.sc` file.
- Provide the matching `_tex.sc` file, or a combined `characters.sc`.
- Copy the export name exactly as `!scinfo` shows it.

More help: [FAQ](/faq/#6-sc-files-and-scenes), [command reference](/commands/#sc-and-scw-tools) and the [support server](https://discord.gg/RFNVxd6TzD).
