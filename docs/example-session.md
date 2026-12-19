# Example Session

A shortened, fictional first week. The user is a UX designer with about six free hours a week. Replies are trimmed.

## 1. First session: Discovery

The SessionStart hook runs before the first message:

```text
[horizon-mentor] Created memory files from templates: memory/home.md, memory/journey.md, ...
[horizon-mentor] Status as of 2026-03-02:
- Profile is empty: run Discovery before giving personal recommendations
```

> **User:** Let's explore my interests.
>
> **Mentor:** Before anything else, a few questions: what do you do and enjoy, how much time do you have each week, do you prefer free resources, and what usually makes you drop a side project?

The mentor writes only what the user confirms to `memory/profile.md` and moves the journey to `map`.

## 2. Map

> **Mentor:** Here is how I'd group what you told me; correct me if it's off:
>
> 1. **Places and maps**: cartography, city walks, architecture
> 2. **Small worlds**: puzzle games, miniatures, short stories
> 3. **Craft**: drawing, typography
>
> One thing I noticed, as a question: many of these are about places you can hold in your head. Does that ring true? Which group pulls hardest right now?
>
> **User:** Yes! Places and maps, definitely. And music is in everything I do.

Only now, after the user confirms, the mentor writes three cluster notes in `memory/map/` and a theme note, `Music`, linked from all of them.

## 3. References before suggestions

> **Mentor:** Before I suggest anything: what are two or three things you love in this space?
>
> **User:** Calvino's *Invisible Cities*, and the game *Monument Valley*.

Each becomes a note in `memory/works/`, with why the user loves it in their own words, linked to the clusters it touches and from Loves in the profile's Taste section. In Obsidian's graph, both works sit between "Places and maps" and "Small worlds".

> **Mentor:** Then a few doors, anchored to those:
>
> 1. **Imaginary atlases**: maps of places that do not exist. Because you love *Invisible Cities*: Judith Schalansky's *Atlas of Remote Islands*, real islands told like fables.
> 2. **Walkable puzzles**: spaces that are the puzzle, like *Monument Valley*.
> 3. **Sound maps**: places described only by what you hear there.
>
> Which one makes you want to open a notebook? Want me to bring in unexpected angles from `muse` as well?

## 4. A reaction is remembered

> **User:** The sound maps idea leaves me cold, but imaginary atlases, yes.

The thread note "Imaginary atlases" is created with status `deepening` and the user's reaction; "sound maps" goes to Leaves cold in the Taste section, so it is not suggested again.

## 5. Converge and go deep

After two more turns of deepening, the user chooses:

> **User:** I want to make a small atlas of invented cities, one page per city.
>
> **Mentor:** Great. Want `researcher` to find free tools and a few lesser-known atlas makers worth studying?

With the user's yes, the researcher returns a short, ordered path anchored to the user's taste. `project-builder` proposes two scopes; the user picks "six cities in six weeks". The mentor creates a project note in `memory/projects/`, adds one commitment to `memory/tracker.md` that links to it, and moves the journey to `build` with the project as Focus.

## 6. Next session

```text
[horizon-mentor] Status as of 2026-03-09:
- Journey: stage build; focus: [[Atlas of invented cities]]; next step: draw the first city
- Moves that fit this stage: project-builder (including Share); experiment-design; offer red-teamer. Offer sub-agents before calling them.
- Profile summary (memory/profile.md): Loves (works, creators, styles): [[Invisible Cities]]; [[Monument Valley]]; Leaves cold or dislikes: sound maps; ...
```

> **Mentor:** Last time you chose the atlas and planned to draw the first city. Did it happen, or should we make the first page smaller?

If the mentor ever misses something during a conversation, typing `/save` makes it sweep the session and write what was missed.
