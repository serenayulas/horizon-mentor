# Templates

`memory/` holds the empty starting state of the mentor's memory. It is committed; the real `memory/` folder at the repository root is git-ignored and stays on your machine.

- On the first session, the SessionStart hook (`scripts/due.py`) creates any missing note and folder in `memory/` from these templates. It never overwrites existing notes.
- Each folder's `README.md` (for example `memory/projects/README.md`) describes the note format for that folder. These stay here and are not copied: the skills read the formats from `templates/`, so a format update reaches everyone.
- `scripts/run_evals.py` runs every eval case against these templates instead of your real memory.

Keep these files empty.
