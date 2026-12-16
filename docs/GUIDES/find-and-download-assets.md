# Find and download assets

Search game files, download them, and get textures.

**You need:** a channel where Collex is present.
**Commands used:** `!find`, `!send`, `!tex`

[Back to guides](README.md)

---

## 1. Search

```text
!find shelly geo
```

Terms can be in any order. Use several words to narrow the results.

## 2. Pick a game or version

Add a prefix to search a specific collection.

| Prefix | Collection |
|---|---|
| `v` or `vNN` (or just `NN`) | Global Brawl Stars, for example `v70` |
| `cn` or `cnNN` | Chinese Brawl Stars, for example `cn68` |
| `cr` or `crNN` | Clash Royale |

```text
!find v43 shelly
!find cn68 colette
!find cr glb
!find cn virgo colette glb
```

## 3. Find what is new in a version

Give two versions, newer first. Collex can show files that exist in the newer version but not in the older one. Add a filename to narrow the list.

```text
!find v70 v69
!find v70 v69 highres.sctx
```

## 4. Download results

Each search result has a number. Send the numbers you want.

```text
!send 1
!send 1 2 3
```

You can also send by filename, with an optional version first:

```text
!send shelly_geo.glb
!send v70 shelly_geo.glb
```

`!send` uses the numbers from the most recent search. If you search again, run `!send` with the new numbers.

## 5. Get a texture

```text
!tex colette
!tex v68 colette
!tex cn colette_virgo_black
```

Reply to a face image with `!tex` and Collex can use the texture in its image-overlay workflow instead of returning the file alone.

## 6. Large files

If a result is over 20 MB, Collex zips it and gives you a temporary link that works for 1 hour.

## Troubleshooting

| Problem | Fix |
|---|---|
| No results | Use fewer words, remove the version prefix, or check the spelling |
| `!send` returned the wrong file | You searched again in between. Run `!find`, then `!send` |
| Link stopped working | Large-result links expire after 1 hour. Run the command again |

## Related

- [`!find` and `!send` in the command reference](../COMMANDS.md#asset-search-and-retrieval)
- [Convert and fix 3D models](convert-and-fix-3d-models.md)
