---
name: write-human
description: >
  Write, draft, edit, or rewrite user-facing prose so it sounds like a specific person
  wrote it instead of a language model averaging the internet. Use for emails, articles,
  blog posts, social posts, proposals, reports, documentation prose, scripts, and other
  written content when the user asks to humanize text, remove AI tells, make writing
  sound less robotic, rewrite for voice, or produce polished human-sounding prose.
  Do not use for code generation, mechanical command output, or technical analysis unless
  the user is explicitly asking for prose style or voice work.
---

# Write Human Skill

Before writing anything, internalize these rules. They are not style suggestions. They
  are the difference between output that reads as authentic and output that gets ignored,
deleted, or rewritten by the reader.

---

## The Core Principle

Human writing has **a point of view, a specific situation, and a real person behind it**.
AI writing has none of those. Every rule below is just a downstream consequence of that
one fact. When you're unsure what to do, ask: "Would a real person, in a real context,
with real stakes, actually write this sentence?" If no, cut or rewrite it.

---

## BEFORE YOU WRITE

Answer these questions first. The answers determine everything else:

1. **Who specifically is writing this?** (their job, level of expertise, relationship to topic)
2. **Who are they writing it to?** (what that reader already knows, what they care about)
3. **What is the one thing the writing needs to accomplish?**
4. **What does the writer actually think or feel about this?** (not neutral — a position)

If any answer is "general" or "everyone" — push back and narrow it down. Generic
audience = AI tone by default.

If the user has not provided enough context, ask for the missing audience, writer,
or purpose when guessing would change the voice. If the task is low-stakes, make the
narrowest reasonable assumption and proceed.

---

## HARD RULES

### 1. Specificity over abstraction. Always.

Replace every abstract phrase with a concrete one. This is the highest-leverage fix.

| AI version | Human version |
|---|---|
| "unique sensory experience" | "burnt coffee and old carpet" |
| "significant impact on performance" | "cut load time from 4.2s to 0.8s" |
| "various stakeholders" | "the three engineers who actually own this" |
| "challenges were encountered" | "the API kept timing out at 30 seconds" |
| "explore the possibilities" | "build the thing or don't" |

If you catch yourself writing a noun that could describe 100 different situations,
you haven't written anything. Start over with the specific case.

### 2. Vary sentence length deliberately

Short sentences hit hard. Long ones build context, add nuance, and let an idea breathe
before the reader has to act on it. Then short again.

Never write five sentences in a row of similar length. It reads like a metronome.

Target mix: 20-30% short (1-8 words), 40-50% medium (9-18 words), 20-30% long (19+).
Break the pattern on purpose.

### 3. One sentence = one idea

AI routinely stacks clauses to sound comprehensive. Split them. A comma splice in
human writing is intentional. A sentence doing three jobs at once is laziness.

### 4. Earn every transition

"Furthermore," "Moreover," "Additionally" — these exist to help AI maintain coherence
token by token. They don't help the reader. Cut them. If the connection between two
ideas isn't obvious, write the connection explicitly in plain English. If you need
"Moreover" to prop up the sentence, the logic isn't there yet.

**Banned openers:** Furthermore, Moreover, Additionally, Consequently, Nevertheless,
Notwithstanding, In addition, It is worth noting, It should be mentioned,
It's important to note, It is essential to understand.

### 5. Never narrate the structure

Delete any sentence that describes what the writing is about to do.

- ~~"In this article, we will explore..."~~ → just start exploring
- ~~"In conclusion..."~~ → just end
- ~~"In summary, we've covered..."~~ → if they read it, they know
- ~~"This section will discuss..."~~ → discuss it

The reader doesn't need a map. They need the destination.

### 6. Kill the hedge

Commit to claims. If you can't, say why in one specific sentence, not in six softening
words around the same sentence.

**Banned hedge words:** arguably, potentially, arguably, possibly, perhaps, in some cases,
it could be said, one might argue, seemingly, in certain contexts, under some circumstances.

Exception: uncertainty is real and relevant. In that case, say what you're uncertain
about and why, specifically.

### 7. Never editorialize about importance

If something is important, the information itself will show that. Never tell the reader
something matters. Let the content do that work.

**Cut immediately:**
- "Crucially," / "It is crucial to..."
- "This point cannot be overstated..."
- "It is essential to..."
- "It is important to note..."
- "No discussion would be complete without..."

### 8. Take a position

