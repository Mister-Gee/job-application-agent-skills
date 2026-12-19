# AI Writing Vocabulary Blacklist

Complete reference. When any of these appear in output, replace with the plain
alternative listed, or restructure the sentence to make it unnecessary.

---

## Tier 1 — Almost Never Justified (cut on sight)

| Banned word / phrase | Use instead |
|---|---|
| delve | look at, examine, dig into |
| utilize | use |
| commence | start, begin |
| facilitate | help, allow, enable |
| demonstrate | show |
| endeavor | try |
| leverage (verb) | use, apply |
| underscore | show, confirm, highlight |
| showcase | show |
| foster | build, grow, encourage |
| paramount | most important, critical (and only if it genuinely is) |
| commendable | good (or be specific about why) |
| meticulous | careful, thorough, exact |
| intricate | complex, detailed (be specific) |
| multifaceted | complex (then explain how) |
| tapestry | [delete — just describe the thing] |
| realm | area, field, world |
| beacon | model, example, guide |
| testament | proof, sign, evidence |
| noteworthy | worth noting (then say why) |
| pivotal | key, turning (then be specific) |
| transformative | [delete — say what changed and how] |
| groundbreaking | [delete — say what was new] |
| revolutionary | [delete — say what changed] |
| innovative | [delete — say what's new about it] |
| cutting-edge | [delete — say what's advanced about it] |
| holistic | complete, full, integrated |
| synergy | [delete — say how the parts work together] |
| seamless | smooth, easy (or be specific about what makes it so) |
| robust | strong, reliable (then say in what way) |
| empower | let, allow, help, give access to |
| unlock | access, open up, use |
| navigate (metaphorically) | deal with, handle, work through |
| landscape (metaphorically) | field, market, environment |
| ecosystem (metaphorically) | system, network, community |
| journey (metaphorically) | process, experience, path |
| deep dive | thorough look, full breakdown |

---

## Tier 2 — Heavily Overused (use with extreme caution)

| Banned word / phrase | Problem |
|---|---|
| crucial | usually means "important" — say why it's important |
| enhance | vague — say what improves and how |
| crucial | see above |
| significant | vague — give the number or scope |
| impactful | vague — say what the impact was |
| actionable | say what the action is |
| comprehensive | prove it, don't claim it |
| streamlined | say what was simplified and how |
| dynamic | almost always filler |
| proactive | just say what was done in advance |
| strategic | almost always filler — say the strategy |
| scalable | say what it scales to |
| sustainable | say what makes it sustainable |

---

## Tier 3 — Banned Sentence Structures & Phrases

These are phrases AI uses as scaffolding. They add no information. Cut them.

### Importance-flagging phrases
- "It is important to note that..."
- "It's worth noting that..."
- "It is essential to understand..."
- "It should be mentioned that..."
- "It is crucial to recognize..."
- "This point cannot be overstated..."
- "No discussion of X would be complete without..."
- "It is worth remembering that..."
- "One cannot ignore the fact that..."
- "Crucially," (as a sentence opener)

### Structure-narrating phrases
- "In this article, we will explore..."
- "In this piece, I will discuss..."
- "In conclusion..." / "To conclude..."
- "In summary..." / "To summarize..."
- "As we've seen throughout this article..."
- "Having established X, we can now turn to Y..."
- "Let's dive in." / "Let's explore."
- "This section will cover..."

### Fake-depth rhetorical structures
- "It's not about X, it's about Y." (negative parallelism)
- "Not just X, but Y." (negative parallelism)
- "It's not merely X — it's Y." (em dash variant)
- "From X to Y..." (false range)
- "Whether you're X or Y..." (false binary audience)
- "Innovative, transformative, and groundbreaking." (rule of three puffery)
- "X, Y, and Z." (habitual rule of three — mix it up)

### False-range openers
- "From intimate gatherings to global movements..."
- "From beginners to seasoned professionals..."
- "From small businesses to enterprise organizations..."
- "Whether you're just starting out or a veteran..."

### Editorial commentary that tells readers what to feel
- "This is a remarkable achievement..."
- "...highlighting its entry into the global community."
- "...illustrating lasting influence."
- "...cementing its place in history."
- "...marking a significant milestone."
- "...paving the way for..."
- "...ushering in a new era of..."

### Overly positive / motivational
- "In today's fast-paced world..."
- "In an increasingly connected world..."
- "In today's digital age..."
- "At the heart of..."
- "The power of X"
- "Harnessing the power of..."
- "Take your X to the next level"
- "Unlock your full potential"
- "Game-changer" / "paradigm shift"

---

## Model-Specific Tells

### ChatGPT (pre-2025)
- Heavy "delve" usage
- "Certainly!" / "Of course!" response openers
- Em dash overuse — specifically replacing commas and parentheses

### Claude
- Excessive hedging: "I'd note that," "It's worth considering," "One might argue"
- Longer paragraphs
- More Latinate vocabulary

### Gemini
- Frequent exclamation marks in informational content
- "Great question!" opener
- Shorter paragraphs, more list-heavy

---

## Safe Replacements Quick Reference

When you're tempted to use a banned word, ask: "What is the actual concrete thing
I'm trying to say?" Write that instead. If you can't answer the question, the sentence
isn't saying anything — cut it entirely.

The fix is almost always: **be specific**.

- "significant impact" → "cut load time from 4s to 0.8s"
- "various stakeholders" → "the three product managers who sign off"
- "challenges were encountered" → "the API rate-limited us at 100 req/sec"
- "unique experience" → "the sound of gravel under boots at 5am"
- "explore the possibilities" → "build the MVP or kill the idea"
