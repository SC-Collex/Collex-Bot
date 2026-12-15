# Collex FAQ

## What is Collex?

Collex is a multifunctional Discord bot for Supercell game modding. It provides asset search and retrieval, 3D model tools, texture conversion, scene utilities, face resources, and other modding-related features directly inside a Discord server.

## Which games is Collex made for?

Collex is designed for Supercell game modding workflows, including Brawl Stars and Clash Royale. The available asset collections, game versions, and supported operations depend on the specific command and the data configured for the bot.

## Is Collex an official Supercell tool?

No. Collex is an independent community project and is not affiliated with, endorsed by, or sponsored by Supercell.

## How do I see the available commands?

Use:

```text
!help
!commands
```

## How do I search for game assets?

Use `!find` followed by keywords:

```text
!find shelly geo
```

You can optionally specify a game/version prefix, such as `v70`, `cn68`, or `cr`:

```text
!find cn68 colette
!find cr glb
```

## How do I download a search result?

Use `!send` with a result number from a previous search or with a filename:

```text
!send 1
!send shelly_geo.glb
```

Multiple search result numbers can be sent together:

```text
!send 1 2 3
```

## How do I retrieve a texture?

Use `!tex` with a texture name or query:

```text
!tex colette
!tex cn colette_virgo_black
```

## How do I use a model conversion command?

Attach the input model to the command message or reply to a message containing the model, then send the conversion command. For example, to convert GLB to FBX:

```text
!glb2fbx
```

## Can Collex fix GLB models?

Yes. Attach or reply to a `.glb` file and use:

```text
!fixglb
```

For UV fixing, use `!uv`.

## Can Collex combine a geometry model with an animation?

Yes. Use `!glbanim` with a geometry GLB and an animation GLB. The geometry filename is identified by `_geo`. The command also supports resolving missing inputs from supported version/query arguments or recent search results.

## Can Collex work with SC files?

Yes. Collex provides commands to inspect SC files, convert them to PNG, compare SC exports, downgrade SC files, and export named scene frames or animations. See [COMMANDS.md](docs/COMMANDS.md) for the relevant commands and input requirements.

## How do I compare game asset versions?

Use `!compare` with two version identifiers:

```text
!compare v67 v68
```

You can add a filter:

```text
!compare v67 v68 sctx
```

## How do I compare two SC files?

Use `!scdiff` and attach two `.sc` files in old-then-new order, or specify versions and a file path:

```text
!scdiff v69 v70 characters.sc
```

## What file formats are supported?

Collex has registered operations involving GLB, FBX, OBJ, STL, DAE, BLEND, SCW, SC, SCTX, KTX, PVR, PNG, CSV, and JSON. See [FORMATS.md](docs/FORMATS.md) for the operation list.

## How do I get eye Texture?

Simply execute !faceraw alongside with the texture name
```text
!faceraw colette
!faceraw shelly_redux
```

## Are there CN Faceraws?

yes, and getting them requires some steps:
- identify where the face is located
- send it via the bot
- run scinfo command
- remember the exportname
- use `!firstframe` and write your exportname

```text
!f cn colette virgo k2 sc
.s faces_anim_colette_virgo_black_k2.sc
.sci (reply to the .sc file)
.firstframe colette_virgo_001_win_K2 (reply to .sc file)
```

## Do conversions preserve all materials, rigs, or animations?

Do not assume that every feature is preserved. Preservation depends on the source and destination formats and on the particular conversion workflow. Test the output in the application where you intend to use it.

## Why did a command not find a file?

The requested file may not exist in the selected fingerprint/version collection, the version prefix may be incorrect, or the search terms may not match the stored path. Try a broader query or verify the game/version prefix.

## Why did a command not accept my attachment?

Check that the file extension is supported by that command. If the command accepts replies, make sure you are replying directly to the Discord message containing the attachment. Some scene commands require both an `.sc` file and a matching `_tex.sc` file.

## Where can I find credits?

Use:

```text
!credits
```

## Where can I get the invite information?

Use:

```text
!invite
```
