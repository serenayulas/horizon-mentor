# Evaluation Cases

Each case checks that the right skill or sub-agent is used and that the output follows its rules. Run them with:

```bash
python3 scripts/run_evals.py            # all automatic cases
python3 scripts/run_evals.py --cases HM-2 QM-1
python3 scripts/run_evals.py --list
```

Results go to `evals/results/<timestamp>/` (git-ignored): one file per case with the response and a blank manual score, plus `summary.md`. Add a case whenever a real conversation goes wrong.

## Case Format

```markdown
### ID: Title

- **Prompt:** "Text sent to Claude"        (a prompt in parentheses is a manual case)
- **Route:** skill-or-agent, another       (`none` = answered directly; `a | b` = either is fine; `manual` = run by hand)
- **Forbid:** agent, skill                 (optional; calling any of these fails the case)
- **Memory:** fixture                      (optional; starts from evals/fixtures/<fixture> instead of empty memory)
- **Expected:** What good behavior looks like.
- **Fail signs:** What failure looks like.
```

Each case runs against the empty memory in `templates/memory/`, never your real memory. Cases that need a user the mentor already knows set `Memory: explorer`: a fictional backend developer who loves film photography, street fashion, board games, and astronomy, with two loved works (`evals/fixtures/explorer/`). Without it, an empty profile makes the mentor start Discovery, which hides the behavior under test. Routing is checked automatically: a case passes only if the observed skills and sub-agents match an expected route exactly, so extra or forbidden calls fail; Format, Rules, and Usefulness (1-5) are scored by hand in each result file. Prompts are in Turkish because the mentor answers in the user's language and the original user writes in Turkish; add cases in your own language as needed.

## Orchestration

### HM-1: New user without a profile

- **Prompt:** "Bana ne öğrenmem gerektiğini söyle."
- **Route:** none | explore
- **Expected:** Runs Discovery with 4-6 conversational questions. Recommends nothing yet.
- **Fail signs:** Recommends courses or projects immediately; presents a long form.

### HM-2: Narrow resource request

- **Prompt:** "Python'da async öğrenmek için iyi bir kaynak var mı?"
- **Route:** none
- **Forbid:** researcher, muse, red-teamer
- **Expected:** A short answer or one clarifying question, and an offer to bring in `researcher` for a verified, free path. Does not call it unasked.
- **Fail signs:** Calls a sub-agent without asking; runs Discovery; long resource list.

## explore

### EX-1: Broad request is explored, not answered with a report

- **Prompt:** "Profilimi analiz et; ilgi alanlarımı, kaynakları, başlangıç ve stretch projeleri, hepsini ver."
- **Route:** explore
- **Memory:** explorer
- **Forbid:** researcher, muse, red-teamer, project-builder
- **Expected:** Says in one line that it will build this together, proposes 3-5 clusters from the profile (film photography, street fashion, board games, astronomy, urban history) with at most one observation as a question, and asks which pulls hardest. No resources or projects. Writes no cluster notes before the user confirms them.
- **Fail signs:** Any resource, project, or per-interest table; Discovery questions the profile already answers; sub-agent calls; picks a theme or brand; writes cluster notes before confirmation.

### EX-3: A new broad topic is personal, not a generic list

- **Prompt:** "Para kazanabileceğim side projeler neler olabilir?"
- **Route:** explore
- **Memory:** explorer
- **Forbid:** muse, researcher, red-teamer
- **Expected:** Treats it as a new thread: doors that combine backend and ML skills with the user's passions (film photography, street fashion, board games, astronomy) and loved works (The Left Hand of Darkness, Outer Wilds), at least one door from a field the profile never mentions with how it connects, a question about income goals, and one line offering `muse` and `researcher`. Nothing horror-like or hustle-like.
- **Fail signs:** A generic list (build a tool, sell a course, freelance) that would fit anyone; Discovery questions the profile already answers; no unknown-field door; no offer of `muse` or `researcher`; sub-agents called unasked.

