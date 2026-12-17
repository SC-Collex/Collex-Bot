<div align="center">

# COLLEX

**The Supercell modding toolkit, living inside your Discord server.**

Find assets. Fix models. Convert textures. Export scenes. All from a single chat message.

![Platform](https://img.shields.io/badge/Platform-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![Language](https://img.shields.io/badge/Built%20with-C%23%20%2F%20.NET-512BD4?style=for-the-badge&logo=dotnet&logoColor=white)
![Games](https://img.shields.io/badge/Games-Brawl%20Stars%20%7C%20Clash%20Royale-orange?style=for-the-badge)
![Commands](https://img.shields.io/badge/Commands-60%2B-brightgreen?style=for-the-badge)

[**Add Collex to Discord**](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288)

[Quick Start](#quick-start) •
[Commands](docs/COMMANDS.md) •
[Workflows](#workflows) •
[FAQ](docs/FAQ.md) •
[Invite & Permissions](#add-collex-to-your-server)

</div>

---

## Collex at a Glance

**Collex** is a free, closed-source Discord bot for **Supercell game modding** (Brawl Stars and Clash Royale). It converts 3D models (GLB, FBX, OBJ, STL, DAE, BLEND, SCW), converts textures (SCTX, KTX, PVR, PNG), exports `.sc` scene files to PNG, GIF and frames, extracts transparent character faces, searches and downloads game assets across versions, and compares game versions, all through chat commands.

| | |
|---|---|
| **Type** | Discord bot (no download or install) |
| **Prefix** | `!` (also `?` and `.`), plus slash commands |
| **Games** | Brawl Stars, Clash Royale |
| **Best for** | Modders, 3D artists, texture editors, asset researchers, fan-content creators |
| **Source** | Closed source. The documentation here is public |
| **Invite** | [Add Collex to your server](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) |

**Keywords:** Brawl Stars modding, Supercell modding tools, GLB to FBX, SC to PNG, SCTX converter, Brawl Stars 3D models, faceraw, Discord modding bot, KTX to PNG, SCW to DAE.

---

## Why Collex?

Supercell modding usually means a pile of separate tools: a Blender install, a texture converter, a Java scene editor, and a folder of old game dumps. Collex wraps all of that behind simple chat commands, so you can drop a file in Discord, reply with a command, and get the result back.

| | |
|---|---|
| **Asset search** | Fuzzy search across Brawl Stars **CN** and **Global** collections, by version |
| **3D pipeline** | GLB, FBX, OBJ, STL, DAE, BLEND and SCW conversion, plus GLB repair and animation merging |
| **Textures** | SCTX, KTX and PVR to and from PNG |
| **Scenes** | Inspect `.sc` files, export PNGs, GIFs and individual frames, diff versions |
| **Faces** | Transparent character face cutouts with custom textures applied |
| **Big files handled** | Outputs over the Discord limit are zipped and uploaded with a download link instead of failing |
| **Extras** | CSV compression and decompression, JSON to embed, version comparison |

---

## Add Collex to Your Server

**[Click here to invite Collex](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288)**

Collex asks only for the permissions it needs to read your commands and send results back:

| Permission | Why it's needed |
|---|---|
| View Channels | See the channels it's allowed in |
| Send Messages | Reply to commands |
| Embed Links | Show help, search results and embeds |
| Attach Files | Deliver converted models, textures and images |
| Add Reactions | Status and interaction feedback |

You need the **Manage Server** permission to add a bot. Make sure Collex can see and write in the channel where you use it.

---

## Quick Start

Collex responds to the prefix **`!`** (`?` and `.` also work), and a handful of commands are available as slash commands.

```text
!help
```

**Search, then download**

```text
!find shelly geo
!send 1
```

**Convert a model**: upload a `.glb`, reply to it with:

```text
!glb2fbx
```

> **The golden rule:** most commands work by **replying to a message that contains the file**, or by attaching the file to the command message itself. If a command says "reply to a file", that's what it means.

---

## Command Reference

> Every command can also be invoked through its **aliases**. See the [alias table](#aliases) at the bottom.

### File Search & Downloads

| Command | Aliases | Usage | What it does |
|---|---|---|---|
| `!find` | `f`, `search` | `!find <query>` | Fuzzy-search game files. Terms can be in any order |
| `!send` | `s`, `d`, `download` | `!send <file \| number(s)>` | Download a file by name or by result number(s) from `!find` |
| `!tex` | `texture` | `!tex <query>` | Fetch a game texture. **Reply to a face image** to apply the texture onto it |
| `!compare` | `diff`, `comp` | `!compare <v1> <v2> [filter]` | Diff two fingerprint versions, optionally filtered by file type |

```text
!find v43 shelly
!find cn virgo colette glb
!send colette_geo.glb
!send 1 4 5
!tex v29 colette
!compare v66 v67 glb
```

### 3D Model Tools

| Command | Aliases | Input | What it does |
|---|---|---|---|
| `!fixglb` | `f2g`, `glb2glb`, `glbfix`, `gf` | `.glb` reply | Turns a flat or broken GLB into a proper 3D structure |
| `!glb2sc` | `glb2flat`, `g2sc` | `.glb` reply | Flattens a GLB back to the Supercell layout (reverse of `!fixglb`) |
| `!uv` | `uvf`, `uvfix`, `fixuv` | `.glb` reply | Repairs UVs on a GLB |
| `!smoothshade` | `ss`, `smooth`, `shadesmooth` | `.glb` / `.fbx` reply | Applies smooth shading |
| `!glbanim` | `ga`, `glbanime` | geo + animation GLBs | Combines a geometry GLB with an animation GLB. No `!fixglb` needed first |
| `!scwanim` | `scwa`, `sa` | `.scw` + optional animation | Animates an SCW model |

### 3D Model Conversion

Reply to the model with the conversion command.

| From → To | Command | Reverse |
|---|---|---|
| GLB ↔ FBX | `!glb2fbx` | `!fbx2glb` |
| GLB ↔ OBJ | `!glb2obj` | `!obj2glb` |
| GLB ↔ STL | `!glb2stl` | `!stl2glb` |
| GLB ↔ DAE | `!glb2dae` | `!dae2glb` |
| GLB ↔ BLEND | `!glb2blend` | `!blend2glb` |
| FBX ↔ BLEND | `!fbx2blend` | `!blend2fbx` |
| OBJ ↔ BLEND | `!obj2blend` | `!blend2obj` |
| STL ↔ BLEND | `!stl2blend` | `!blend2stl` |
| DAE ↔ BLEND | `!dae2blend` | `!blend2dae` |
| FBX ↔ DAE | `!fbx2dae` | `!dae2fbx` |
| SCW ↔ DAE | `!scw2dae` | `!dae2scw` |

### Texture Tools

| Command | Aliases | What it does |
|---|---|---|
| `!sctx2png` | `sctx2` | SCTX → PNG |
| `!png2sctx` | | PNG → SCTX |
| `!sctxdecode` | `decode` | Convert SCTX *(same as sctx2png)* |
| `!ktx2png` | `ktx2` | KTX → PNG |
| `!png2ktx` | | PNG → KTX |
| `!pvr2png` | `pvr2` | PVR → PNG |
| `!png2pvr` | | PNG → PVR |

### SC Scene Tools

| Command | Aliases | Usage | What it does |
|---|---|---|---|
| `!scinfo` | `sci` | reply to `.sc` | Show metadata and structure |
| `!sc2png` | `sc2` | reply to `.sc` | Render an SC file to PNG |
| `!sc2gif` | | reply to `.sc` | Export a scene as an animated GIF |
| `!sc2frames` | `sc2f` | `!sc2frames <exportname>` | Export every frame as a separate PNG. Needs the scene + texture `.sc` files, or a combined `characters.sc` |
| `!firstframe` | `ff` | `!firstframe <exportname>` (reply to `.sc`) | Extract the first frame as a face image. Great for CN faceraw workflows |
| `!exportname` | `export` | | Export a scene resource by name |
| `!scdowngrade` | `scd` | reply to `.sc` | Downgrade an SC file to version 1 |
| `!scdiff` | `scdi` | `!scdiff <old> <new> <file>` or attach 2 `.sc` files | Diff the exports of two `.sc` versions |

```text
!sc2frames shelly_run
!firstframe colette_win
!scdiff v69 v70 characters.sc
!scdiff cn67 cn68 ui.sc
```

### Face Extraction

| Command | Aliases | Usage | What it does |
|---|---|---|---|
| `!faceraw` | | `!faceraw <name> <index>` | Transparent PNG cutout of a character face. Reply to a texture to apply it |
| `!faceraws` | | `!faceraws` | Search the available faceraw collection |
| `!face` | `fc` | `!face` | Retrieve a face via the face utility |

```text
!faceraw colette 4
!faceraw shade_def_win
```

### Compression

| Command | Aliases | What it does |
|---|---|---|
| `!csvc` | `csvcompress` | Compress a CSV |
| `!csvd` | `csvdecompress` | Decompress a CSV |

### Utilities

| Command | Aliases | What it does |
|---|---|---|
| `!help` | `h`, `assist` | Help interface |
| `!commands` | `cmd` | Full command list |
| `!ping` | `latency` | Bot latency |
| `!load` | `cpu`, `server` | Host CPU and RAM usage |
| `!embed` | `json2embed`, `j2e` | Turn JSON into a Discord embed |
| `!credits` | `c`, `credit` | Contributors and credits |
| `!invite` | `inv` | Bot and dev-server invites |

**Slash commands:** `/help`, `/ping`, `/commands`, `/aliases`, `/credits`, `/invite`, `/rules`, `/source-code-print`, `/roleadd`, and the admin-only `/echo`.

---

## Workflows

<details>
<summary><b>Find a model, fix it, open it in Blender</b></summary>

```text
!find shelly geo        → pick a result
!send 1                 → download shelly_geo.glb
!fixglb                 → (reply to the file) get a proper 3D structure
!glb2blend              → (reply to the fixed file) get a .blend
```
</details>

<details>
<summary><b>Animate a character</b></summary>

Attach the geometry and the animation together in one message:

```text
geo.glb + walk.glb
!glbanim
```
</details>

<details>
<summary><b>Make a custom-textured face</b></summary>

```text
!faceraw colette 4      → transparent cutout
!tex shelly_redux       → (reply to the faceraw) apply the texture
```
</details>

<details>
<summary><b>Dump every frame of an animation</b></summary>

```text
!sc2frames shelly_003_still
```
Attach the required `.sc` resources, or a combined `characters.sc`.
</details>

<details>
<summary><b>See what changed between two game versions</b></summary>

```text
!compare v55 v56 glb         → new/changed files
!scdiff v69 v70 characters.sc → what changed inside an SC
```
</details>

---

## Supported Formats

| Format | Used for |
|---|---|
| `.glb` | Conversion, repair, UV fix, animation, smooth shading |
| `.fbx` | Conversion, smooth shading |
| `.obj` `.stl` `.dae` `.blend` | Conversion |
| `.scw` | Conversion to/from DAE, animation |
| `.sc` | Inspect, render, GIF, frames, downgrade, diff |
| `.sctx` `.ktx` `.pvr` `.png` | Texture conversion |
| `.csv` | Compression / decompression |

> Not every format supports every feature or metadata type. Conversions are only as faithful as the source and target formats allow.

---

## FAQ

<details><summary><b>Is Collex free?</b></summary>
Yes. Invite it and use the commands in any server where it has permission.
</details>

<details><summary><b>Is Collex open source?</b></summary>
No. The bot's code is private, but all commands, aliases and workflows are documented here.
</details>

<details><summary><b>How do I convert a Brawl Stars model from GLB to FBX?</b></summary>
Upload the <code>.glb</code> to a channel with Collex, reply to it with <code>!glb2fbx</code>, and the bot sends back the FBX.
</details>

<details><summary><b>How do I convert an SC file to PNG?</b></summary>
Reply to the <code>.sc</code> file with <code>!sc2png</code>. For a GIF use <code>!sc2gif</code>; for every frame use <code>!sc2frames</code>.
</details>

<details><summary><b>How do I get a transparent Brawl Stars face?</b></summary>
Use <code>!faceraw &lt;name&gt; &lt;index&gt;</code>, for example <code>!faceraw colette 4</code>.
</details>

<details><summary><b>Do I need to install anything?</b></summary>
No. Collex is a hosted Discord bot. Invite it, then use the commands where it has permission to read and reply.
</details>

<details><summary><b>Which games are supported?</b></summary>
Brawl Stars and Clash Royale modding workflows. Individual commands (like `!find`) depend on which asset collections are loaded.
</details>

<details><summary><b>My command did nothing.</b></summary>
Most commands need a file. Make sure you <b>replied to the message with the file</b> or attached it to the command message, and that the file extension matches what the command expects.
</details>

<details><summary><b>What if the result is huge?</b></summary>
Files over the upload limit are zipped and sent as a download link automatically.
</details>

<details><summary><b>Can I download several files at once?</b></summary>
Yes. Run `!find`, then `!send 1 2 3`.
</details>

<details><summary><b>Difference between <code>!firstframe</code> and <code>!sc2frames</code>?</b></summary>
`!firstframe` grabs one frame as a faceraw. `!sc2frames` dumps every frame as separate PNGs.
</details>

<details><summary><b>Do I need to run <code>!fixglb</code> before <code>!glbanim</code>?</b></summary>
No, `!glbanim` accepts raw geometry and animation GLBs.
</details>

---

## Aliases

| Command | Aliases |
|---|---|
| `find` | `f`, `search` |
| `send` | `s`, `d`, `download` |
| `tex` | `texture` |
| `compare` | `diff`, `comp` |
| `fixglb` | `f2g`, `glb2glb`, `glbfix`, `gf` |
| `glb2sc` | `glb2flat`, `g2sc` |
| `uv` | `uvf`, `uvfix`, `fixuv` |
| `smoothshade` | `ss`, `smooth`, `shadesmooth` |
| `glbanim` | `ga`, `glbanime` |
| `scwanim` | `scwa`, `sa` |
| `ktx2png` | `ktx2` |
| `pvr2png` | `pvr2` |
| `sctx2png` | `sctx2` |
| `sctxdecode` | `decode` |
| `scdowngrade` | `scd` |
| `scinfo` | `sci` |
| `scdiff` | `scdi` |
| `sc2png` | `sc2` |
| `sc2frames` | `sc2f` |
| `firstframe` | `ff` |
| `exportname` | `export` |
| `face` | `fc` |
| `csvc` / `csvd` | `csvcompress` / `csvdecompress` |
| `help` | `h`, `assist` |
| `commands` | `cmd` |
| `ping` | `latency` |
| `load` | `cpu`, `server` |
| `embed` | `json2embed`, `j2e` |
| `credits` | `c`, `credit` |
| `invite` | `inv` |

---

## Documentation

| Document | Contents |
|---|---|
| [Command reference](docs/COMMANDS.md) | Every command, alias, input and example |
| [FAQ](docs/FAQ.md) | Answers to common questions |
| [Supported formats](docs/FORMATS.md) | File formats and the operations available for each |
| [Guides](docs/GUIDES/README.md) | Step-by-step tutorials |
| [Glossary](docs/GLOSSARY.md) | Modding terms explained |
| [Support](docs/SUPPORT.md) | Troubleshooting, bug reports and the support server |
| [Privacy policy](docs/PRIVACY.md) | What data Collex handles |
| [Terms of Service](docs/TERMS.md) | Acceptable use and disclaimers |
| [Changelog](docs/CHANGELOG.md) | Notable changes |
| [Security](SECURITY.md) | Reporting abuse or security issues |

---

## Credits

Collex is built on a stack of community tools and the work of many modders. Run `!credits` in Discord for the full contributor list.

---

## Disclaimer

Collex is an independent, community-made project. It is **not affiliated with, endorsed by, or sponsored by Supercell**. Supercell, Brawl Stars, Clash Royale and related names and assets are the property of their respective owners.

<div align="center">

**COLLEX** - Supercell modding tools, directly inside your Discord server.

[Add to Discord](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288)

</div>
