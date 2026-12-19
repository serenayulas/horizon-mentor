# Interest Map

One note per interest cluster, one per cross-cutting theme, and one per thread being explored. Wikilinks connect threads to clusters, to each other, and to sources, so the Obsidian graph shows the map. Ideas and candidates live here; only commitments the user makes go to `tracker.md`. Works the user loves (books, films, games) are not map notes: they live in `works/` and link to the clusters they touch.

## Cluster Note

File: `map/<Cluster name>.md`

```markdown
---
type: cluster
---

# Cluster name

What draws the user here, in their words.
```

## Theme Note

An interest that runs across several clusters (music, for example). One theme note instead of the same sentence in every cluster; clusters and threads link to it.

File: `map/<Theme name>.md`

```markdown
---
type: theme
---

# Theme name

How this runs through the user's interests, in their words.

## Appears In
[[A cluster]], [[a thread]]
```

## Thread Note

File: `map/<Thread name>.md`. Status: `mapped`, `widening`, `deepening`, `chosen`, `parked`, `dropped`. `scripts/due.py` lists threads that are `widening` or `deepening`. List every cluster the thread belongs to under `clusters`.

```markdown
---
type: thread
status: widening
clusters:
  - "[[Cluster name]]"
  - "[[Another cluster]]"
last_touched: YYYY-MM-DD
---

# Thread name

## Why It Pulls Me
The user's own words: what excites them, what bores them.

## Doors and Tastes
- Door explored, with a [taste](link) and the user's reaction.

## Related
[[Another thread]], [[a theme]], [[a source]]
```

## Map Canvas (Optional)

If the user wants a mind map, write `map/Map.canvas` in the open [JSON Canvas](https://jsoncanvas.org/) format, which Obsidian opens natively. One file node per cluster note, its thread notes placed around it, and an edge from each cluster to its threads:

```json
{
  "nodes": [
    {"id": "c1", "type": "file", "file": "map/Image.md", "x": 0, "y": 0, "width": 260, "height": 80, "color": "5"},
    {"id": "t1", "type": "file", "file": "map/Film simulation.md", "x": 360, "y": -60, "width": 260, "height": 80}
  ],
  "edges": [
    {"id": "e1", "fromNode": "c1", "toNode": "t1"}
  ]
}
```

Place a work (from `works/`) as a smaller file node under the clusters it belongs to, with an edge from each; place a theme between the clusters it runs through. The user may rearrange the canvas. When updating it, keep existing nodes and their positions; only add nodes and edges for new clusters, themes, threads, and works, placed near their cluster.
