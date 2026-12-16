# Basic usage

Learn how Collex commands work in about five minutes.

**You need:** a Discord server where Collex is present and can read and send messages.
**Commands used:** `!help`, `!ping`, `!find`, `!glb2fbx`

[Back to guides](README.md)

---

## 1. Make sure the bot is working

Send this in a channel where Collex has access:

```text
!ping
```

If the bot replies with its latency, it is online and can see the channel. If it does not reply, check that it has **View Channel** and **Send Messages** there. See [SUPPORT.md](../SUPPORT.md).

## 2. Know the prefix

Commands start with `!`. The prefixes `?` and `.` also work, so `!find`, `?find` and `.find` do the same thing. Commands are not case sensitive.

## 3. See what is available

```text
!help
!commands
```

`!help` shows the help interface and `!commands` lists the commands. Slash commands such as `/help` and `/commands` work too. The full reference is in [COMMANDS.md](../COMMANDS.md).

## 4. Commands that take text

Some commands only need words. For example, search for files:

```text
!find shelly geo
```

Terms can be in any order, and filenames are matched fuzzily.

## 5. Commands that take a file

Most conversion and scene commands process a file. There are two ways to give it one:

**Reply method (recommended)**

1. Upload your file to the channel.
2. Use Discord's reply on that message.
3. Type the command as your reply, for example:

```text
!glb2fbx
```

**Attach method**

Upload the file in the same message as the command.

Collex reads the file from the command message or from the message you replied to.

## 6. Receiving results

The bot replies with the converted file. If the result is larger than 20 MB, Collex zips it and gives you a temporary download link that works for 1 hour.

## 7. Aliases

Most commands have shorter names. For example, `!f` is `!find` and `!s` is `!send`. Aliases are listed with each command in [COMMANDS.md](../COMMANDS.md).

## Troubleshooting

| Problem | Fix |
|---|---|
| Nothing happens | Check the prefix and that the bot can see the channel |
| "File not found" style reply | Reply directly to the message that has the file, or attach it to the command message |
| The bot rejects the file | Check the extension matches the command (for example `.glb` for `!glb2fbx`) |

## Next

- [Find and download assets](find-and-download-assets.md)
- [Convert and fix 3D models](convert-and-fix-3d-models.md)
