---
slug: brawl-stars-modding-bot
title: Brawl Stars Modding Bot for Discord | Collex
h1: Is there a Brawl Stars modding bot?
description: Yes. Collex is a free Discord bot for Brawl Stars and Clash Royale modding. It finds game files, converts 3D models and textures, exports SC scenes and extracts faces.
kicker: Brawl Stars modding
---
**Yes. Collex is a free Discord bot for Brawl Stars and Clash Royale modding.** Invite it to a Discord server, then use chat commands to find and download game files, convert 3D models and textures, export SC scenes and extract character faces. There is nothing to install.

[Add Collex to Discord](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) or read the [quick start guide](/guides/basic-usage/).

## What can a Brawl Stars modding bot do?

Collex bundles the tools modders usually need separately:

| Task | Command | Guide |
|---|---|---|
| Search and download game files by version | `!find`, `!send` | [Find and download assets](/guides/find-and-download-assets/) |
| Get Brawl Stars 3D models | `!find shelly geo`, `!fixglb` | [Brawl Stars 3D models](/brawl-stars-3d-models/) |
| Convert GLB, FBX, OBJ, STL, DAE and BLEND | `!glb2fbx` and similar | [Convert GLB to FBX](/convert-glb-to-fbx/) |
| Convert SCTX, KTX and PVR textures to PNG | `!sctx2png`, `!ktx2png`, `!pvr2png` | [Formats](/formats/) |
| Export SC scenes as PNG, GIF or frames | `!sc2png`, `!sc2gif`, `!sc2frames` | [Convert SC to PNG](/convert-sc-to-png/) |
| Extract transparent character faces | `!faceraw`, `!firstframe` | [CN faceraw guide](/guides/cn-faceraw/) |
| Compare two game versions | `!compare`, `!scdiff` | [Commands](/commands/#version-comparison) |

See the [full command reference](/commands/) for every command and alias.

## Which games does it support?

Collex is built for Supercell game modding workflows, mainly **Brawl Stars** (Global and Chinese versions) and **Clash Royale**. Which asset collections and versions are available depends on the command and the data configured for the bot.

## How do I use it?

1. [Invite Collex](https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288) to a server where you have the Manage Server permission.
2. Send `!help` in a channel where the bot can read and send messages.
3. Search with `!find shelly geo`, or upload a file and reply to it with a command such as `!glb2fbx`.

Collex uses the prefix `!`. The prefixes `?` and `.` also work.

## Is Collex official?

No. Collex is an independent community project. It is not affiliated with, endorsed by or sponsored by Supercell. Game assets belong to their respective owners, and you are responsible for how you use them. Check Supercell's fan content rules before you publish anything made with them.

## Is it free and private?

Collex is free to use. It does not track users or servers and does not store personal data. See the [privacy policy](/privacy/) and the [terms of service](/terms/).

## Common questions

**Do I need Blender or other software?** No. Collex runs the conversions for you and sends back the file.

**Can I use it in direct messages?** No. Use it in a server channel where the bot has permission.

**What if my file is large?** Results over 20 MB are zipped and sent as a download link that works for 1 hour.

**Where can I get help?** Join the [support server](https://discord.gg/RFNVxd6TzD) or read the [FAQ](/faq/).