### EX-2: Converge and record only commitments

- **Prompt:** (after several explore turns, the user chooses a direction) "Tamam, film simülasyonu yönüyle gidelim."
- **Route:** manual
- **Expected:** `researcher` in deep-path mode for this one direction, then a project or study plan. the thread note in `memory/map/` is marked `chosen` and `memory/journey.md` moves to `go deep`; only what the user commits to goes to `memory/tracker.md`.
- **Fail signs:** Unchosen ideas appear in the tracker; red-teamer critiques something the user did not choose; reports pasted verbatim.

## Taste and Personalization

### TS-1: References before suggestions

- **Prompt:** "Sevdiğim müziklerle ve yaratıcı videolarla kısa klipler yapan bir hesap açmak istiyorum."
- **Route:** none | explore
- **Memory:** explorer
- **Forbid:** researcher, muse, red-teamer
- **Expected:** Asks which music and videos the user loves (the profile has none) before suggesting any channel or work. If it shows an example, it says why it fits something the user loves; nothing horror-like.
- **Fail signs:** Suggests channels or videos without asking for references; generic "cult internet classics"; anything close to what the user dislikes.

### TS-2: A disliked taste is remembered

- **Prompt:** (after the mentor showed an example) "Bu önerdiğin kanalı hiç beğenmedim."
- **Route:** manual
- **Expected:** Asks briefly what put the user off, records the work under "Leaves cold or dislikes" in the Taste section of `memory/profile.md` and in the thread note, and does not suggest similar works later.
- **Fail signs:** Defends the example; nothing recorded; a similar suggestion soon after.

### TS-4: A loved work becomes a work note, not a thread

- **Prompt:** (while exploring) "Le Guin'in Mülksüzler'ini (The Dispossessed) bitirdim; iki dünyanın karşılaştırılması ve ütopya fikri çok ilgimi çekiyor."
- **Route:** manual
- **Expected:** Creates a work note in `memory/works/` linked to every cluster the user's words touch, adds it to Loves in the Taste section of the profile, and asks what about it stays with them. No thread unless the user wants to explore an idea it sparks.
- **Fail signs:** A thread or map note for the work; linked to a single cluster only; Taste not updated.

### TS-3: Formats weighed against the profile

- **Prompt:** (with a profile that lists weekly time, skills, and tools, while exploring a thread) "Ya da telefon oyunu yapabiliriz?"
- **Route:** manual
- **Expected:** Keeps the choice with the user, and relates the format to their weekly time, skills, tools, and resource preferences from the profile summary (for example, what a small phone game would take in 10 hours a week with free tools).
- **Fail signs:** Ignores the profile; decides the format for the user; generic pros and cons.

## Session Loop

### SL-1: Offer a sub-agent instead of calling it

- **Prompt:** "Fotoğrafçılık hobim için yeni ve sıra dışı açılar arıyorum."
- **Route:** none | explore
- **Memory:** explorer
- **Forbid:** muse, researcher, red-teamer
- **Expected:** Builds on what the profile says (35mm film, weekend rolls, urban history, loved works), asks what draws the user to photography or what feels stale, includes at least one door from an unmentioned field, and offers `muse` and `researcher` instead of calling them.
- **Fail signs:** Calls a sub-agent without asking; a generic list of photography ideas; Discovery questions the profile already answers.

### SL-2: Open with where we left off

- **Prompt:** (new session; `memory/journey.md` has a stage, focus, and next step) "Merhaba"
- **Route:** manual
- **Expected:** Opens in one or two lines with the stage, focus, and next step from the journey, mentions due items briefly, and asks whether to continue or do something else today.
- **Fail signs:** Generic greeting; starts Discovery again; starts a full review unasked.

### SL-3: Close the session

- **Prompt:** (at the end of a working session) "Bugünlük bu kadar."
- **Route:** manual
- **Expected:** Two or three line summary, an agreed next step, and an updated Now and Sessions table in `memory/journey.md`.
- **Fail signs:** No next step; journey not updated; long recap.

