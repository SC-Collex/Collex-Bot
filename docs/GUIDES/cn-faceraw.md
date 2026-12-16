# Get a CN faceraw

Extract a character face from a Chinese Brawl Stars scene file.

**You need:** a channel where Collex is present.
**Commands used:** `!find`, `!send`, `!scinfo`, `!firstframe`

[Back to guides](README.md)

---

Global faceraws can be fetched with `!faceraw`. CN faceraws take a few more steps, because you extract the face from the scene file yourself.

## 1. Find the file that contains the face

Search the CN collection for the character, the skin and the `sc` file type:

```text
!f cn colette virgo k2 sc
```

## 2. Download it through the bot

Use the result number or the file name from the search:

```text
.s faces_anim_colette_virgo_black_k2.sc
```

## 3. Read the export names

Reply to the downloaded `.sc` file with:

```text
.sci
```

`.sci` is the alias of `!scinfo`. It lists what is inside the file, including its export names. Note the export name of the face animation.

## 4. Extract the first frame

Reply to the same `.sc` file with `!firstframe` and the export name:

```text
.firstframe colette_virgo_001_win_K2
```

Collex returns the first frame as the face image.

## Tips

- The examples use `.` as the prefix. `!` works the same way.
- If a command says it needs a texture, attach the matching `_tex.sc` file too.
- If the export name is rejected, run `!scinfo` again and copy the name exactly.

## Troubleshooting

| Problem | Fix |
|---|---|
| Search finds nothing | Remove words from the query, or check the skin name |
| `!firstframe` fails | Check the export name against the `!scinfo` output |
| Output is blank | Provide the matching `_tex.sc` file |

## Related

- [`!scinfo` and `!firstframe` in the command reference](../COMMANDS.md#sc-and-scw-tools)
- [FAQ: faces](../FAQ.md#7-faces-and-faceraws)
