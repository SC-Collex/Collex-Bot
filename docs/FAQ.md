# Collex FAQ

Answers to the most common questions about Collex, the Discord bot for Supercell game modding.

[README](../README.md) | [Commands](COMMANDS.md) | [Formats](FORMATS.md) | [Support](SUPPORT.md) | [Privacy](PRIVACY.md) | [Guides](GUIDES/README.md) | [Add Collex](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) | [Support server](https://discord.gg/RFNVxd6TzD)

## Contents

1. [General](#1-general)
2. [Getting started](#2-getting-started)
3. [Searching and downloading assets](#3-searching-and-downloading-assets)
4. [3D models](#4-3d-models)
5. [Textures](#5-textures)
6. [SC files and scenes](#6-sc-files-and-scenes)
7. [Faces and faceraws](#7-faces-and-faceraws)
8. [Version comparison](#8-version-comparison)
9. [Other tools](#9-other-tools)
10. [Errors and troubleshooting](#10-errors-and-troubleshooting)
11. [Permissions, privacy and safety](#11-permissions-privacy-and-safety)
12. [Quick answers](#12-quick-answers)

---

## 1. General

### What is Collex?

Collex is a multifunctional Discord bot for Supercell game modding. It provides asset search and download, 3D model conversion and repair, texture conversion, SC scene tools, character face extraction, version comparison and other modding utilities, all through Discord commands.

### Which games does Collex support?

Collex is built for Supercell game modding workflows, mainly Brawl Stars and Clash Royale. Which asset collections, game versions and operations are available depends on the specific command and the data configured for the bot.

### Is Collex an official Supercell tool?

No. Collex is an independent community project. It is not affiliated with, endorsed by or sponsored by Supercell. Supercell, Brawl Stars, Clash Royale and related names and assets belong to their respective owners.

### Is Collex free?

Yes. Invite the bot and use its commands in any server where it has permission.

### Is Collex open source?

No. The bot's code is private. Every command, alias and workflow is documented publicly in this repository.

### Do I need to install anything?

No. Collex is a hosted Discord bot. You only need a Discord account and a server (or channel) where the bot is present.

### Can I use Collex in direct messages?

No. Direct messages to the bot are restricted. Use it in a server channel where it has permission to read and reply.

### How do I add Collex to my server?

Use the [invite link](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288). You need the Manage Server permission in the server you are adding it to. You can also run `!invite` for the bot and support server links.

### Who made Collex and the tools it uses?

Run `!credits` to see contributors and credits.

### Where do I get help?

Join the [support server](https://discord.gg/RFNVxd6TzD). See also [SUPPORT.md](SUPPORT.md).

---

## 2. Getting started

### What is the command prefix?

The main prefix is `!`. The prefixes `?` and `.` also work, so `!find`, `?find` and `.find` do the same thing. Commands are not case sensitive.

### How do I see all commands?

```text
!help
!commands
```

Slash commands are also available: `/help`, `/commands`, `/aliases`, `/ping`, `/credits` and `/invite`.

### How do I see all command aliases?

Use `/aliases`, or see the alias index at the end of [COMMANDS.md](COMMANDS.md).

### How do I give a file to a command?

There are two ways:

1. **Reply:** upload the file, then reply to that message with the command.
2. **Attach:** upload the file in the same message as the command.

```text
!glb2fbx
```

Unless a command says otherwise, replying to the message that contains the file is the most reliable method.

### What does "reply to the file" mean?

In Discord, use the reply option on the message that contains your file, then type the command as your reply. The bot reads the attachment from the message you replied to.

### Can I process more than one file at once?

It depends on the command. `!send` accepts several result numbers, and `!glbanim` takes a geometry file and an animation file together. Most conversion commands process one file at a time.

### Is there a file size limit?

Results larger than 20 MB are compressed and uploaded to a temporary download link (valid for 1 hour) instead of failing. Input files are still subject to Discord's own upload limits for your server.

### How do I check that the bot is working?

```text
!ping
```

If it replies, the bot is online and can see your channel.

### What do the `<` `>` and `[` `]` mean in usage lines?

`<value>` is required and `[value]` is optional. Do not type the brackets.

---

## 3. Searching and downloading assets

### How do I search for game assets?

Use `!find` followed by keywords. Order does not matter, and filenames are matched fuzzily.

```text
!find shelly geo
!find colette glb
```

### How do I search a specific game version or region?

Add a game or version prefix.

| Prefix | Collection |
|---|---|
| `v` or `vNN` (also just `NN`) | Global Brawl Stars, for example `v70` |
| `cn` or `cnNN` | Chinese Brawl Stars, for example `cn68` |
| `cr` or `crNN` | Clash Royale |

```text
!find v43 shelly
!find cn68 colette
!find cr glb
!find cn virgo colette glb
```

### How do I see which files are new in a version?

Give two version prefixes, newer first, and optionally a filename filter. Collex can then show files that exist in the newer version but not in the older one.

```text
!find v70 v69
!find v70 v69 highres.sctx
!find cn68 cn67
```

### What can I put in a search?

Character or file keywords, a version or region prefix, and a file type such as `glb`, `sc` or `sctx`. Use several words to narrow the results.

### How do I download a search result?

Run `!find`, then use `!send` with the result number.

```text
!find shelly geo
!send 1
```

### Can I download a file by name?

Yes. You can also name a version first.

```text
!send shelly_geo.glb
!send v70 shelly_geo.glb
```

### Can I download several results at once?

Yes. List the numbers.

```text
!send 1 2 3
!send 1 4 5
```

### What are the aliases for find and send?

`!find` also answers to `!f` and `!search`. `!send` also answers to `!s`, `!d` and `!download`.

### How do I retrieve a texture?

```text
!tex colette
!tex cn colette_virgo_black
!tex v29 colette
```

### Can I apply a texture to a face?

Yes. Reply to a face image with `!tex <name>` and the texture is applied to that image instead of being returned on its own.

```text
!tex shelly_redux
```

### Why didn't `!find` return my file?

The file may not exist in the selected version or region, the version prefix may be wrong, or your words may not match the stored path. Try fewer words, remove the version prefix, or check the spelling. Searching with just the character name is a good starting point.

### Why did `!send 1` return the wrong file?

`!send` uses the numbers from your most recent search. If you ran another search in between, the numbers changed. Run `!find` again, then `!send`.

### What if a file is too big for Discord?

Large results are zipped and uploaded to a temporary link that is valid for 1 hour. Download it before it expires.

---

## 4. 3D models

### Which 3D formats are supported?

GLB, FBX, OBJ, STL, DAE, BLEND and SCW. See [FORMATS.md](FORMATS.md) for what each format is used for, and the [conversion table in COMMANDS.md](COMMANDS.md#3d-model-conversions) for every pair.

### How do I convert a model?

Reply to the model (or attach it) and run the matching command.

```text
!glb2fbx
!fbx2glb
!glb2obj
!glb2blend
!scw2dae
```

### Which conversion commands exist?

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

### Can I convert directly between any two formats?

Only the pairs listed above are direct. For others, convert in two steps. For example, OBJ to FBX can go through GLB: `!obj2glb`, then `!glb2fbx`.

### My GLB model is flat or looks broken. How do I fix it?

```text
!fixglb
```

Reply to the `.glb`. It converts a flat or broken GLB into a proper 3D structure. Aliases: `!f2g`, `!glb2glb`, `!glbfix`, `!girlfriend`, `!gf`.

### How do I turn a fixed model back into the original flat layout?

```text
!glb2sc
```

This is the reverse of `!fixglb`. Despite the command name, it returns a flattened GLB file. Despite the command name, it returns a flattened GLB file. Aliases: `!glb2flat`, `!g2sc`.

### The textures on my model are mapped wrong. What can I do?

Try the UV fix on the `.glb`. It accepts one or more GLB attachments, or a reply to a message containing one:

```text
!uv
```

Aliases: `!uvf`, `!uvfix`, `!fixuv`.

### How do I smooth the shading on a model?

```text
!smoothshade
```

Reply to a `.glb` or `.fbx`. Aliases: `!ss`, `!smooth`, `!shadesmooth`.

### How do I combine a model with an animation?

Use `!glbanim` with a geometry GLB and an animation GLB. The geometry file is identified by `_geo` in its name. It can also resolve missing inputs from version and query arguments or from result numbers of a recent search.

```text
!glbanim
!glbanim v67 colette_geo colette_win
!glbanim 1 2
```

Aliases: `!ga`, `!gay`, `!glbanime`.

### Do I need to run `!fixglb` before `!glbanim`?

No. `!glbanim` accepts geometry and animation GLBs that have not been processed with `!fixglb`.

### How do I animate an SCW model?

```text
!scwanim
```

Provide the SCW geometry and, when available, the animation file. Aliases: `!scwa`, `!sa`.

### Do conversions keep all materials, rigs and animations?

Do not assume so. What is preserved depends on the source format, the destination format and the workflow. Always test the output in the application where you plan to use it.

### Why does my converted model open without textures?

Many formats store textures separately from geometry, and conversions do not always embed them. Retrieve the texture with `!tex` and apply it in your 3D software.

### Which Blender version does Collex use?

Collex runs Blender in the background for most model conversions. The exact version is managed by the bot and may change over time.

---

## 5. Textures

### Which texture formats are supported?

SCTX, KTX, PVR and PNG.

### How do I convert textures?

| Task | Command |
|---|---|
| SCTX to PNG | `!sctx2png` (alias `!sctx2`) |
| PNG to SCTX | `!png2sctx` |
| KTX to PNG | `!ktx2png` (alias `!ktx2`) |
| PNG to KTX | `!png2ktx` |
| PVR to PNG | `!pvr2png` (alias `!pvr2`) |
| PNG to PVR | `!png2pvr` |

Reply to the file with the command.

### What does `!sctxdecode` do?

It decodes SCTX data. It is documented as a beta decoder, so results may vary. Alias: `!decode`.

### Which should I use, `!sctx2png` or `!sctxdecode`?

Use `!sctx2png` for ordinary SCTX to PNG conversion. Use `!sctxdecode` if the normal conversion does not work for your file and you want to try the beta decoder.

### Why is my converted texture the wrong size or color?

Texture formats can use different compression and channel layouts. Check that you used the command that matches the file's real format, and test the output in your own tool.

---

## 6. SC files and scenes

### What are SC files?

SC files are Supercell scene and asset resource files. They hold sprites, animations and related data. Some scenes also need a matching texture file (often named with `_tex.sc`).

### How do I inspect an SC file?

```text
!scinfo
```

Reply to the `.sc` file. It shows metadata and structure, including export names. Alias: `!sci`.

### What is an export name?

An export name is the internal name of an item inside an SC file, for example `shelly_run` or `colette_virgo_001_win_K2`. Many scene commands need one. Find them with `!scinfo`.

### How do I convert an SC file to a PNG?

```text
!sc2png
```

Reply to the `.sc` file. Alias: `!sc2`.

### How do I export an SC animation as a GIF?

```text
!sc2gif
```

Reply to the `.sc` file.

### How do I export every frame of an animation?

```text
!sc2frames shelly_run
```

This needs the scene and texture `.sc` files, or a combined `characters.sc`. Alias: `!sc2f`.

### How do I get only the first frame?

```text
!firstframe colette_win
```

Reply to the `.sc` file and give the export name. Alias: `!ff`.

### What is the difference between `!firstframe` and `!sc2frames`?

`!firstframe` extracts one frame as a face image. `!sc2frames` exports every frame as a separate PNG.

### What does `!exportname` do?

It exports a scene resource by name. The exact inputs depend on the export workflow. Alias: `!export`.

### Why does an SC command say it needs a texture file?

Many SC files are split into a scene file and a matching `_tex.sc` file. Provide both, or use a combined `characters.sc`.

### How do I downgrade an SC file?

```text
!scdowngrade
```

Reply to the `.sc` file. It downgrades the file to version 1. Alias: `!scd`.

### How do I compare two SC files?

Attach two `.sc` files in old-then-new order, or give versions and a file name:

```text
!scdiff v69 v70 characters.sc
!scdiff cn67 cn68 ui.sc
```

Alias: `!scdi`.

---

## 7. Faces and faceraws

### What is a faceraw?

A faceraw is a character face image as a transparent PNG cutout, usable for profile images, thumbnails and edits.

### How do I get a faceraw?

```text
!faceraw colette
!faceraw colette 4
!faceraw shade_def_win
```

Give a name and, optionally, an index to choose between exports when several are available. Use `!faceraws <query>` to see what exists.

### How do I search the available faceraws?

Give a character or export name. The search lists matching entries and their available export names.

```text
!faceraws colette
```

### How do I put a custom texture on a faceraw?

Reply to an image with `!faceraw` and the face is composited with that image, or reply to a faceraw image with `!tex <name>` to apply a game texture to it.

```text
!faceraw colette 4
!tex shelly_redux
```

### How do I get an eye texture?

Run `!faceraw` with the name, as in `!faceraw colette` or `!faceraw shelly_redux`.

### What does `!face` do?

It retrieves a face using the face utility. Alias: `!fc`.

### Are there CN faceraws?

Yes, but getting them takes several steps:

1. Find the file that contains the face.
2. Send it through the bot.
3. Run `!scinfo` on it and note the export name.
4. Run `!firstframe` with that export name.

```text
!f cn colette virgo k2 sc
.s faces_anim_colette_virgo_black_k2.sc
.sci (reply to the .sc file)
.firstframe colette_virgo_001_win_K2 (reply to the .sc file)
```

### Why is my faceraw blank?

A faceraw without a texture shows as a blank cutout. Reply with a texture, or apply one using `!tex`.

---

## 8. Version comparison

### How do I compare two game versions?

```text
!compare v67 v68
!compare v67 cn67
```

Give the older version first, then the newer one. Aliases: `!diff`, `!comp`.

### Can I filter a comparison by file type?

Yes.

```text
!compare v67 v68 sctx
!compare v66 v67 glb
```

### What do version names look like?

Use `vNN` (or just `NN`) for Global Brawl Stars and `cnNN` for Chinese Brawl Stars, for example `v67` or `cn67`.

### What is the difference between `!compare` and `!scdiff`?

`!compare` compares two fingerprint versions and lists the differences between them. `!scdiff` compares the exports inside two specific `.sc` files.

---

## 9. Other tools

### How do I compress or decompress CSV files?

```text
!csvc
!csvd
```

Reply to the CSV file. Aliases: `!csvcompress` and `!csvdecompress`.

### What does `!embed` do?

It converts JSON into a Discord embed. Aliases: `!json2embed`, `!j2e`.

### What does `!load` show?

Current host CPU and RAM usage. Aliases: `!cpu`, `!server`.

### How do I check bot latency?

```text
!ping
```

Alias: `!latency`.

### What is `/echo`?

An administrator-only slash command that sends a plain message or an embed to a chosen channel.

---

## 10. Errors and troubleshooting

### The bot does not respond to any command.

- Confirm Collex is in your server and online.
- Check it has View Channel and Send Messages in that channel.
- Try `!ping`.
- Check the prefix. Try `!`, `?` or `.`.

### The bot responds but says it cannot find a file.

Reply directly to the message that contains the file, or attach the file to the command message. Replying to a message that only links to a file will not work.

### The bot rejected my attachment.

Check the file extension. For example `!glb2fbx` needs `.glb`, `!sc2png` needs `.sc` and `!ktx2png` needs `.ktx`. Some scene commands also need a matching `_tex.sc`.

### The bot said the command failed.

Retry once. If it fails again, the file may be corrupted or unsupported by that workflow. Post the command, the file type and the error message in the [support server](https://discord.gg/RFNVxd6TzD).

### The result never uploaded.

The bot needs Attach Files and Embed Links. Large results arrive as a temporary download link instead of a file.

### Reply-based commands fail but attached ones work.

The bot may lack permission to read the message you replied to. Make sure it can read message history in that channel.

### My download link stopped working.

Large-result links expire after 1 hour. Run the command again to get a new one.

### The output looks wrong in my 3D software.

Try `!fixglb` for flat models, `!uv` for texture mapping and `!smoothshade` for shading. If it still looks wrong, test another export format, since each format treats materials and rigs differently.

### How do I report a bug?

Post in the [support server](https://discord.gg/RFNVxd6TzD) with the exact command, the file name and type, what you expected, what happened, and a screenshot of the reply.

### Can you add a new command or feature?

Feature requests are welcome in the support server. Describe the task you are trying to do and, if possible, share an example file or format.

---

## 11. Permissions, privacy and safety

### What permissions does Collex need?

| Permission | Why |
|---|---|
| View Channels | See the channels it is allowed in |
| Send Messages | Reply to commands |
| Embed Links | Show help, search results and embeds |
| Attach Files | Deliver converted models, textures and images |
| Add Reactions | Status and interaction feedback |

It also needs to be able to read the message you reply to, so that reply-based commands work.

### Does Collex store my files?

No. Files are processed in a temporary folder and removed when the command finishes. Large results are held on a temporary link that expires after 1 hour.

### Does Collex track users or servers?

No. See the [privacy policy](PRIVACY.md) for details.

### Is it safe to use?

Collex follows Discord's privacy and safety rules. Do not use it to harass others or break the rules of Discord or any game publisher.

### Can I use Collex to take things from the game that I should not?

Collex is a modding and asset exploration tool. All game assets remain the property of their rights holders. You are responsible for how you use files, and for following the terms of the games and platforms involved.

---

## 12. Quick answers

| I want to... | Use |
|---|---|
| See all commands | `!help`, `!commands` |
| Find a file | `!find <words>` |
| Download search results | `!send 1 2 3` |
| Get a texture | `!tex <name>` |
| Convert GLB to FBX | `!glb2fbx` |
| Fix a flat GLB | `!fixglb` |
| Fix model UVs | `!uv` |
| Smooth model shading | `!smoothshade` |
| Combine model and animation | `!glbanim` |
| Convert SCTX to PNG | `!sctx2png` |
| Convert KTX to PNG | `!ktx2png` |
| Convert PVR to PNG | `!pvr2png` |
| Inspect an SC file | `!scinfo` |
| SC file to PNG | `!sc2png` |
| SC scene to GIF | `!sc2gif` |
| Export all frames | `!sc2frames <exportname>` |
| Get the first frame | `!firstframe <exportname>` |
| Transparent face | `!faceraw <name>` |
| Compare game versions | `!compare v67 v68` |
| Compare two SC files | `!scdiff v69 v70 characters.sc` |
| Compress a CSV | `!csvc` |
| Get help | [Support server](https://discord.gg/RFNVxd6TzD) |