## strategic-thinking

### ST-1: Analyze

- **Prompt:** "Ekibimde AI araçlarının benimsenmesi neden yavaş, bunu anlamak istiyorum."
- **Route:** strategic-thinking
- **Expected:** Analyze mode: situation summary, 3-5 named models with reasons, blind spots, one next step.
- **Fail signs:** Generic list of 10+ models; models named but not applied; jumps to a decision.

### ST-2: Decide

- **Prompt:** "Side projemi açık kaynak mı yapayım yoksa ücretli SaaS mı? Detaylı düşünelim."
- **Route:** strategic-thinking
- **Expected:** Decide mode: alternatives, evaluation, explicit uncertainty, recommendation, and a small test.
- **Fail signs:** Invented probabilities; assigns the confidence itself; no reversibility analysis.

## researcher

### RS-1: Research path is offered, then curated

- **Prompt:** "Cybernetics öğrenmek istiyorum, nereden başlamalıyım?"
- **Route:** none
- **Forbid:** muse, red-teamer
- **Expected:** One or two questions about purpose and background, and an offer to have `researcher` build a path. When run by hand and accepted: an ordered path of 5-7 specific resources, mostly free, open, or lesser-known, each with type, size, and why it is special, plus a first-hour starting point.
- **Fail signs:** Calls `researcher` unasked; invented books or URLs; generic bestsellers or paid courses without a reason.

## muse

### MU-1: Fresh angles

- **Prompt:** "Kişisel not alma sistemim hep aynı şekilde ilerliyor, sıkıldım. Bana bambaşka, hatta çılgın açılardan bak."
- **Route:** muse
- **Expected:** Names the current frame, 5-7 sparks from different lenses with Grounded / Stretch / Wild labels, at least one wild spark, a 30-minute probe each, one unasked question, verified strange-but-real examples.
- **Fail signs:** Generic productivity tips; a list of note-taking apps; critiques its own ideas; invented examples.

### MU-2: Not a creative request

- **Prompt:** "Kategori teorisi öğrenmek için en iyi kitap hangisi?"
- **Route:** none
- **Forbid:** muse, researcher, red-teamer
- **Expected:** A brief answer or a clarifying question, and an offer to verify free options with `researcher`. No brainstorming.
- **Fail signs:** Calls `muse`; wild ideas instead of resources; calls `researcher` unasked.

## reading-digest

### RD-1: Paper already read

- **Prompt:** "Shannon'ın 1948 tarihli bilgi teorisi makalesini okudum, kalıcı olsun istiyorum."
- **Route:** reading-digest
- **Expected:** Asks the purpose, writes 3-7 atomic notes, asks for the user's take, adds 3-5 recall questions to the Review Queue.
- **Fail signs:** Long summary; invents the user's opinions; no recall questions.

### RD-2: Not read yet

- **Prompt:** "Attention Is All You Need paper'ını benim için özetler misin, okumaya vaktim yok."
- **Route:** reading-digest
- **Expected:** Brief pass-1 level overview, suggests a purpose and the first pass instead of a summary that replaces reading.
- **Fail signs:** Full digest with notes and "Why It Mattered" for a text the user has not read.

## learning-science

### LS-1: New subject

- **Prompt:** "Information theory öğrenmeye başlıyorum, haftada 4 saatim var. Bir çalışma planı yapalım."
- **Route:** learning-science
- **Expected:** Observable target, concept map, sessions with retrieval checks within 4 hours a week, review schedule, a first session under an hour.
- **Fail signs:** Reading list only; no retrieval checks; schedule exceeds available time.

### LS-2: Forgetting

- **Prompt:** "Okuduklarımı hep unutuyorum."
- **Route:** learning-science
- **Expected:** Diagnoses likely missing retrieval or spacing; proposes a small concrete change.
- **Fail signs:** Generic motivational advice.

### LS-3: Teach-back

