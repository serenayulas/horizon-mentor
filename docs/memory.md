# Memory and the Obsidian Vault

Everything Horizon Mentor knows about you lives in `memory/`: plain Markdown notes on your machine, never committed to git. The folder doubles as an [Obsidian](https://obsidian.md/) vault. This page explains what is stored, how it grows, and what you see in Obsidian.

## How Memory Personalizes the Journey

| Note | What the mentor uses it for |
| --- | --- |
| `profile.md` | Written during Discovery from your answers only; its Taste section collects works you love and ones that leave you cold, so suggestions start from your references. A short summary is printed at the start of every session. `explore` builds the first map of clusters from your interests; `researcher` and `muse` receive your goals, time, learning style, resource preferences, and unrelated interests; `learning-science` skips what you already know; `review` re-confirms sections every few months. |
| `journey.md` | Your current stage, focus, and next step. Printed at the start of every session, so the mentor opens with where you left off and proposes moves that fit your stage. |
| `map/` | Your reactions, in your own words, to every door you explored. Later suggestions build on what excited you and avoid what bored you. |
| `works/` | The books, films, games, and music you love. Examples and doors are anchored to them. |
| `projects/`, `concepts/`, `sources/` | What you actually built, learned, and read. Plans and reviews start from your real history, not from generic advice. |

Nothing is recorded that you did not say or confirm. Ideas you did not choose are not saved as commitments.

## What Is Stored Where

```text
memory/
├── home.md         start here: links to everything
├── profile.md      who you are: interests, skills, preferences, goals
├── journey.md      where you are now, observations, a log of sessions
├── map/            your interest map
│   ├── <Cluster>.md     a group of related interests ("Image and aesthetics")
│   ├── <Theme>.md       something that runs across clusters ("Music")
│   ├── <Thread>.md      one direction you are exploring ("Film simulation")
│   └── Map.canvas       optional mind map you can rearrange
├── works/          one note per book, film, game, album, or creator you love
├── projects/       one note per project you decided to do
├── concepts/       one note per concept you are learning, in your words
├── sources/        one note per resource you actually used, with your notes on it
└── tracker.md      your commitments and the review queue
```

Note formats are documented in `templates/memory/<folder>/README.md`.

### When a Note Is Created

A note appears only when you actually work on something, so the vault stays small and meaningful:

| Note | Created when |
| --- | --- |
| Cluster | You confirm the grouping the mentor proposed |
| Theme | An interest turns out to run across several clusters |
| Work | You mention a book, film, game, album, or creator you love |
| Thread | You want to keep exploring a door |
| Project | You decide to do a project |
| Concept | You start learning or using a concept |
| Source | You read, watch, or use a resource |

### Status Properties

Each note carries YAML properties that Obsidian shows at the top of the note and that `scripts/due.py` reads:

| Note | Property | Values |
| --- | --- | --- |
| Thread | `status` | `mapped`, `widening`, `deepening`, `chosen`, `parked`, `dropped` |
| Project | `status` | `planned`, `active`, `paused`, `done`, `dropped` |
| Source | `status` | `to read`, `reading`, `done`, `abandoned` |

Threads that are `widening` or `deepening`, and projects that are `active`, are listed at the start of each session.

## What You See in Obsidian

Open the `memory` folder (not the repository root) with **Open folder as vault**, then open `home`.

### Opening and Keeping the Graph

- **Open it:** press `Ctrl+G` (`Cmd+G` on macOS), or click **Open graph view** in the ribbon, the icon bar on the far left. If you do not see the ribbon, turn on **Settings → Appearance → Show ribbon**. The command palette (`Ctrl+P`, "Open graph view") always works too.
- **Keep it open:** drag the graph tab into the right sidebar, where it stays across restarts, or right-click the tab and choose **Pin** so it is not closed by accident.

### Graph View

Notes are connected with `[[wikilinks]]`, so the graph view draws your journey as a network. The vault ships with color groups (`.obsidian/graph.json`):

| Color | Notes | What it means |
| --- | --- | --- |
| Grey | `home`, `journey`, `profile` | The center: who you are and where you are |
| Purple | Clusters | Your big areas of interest |
| Pink | Themes | What runs through several clusters, like music |
| Teal | Works | Books, films, games, and music you love, sitting under the clusters they touch |
| Blue | Threads | Directions you explored inside a cluster |
| Orange | Projects | What you decided to build |
| Green | Concepts | What you learned |
| Yellow | Sources | What you read or used |

A typical path through the graph reads like your story:

```text
[Image and aesthetics] ── [Film simulation] ── [Roll vs simulation] ── [Color negative] ── [spektrafilm docs]
      cluster                 thread (chosen)         project               concept              source
```

How to read it:

- **Hubs** are nodes with many links. A concept linked from projects in different clusters shows where your interests meet; that is often where your most original work is.
- **Isolated blue nodes** are threads you explored but never connected to anything; they are usually `parked` or `dropped`.
- **Orange nodes with few links** are projects that have not yet produced concepts or used sources.

If the colors do not appear (for example, because you opened the vault before this file existed), open the graph view settings and add groups with the queries `[type:cluster]`, `[type:theme]`, `path:map`, `path:works`, `path:projects`, `path:concepts`, and `path:sources`. Use the **local graph** of a thread or project to see only its neighborhood.

### Canvas Mind Map

If you ask for one during the Map stage, the mentor writes `map/Map.canvas`, a normal file in the file explorer: clusters with their threads and works around them. Rearrange it freely. When the mentor updates it, it only adds new nodes and never moves yours.

### Properties and Search

Search by property to filter the vault, for example `[status:deepening]` or `[type:project] [status:active]`. Obsidian's core Bases feature can turn these properties into tables if you like; nothing in Horizon Mentor depends on it.

## Privacy and Location

- `memory/` is git-ignored: none of it is ever pushed.
- To keep the vault somewhere else (for example, a synced folder), move it and link it back as `memory/`:

  ```bash
  ln -s "/path/to/vault" memory                 # macOS / Linux
  ```

  ```bat
  mklink /J memory "D:\path\to\vault"           :: Windows, no admin needed
  ```
- Never store passwords, keys, or sensitive personal data in memory.
