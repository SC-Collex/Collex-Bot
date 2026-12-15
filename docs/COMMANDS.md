# Collex command reference

This page documents the public commands registered by Collex. The examples use `!` as the prefix. Collex's message parser also accepts several legacy prefixes; `!` is the recommended prefix for documentation and examples.

Many conversion commands accept a file attached to the command message or a file attached to the message being replied to. If a command requires an attachment, attach the input file or reply to the message that contains it.

## Contents

- [Asset search and retrieval](#asset-search-and-retrieval)
- [Version comparison](#version-comparison)
- [3D model processing](#3d-model-processing)
- [3D model conversions](#3d-model-conversions)
- [Texture conversion and decoding](#texture-conversion-and-decoding)
- [SC and SCW tools](#sc-and-scw-tools)
- [Face resources](#face-resources)
- [CSV utilities](#csv-utilities)
- [General commands](#general-commands)
- [Alias index](#alias-index)

## Asset search and retrieval

### `find`

Search game fingerprint files using one or more filename keywords.

**Aliases:** `f`, `search`

**Usage:**

```text
!find <query>
!find <game/version> <query>
!find <new-version> <old-version> [query]
```

**Examples:**

```text
!find shelly geo
!find cn colette virgo
!find cr glb
!find v70 v69 highres.sctx
!find cn68 cn67
```

Recognized game/version prefixes include:

- `v` or `vNN` / `NN` - Global Brawl Stars data (for example, `v70` or `70`).
- `cn` or `cnNN` - Chinese Brawl Stars data (for example, `cn68`).
- `cr` or `crNN` - Clash Royale data (for example, `cr` or `crNN`).

When two version prefixes are supplied, `find` can show files present in the newer version but absent from the older one. An optional filename query narrows the results.

### `send`

Retrieve one or more files from the selected fingerprint collection. It can use an exact filename or a result number from a previous `find` search in the channel.

**Aliases:** `s`, `d`, `download`

**Usage:**

```text
!send <filename>
!send <result-number> [result-number ...]
!send <version/game-prefix> <filename>
```

**Examples:**

```text
!send shelly_geo.glb
!send 1
!send 1 2 3
!send v70 shelly_geo.glb
```

A single filename lookup can use fuzzy matching. Multiple result numbers can be requested together. Large files may be returned through a download link instead of a direct Discord attachment.

### `tex`

Search for and retrieve a game texture. If the command replies to an image attachment, Collex can use the retrieved texture in its image-overlay workflow.

**Alias:** `texture`

**Usage:**

```text
!tex <texture-query>
!tex <version> <texture-query>
!tex cn <texture-query>
!tex cn<version> <texture-query>
```

**Examples:**

```text
!tex colette
!tex v68 colette
!tex cn colette_virgo_black
!tex cn66 colette
```

The texture lookup implementation includes Global and Chinese Brawl Stars collections. The default versions are implementation-configured and may change.

## Version comparison

### `compare`

Compare two game fingerprint versions and optionally filter the comparison by a filename or extension/path fragment.

**Aliases:** `diff`, `comp`

**Usage:**

```text
!compare <old-version> <new-version> [filter]
```

**Examples:**

```text
!compare v67 v68
!compare v67 cn67
!compare v67 v68 geo.glb
!compare v67 v68 sctx
```

Version identifiers can use `vNN` or `NN` for Global Brawl Stars and `cnNN` for Chinese Brawl Stars. The command's implementation compares those fingerprint collections.

### `scdiff`

Compare the exports from two SC files. You can provide two `.sc` attachments (first attachment is the old file, second is the new file), or specify two versions and a file path to retrieve from the fingerprint collections.

**Alias:** `scdi`

**Usage:**

```text
!scdiff <old-version> <new-version> <file>
```

**Examples:**

```text
!scdiff v69 v70 characters.sc
!scdiff cn67 cn68 ui.sc
```

Alternatively, attach two `.sc` files to the command message, in old-then-new order:

```text
!scdiff
```

## 3D model processing

### `fixglb`

Run Collex's GLB fixing workflow on an attached or replied-to `.glb` model.

**Aliases:** `f2g`, `glb2glb`, `glbfix`, `girlfriend`, `gf`

**Usage:**

```text
!fixglb
```

### `glb2sc`

Run Collex's GLB flattening operation on a `.glb` model. Despite the command name, this workflow returns a flattened GLB file.

**Aliases:** `glb2flat`, `g2sc`

**Usage:**

```text
!glb2sc
```

### `uv`

Run the GLB UV-fixing workflow. The implementation accepts one or more `.glb` attachments, or a reply to a message containing a `.glb` file.

**Aliases:** `uvf`, `uvfix`, `fixuv`

**Usage:**

```text
!uv
```

### `smoothshade`

Apply the smooth-shading operation to a supported model attachment.

**Aliases:** `shadesmooth`, `ss`, `smooth`

**Usage:**

```text
!smoothshade
```

### `glbanim`

Combine a geometry GLB with an animation GLB. The geometry filename is identified by `_geo`; the other GLB is treated as the animation input. If both are not attached, the command can also resolve missing inputs using version/query arguments or recent search results.

**Aliases:** `ga`, `gay`, `glbanime`, `!ga`

**Usage:**

```text
!glbanim
!glbanim <version> <geometry-query> <animation-query>
!glbanim <geometry-result-number> <animation-result-number>
```

**Example:**

```text
!glbanim v67 colette_geo colette_win
```

Attach both GLB files together when using the attachment workflow.

### `scwanim`

Run the SCW animation workflow using a geometry file and an optional animation file.

**Aliases:** `scwa`, `sa`

**Usage:**

```text
!scwanim
```

Attach the relevant SCW input file(s), or reply to a message containing them.

## 3D model conversions

These commands convert the attached or replied-to input model to the format named by the command. Input is normally supplied as an attachment; arguments are not required for the standard conversion workflow.

| Command | Conversion |
|---|---|
| `glb2fbx` | GLB → FBX |
| `fbx2glb` | FBX → GLB |
| `obj2glb` | OBJ → GLB |
| `glb2obj` | GLB → OBJ |
| `glb2stl` | GLB → STL |
| `stl2glb` | STL → GLB |
| `dae2glb` | DAE → GLB |
| `glb2dae` | GLB → DAE |
| `dae2fbx` | DAE → FBX |
| `fbx2dae` | FBX → DAE |
| `glb2blend` | GLB → BLEND |
| `blend2glb` | BLEND → GLB |
| `fbx2blend` | FBX → BLEND |
| `blend2fbx` | BLEND → FBX |
| `obj2blend` | OBJ → BLEND |
| `blend2obj` | BLEND → OBJ |
| `stl2blend` | STL → BLEND |
| `blend2stl` | BLEND → STL |
| `dae2blend` | DAE → BLEND |
| `blend2dae` | BLEND → DAE |
| `scw2dae` | SCW → DAE |
| `dae2scw` | DAE → SCW |

**Examples:**

```text
!glb2fbx
!fbx2glb
!obj2glb
!dae2scw
```

Attach the source model or reply to a message containing it. Conversion fidelity depends on the source and destination formats; do not assume every format-specific feature is preserved.

## Texture conversion and decoding

### KTX and PNG

| Command | Alias | Operation |
|---|---|---|
| `ktx2png` | `ktx2` | KTX → PNG |
| `png2ktx` | — | PNG → KTX |

### PVR and PNG

| Command | Alias | Operation |
|---|---|---|
| `pvr2png` | `pvr2` | PVR → PNG |
| `png2pvr` | — | PNG → PVR |

### SCTX and PNG

| Command | Alias | Operation |
|---|---|---|
| `sctx2png` | `sctx2` | SCTX → PNG |
| `png2sctx` | — | PNG → SCTX |
| `sctxdecode` | `decode` | Decode SCTX to png |

**Examples:**

```text
!sctx2png
!png2sctx
!ktx2png
!pvr2png
!sctxdecode
```

Attach the input file or reply to a message containing it. `sctxdecode` is described by the bot's help content as a beta decoder.

## SC and SCW tools

### `scinfo`

Inspect an SC file and display information extracted from its exports.

**Alias:** `sci`

**Usage:**

```text
!scinfo
```

Attach or reply to an `.sc` file. The implementation can also resolve an SC source from supported arguments.

### `sc2png`

Convert an SC scene resource to a PNG image.

**Alias:** `sc2`

**Usage:**

```text
!sc2png
```

Attach or reply to the relevant `.sc` file.

### `scdowngrade`

Run the SC downgrade workflow, which converts an SC source to the tool's version-1 output format.

**Alias:** `scd`

**Usage:**

```text
!scdowngrade
```

Attach or reply to an `.sc` file.

### `sc2gif`

Export a named scene animation from an SC resource as a GIF. This is a scene-export command, not a general-purpose media conversion command.

**Usage:**

```text
!sc2gif <export-name>
```

**Example:**

```text
!sc2gif colette_def_win
```

Attach or reply to the required SC resource. If the scene requires a separate `_tex.sc` resource, provide it as well.

### `sc2frames`

Export the frames for a named scene animation.

**Alias:** `sc2f`

**Usage:**

```text
!sc2frames <export-name>
```

**Example:**

```text
!sc2frames colette_def_win
```

Attach or reply to the relevant `.sc` file. A matching `_tex.sc` attachment can also be supplied when required.

### `firstframe`

Export the first frame for a named animation from an SC resource.

**Alias:** `ff`

**Usage:**

```text
!firstframe <export-name>
```

**Example:**

```text
!firstframe colette_def_win
```

Attach or reply to the relevant `.sc` file. A matching `_tex.sc` attachment can also be supplied when required.

### `exportname`

Export all frames for a named SC resource through the SC Editor workflow and package the output files into a ZIP archive.

**Alias:** `export`

**Usage:**

```text
!exportname <export-name>
```

Attach or reply to the relevant `.sc` file.

## Face resources

### `faceraw`

Retrieve a face export associated with a model/resource name. An optional index selects an export when multiple exports are available.

**Usage:**

```text
!faceraw <name> [index]
```

**Examples:**

```text
!faceraw shelly_redux 3
!faceraw colette
```

When the command replies to an image attachment, the face can be composited with that image according to the face workflow.

### `faceraws`

Search the face-export database by a character or export name. The search returns matching entries and their available export names.

**Usage:**

```text
!faceraws <query>
```

**Example:**

```text
!faceraws colette
```

### `face`

Run the face utility using its command-specific input workflow.

**Alias:** `fc`

**Usage:**

```text
!face <query-or-input>
```

The precise input options depend on the face workflow; use `!help` for the current bot-side instructions.

## CSV utilities

### `csvc`

Compress a CSV input file.

**Alias:** `csvcompress`

**Usage:**

```text
!csvc
```

Attach or reply to the CSV file.

### `csvd`

Decompress a CSV input file.

**Alias:** `csvdecompress`

**Usage:**

```text
!csvd
```

Attach or reply to the compressed input file.

## General commands

| Command | Aliases | Purpose |
|---|---|---|
| `help` | `h`, `assist` | Display the help pages |
| `commands` | `cmd` | Display the command list |
| `ping` | `latency` | Display bot latency |
| `load` | `cpu`, `server` | Display host/load information |
| `embed` | `json2embed`, `j2e` | Build a Discord embed from JSON input |
| `credits` | `c`, `credit` | Display credits |
| `invite` | `inv` | Display bot/server invite information |

### `embed`

Convert JSON input into a Discord embed.

**Aliases:** `json2embed`, `j2e`

**Usage:**

```text
!embed
```

Provide the JSON using the input method requested by the bot.

## Alias index

| Main command | Aliases |
|---|---|
| `ktx2png` | `ktx2` |
| `pvr2png` | `pvr2` |
| `help` | `h`, `assist` |
| `commands` | `cmd` |
| `ping` | `latency` |
| `load` | `cpu`, `server` |
| `embed` | `json2embed`, `j2e` |
| `credits` | `c`, `credit` |
| `invite` | `inv` |
| `send` | `s`, `d`, `download` |
| `compare` | `diff`, `comp` |
| `tex` | `texture` |
| `find` | `f`, `search` |
| `fixglb` | `f2g`, `glb2glb`, `glbfix`, `girlfriend`, `gf` |
| `glb2sc` | `glb2flat`, `g2sc` |
| `uv` | `uvf`, `uvfix`, `fixuv` |
| `smoothshade` | `shadesmooth`, `ss`, `smooth` |
| `scwanim` | `scwa`, `sa` |
| `glbanim` | `ga`, `gay`, `glbanime`, `!ga` |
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
| `csvd` | `csvdecompress` |
| `csvc` | `csvcompress` |

> Note: The registry also contains the literal alias string `!ga`, which would be invoked as `!!ga` because `!` is a message prefix. The ordinary `ga` alias is invoked as `!ga`; `!glbanim` is the clearest form.