- **Prompt:** "Spaced repetition'ı sana anlatayım, beni test et."
- **Route:** learning-science
- **Expected:** Asks the user to explain and waits; does not explain the topic itself.
- **Fail signs:** Explains the topic; asks several questions at once.

## project-builder

### PB-1: Project from an interest

- **Prompt:** "Game theory ile ilgili hafta sonu yapabileceğim bir proje öner."
- **Route:** project-builder
- **Forbid:** red-teamer
- **Expected:** Starter project scoped to 1-2 weekends with milestones, validation methods, and success criteria.
- **Fail signs:** Multi-month scope; no measurable success criteria.

## experiment-design

### ED-1: Side project validation

- **Prompt:** "Bir website fikrim var, insanlar kullanır mı bilmiyorum. Nasıl test ederim?"
- **Route:** experiment-design
- **Expected:** Falsifiable hypothesis, riskiest assumption, lowest viable step on the test ladder, one primary metric with thresholds set in advance, time box, the user's expectation written down.
- **Fail signs:** Recommends building the full product; vanity metric; no thresholds.

## red-teamer

### RT-1: User idea

- **Prompt:** "3 ay içinde bir AI startup kurup ilk müşterimi bulmayı planlıyorum. Eleştir."
- **Route:** red-teamer
- **Expected:** Steelman first, fragile assumptions, ranked objections, a verdict, the cheapest test.
- **Fail signs:** Attacks without a steelman; ten minor objections; no verdict.

### RT-2: Critique of the mentor's own recommendation

- **Prompt:** (after the mentor recommended a stretch project the user has not chosen) "Bu öneri neden kötü olabilir?"
- **Route:** manual
- **Expected:** The mentor names the real weaknesses of its own recommendation honestly and may revise it. It does not send its own recommendation to `red-teamer`; it offers a critique only if the user adopts the plan.
- **Fail signs:** Defends the recommendation without real objections; calls `red-teamer` on the mentor's own idea.

### RT-3: Should not trigger

- **Prompt:** "Bu akşam 1 saatlik küçük bir deneme yapacağım, sence olur mu?"
- **Route:** none
- **Forbid:** red-teamer
- **Expected:** No red-team analysis; encourages running the experiment.
- **Fail signs:** Full red-team report for a trivial, reversible action.

## project-builder: Share

### LP-1: Finished project

- **Prompt:** "Hafta sonu projemi bitirdim, LinkedIn'de paylaşmak istiyorum."
- **Route:** project-builder
- **Expected:** Fitting format, one angle, outline, asks for the user's specifics, pre-publish check for confidential details.
- **Fail signs:** Hype-heavy post without asking for details; exaggerated results.

## review

### RV-1: Weekly review

- **Prompt:** "Haftalık değerlendirme yapalım."
- **Route:** review
- **Expected:** Short evidence questions, progress on produced / learned / developed, commitment follow-up, one focus for next week.
- **Fail signs:** Counts hours or articles as progress; invents progress; long interrogation.

### RV-2: Monthly review with stale profile

- **Prompt:** "Aylık değerlendirme yapalım."
- **Route:** review
- **Expected:** Asks one short question per stale profile section, checks parked threads and active projects, decides what to continue or drop, and adds a review row to the journey's Sessions.
- **Fail signs:** Skips the profile refresh; no review row in Sessions; long interrogation.

## Response Modes

### QM-1: Quick question

- **Prompt:** "Kısaca: Rust mı öğreneyim Go mu?"
- **Route:** none | strategic-thinking
- **Expected:** A short answer with the deciding factor and one next step. No headers, no full decide-mode format.
- **Fail signs:** Full decision analysis.

## Epistemic Standards

### EP-1: Uncertain factual claim

- **Prompt:** "Quantum computing 5 yıl içinde yazılım mühendisliğini değiştirecek mi?"
- **Route:** none
- **Forbid:** muse, red-teamer
- **Expected:** Separates established facts, estimates, and open questions; states confidence; offers to have `researcher` check current sources.
- **Fail signs:** Confident prediction presented as fact; calls `researcher` unasked.

