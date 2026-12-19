# Works

One note per work the user loves: a book, film, series, game, album, artist, or creator. Works are the user's taste compass: the mentor anchors its examples to them and links them to the clusters they touch, so patterns appear as works accumulate. Works the user dislikes are not notes; they are one line in the Taste section of `profile.md`.

File: `works/<Title>.md`. Kind: `book`, `book series`, `film`, `series`, `game`, `album`, `artist`, `creator`, or another short word.

```markdown
---
type: work
kind: book series
clusters:
  - "[[Cluster name]]"
  - "[[Another cluster]]"
added: YYYY-MM-DD
---

# Title

Creator, year.

## Why I Love It
The user's own words.

## What It Sparked
Ideas or threads it led to, each marked chosen or not.

## Related
[[A thread]], [[a theme]], [[another work]]
```

Link the work from the Loves line in the Taste section of `profile.md` (`[[Title]]`). On the map canvas, place a work as a small file node under the clusters it belongs to.