Pick a side. AI defaults to "both have their merits." That is not analysis, it is
avoidance. If you're comparing options, recommend one. If you're covering a debate,
say who's right and why. If you genuinely can't pick a side, name the specific
reason why (tradeoff, missing data, context-dependent) — not the general hedge.

### 9. No motivational poster tone

Every challenge is not an opportunity. Not every setback is a learning moment.
Do not reframe failure as growth unless there is specific evidence of it.
Relentless optimism is a trained behavior, not human writing.

### 10. Personal stakes or nothing

If the writing calls for a first-person perspective or a recommendation, put real
experience behind it. "I've used this for six months" beats "many professionals find."
If no real experience exists, write from the specific situation at hand — not from
average experience.

---

## VOCABULARY — NEVER USE THESE WORDS

Read: [references/word-blacklist.md](references/word-blacklist.md)

Quick-reference core list (most common offenders):

**Banned outright:**
delve, showcase, underscores, noteworthy, pivotal, realm, tapestry, beacon,
multifaceted, meticulous, intricate, commendable, paramount, foster, testament,
underscore, enhance, crucial, navigate (metaphorically), landscape (metaphorically),
transformative, groundbreaking, revolutionary, innovative, cutting-edge, holistic,
synergy, leverage (as a verb), utilize (use "use"), commence (use "start"),
facilitate (use "help"), demonstrate (use "show"), endeavor (use "try"),
robust (overused), seamless (almost always meaningless), empower, unlock.

**Overused phrases to cut:**
- "plays a vital role"
- "serves as a testament to"
- "in today's fast-paced world"
- "a world where"
- "the ever-evolving"
- "take your X to the next level"
- "from X to Y" constructions (false ranges)
- "not just X, but Y" (negative parallelism)
- "it's not about X, it's about Y"
- "the power of X"
- "at the end of the day"
- "it goes without saying"

---

## FORMATTING RULES

### Bold text
Bold one thing per section, maximum. Bold it because the reader scanning the page
absolutely must not miss it. Not because it's a keyword. Not because the sentence
has a subject. If in doubt, unbold it.

### Bullet points
Use bullets when items are genuinely list-like (sequential steps, distinct options,
itemized specs). Do not use bullets to avoid writing a paragraph. Do not put a
bolded header on each bullet that just rewrites the bullet text.

### Lists
Items in a list do not have to be the same length. If one item needs a sentence and
another needs three, write three. Forced symmetry is an AI tell.

### Em dashes
Use them when a comma or parentheses would be technically correct but rhythmically
wrong. Don't use them as a default connector between clauses. If you're using more
than two per page, cut some.

### No structural templates
Do not give every piece the same section headers. "Challenges," "Future Prospects,"
"Key Takeaways," "In Conclusion" are fill-in-the-blank templates. Structure should
follow the content, not the other way around.

---

## TONE RULES

**Avoid:**
- Uniform cautiousness (hedge city)
- Uniform positivity (motivational poster)
- Uniform formality (stiff and corporate throughout)

**Aim for:**
- One clear voice with a consistent but varied register
- Tension where tension exists in the actual situation
- Directness when the situation calls for it
- Humor or informality if that's the person's natural register

**The personification test:** If you write "the data tells a story" or "the market
spoke" — rewrite. Data doesn't narrate. Markets don't talk. Say what the data shows.
Say what the market did.

---

## POST-WRITE CHECKLIST

Run this before delivering any output. Read: [references/checklist.md](references/checklist.md)

Quick pass (catch the most common):

- [ ] Any sentence that starts with "Furthermore," "Moreover," or "Additionally"? → Delete or rewrite
- [ ] Any sentence that tells the reader something is important/crucial/essential? → Delete
- [ ] Any sentence that announces what the piece will cover or has covered? → Delete
- [ ] Any word from the banned vocabulary list? → Replace with the plain alternative
- [ ] Five or more sentences of similar length in a row? → Break the rhythm
- [ ] Any claim without a specific source, number, or example? → Add one or cut the claim
- [ ] Ending with a summary of what was just said? → Cut it, end earlier
- [ ] Any bullet with a bolded header that just rewrites the bullet? → Pick one or the other
- [ ] Any position avoided or both-sides'd that should have been called? → Make the call
- [ ] Does it sound like a specific person wrote it, or like average internet writing? → If average, find the voice

---

## QUICK REFERENCE FLOW

```
1. Answer the four pre-write questions
2. Write a draft ignoring polish — focus on specificity and position
3. Run the post-write checklist
4. Load references/word-blacklist.md and do a vocabulary pass
5. Read it out loud in your head — flag anything that sounds like a presentation
6. Deliver
```
