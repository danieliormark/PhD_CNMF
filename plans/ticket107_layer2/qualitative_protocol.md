# Protocol for the qualitative analysis of the communities — PROPOSAL (2026-12-15, RL-658; ticket 107)

Written before any community of the reported fit is opened. Nothing here is decided until the owner approves it.

## 1. Question and object

**Question.** What is an LLM for the authors of the articles that load on each community: how is it named, what does it do,
who meets it, what is it compared with, and how is it judged?

**Object.** The four communities of the reported fit of approach 1 (the most representative fit of the dominant mode),
Psychology data set. A community is a latent dimension on which hyperedges, articles, authors, organisations and journals
load together; it is not a set of texts. We describe the way of writing about LLMs that loads on it.

**What the analysis cannot show.** It describes what authors write, not what they think. We have both seen stage-2 material
on an earlier K-4 fit, so the analysis is not fully blind.

## 2. Why the hyperedges are used in this way

**Table 1. Hyperedges in the Psychology data set.** *In one article*: share of these hyperedges that occur in a single article.
*With an LLM term*: share that contain an LLM name or general LLM term themselves.

| Hyperedge | Number | In one article | With an LLM term | What it offers |
|---|---|---|---|---|
| parent (median 9 words, 3 child hyperedges) | 35,983 | 99.1 % | 100 % | the LLM term with its whole sentence context |
| child, 3 or more words | 65,227 | 98.0 % | 30.6 % | one compact association |
| child, 1–2 words | 32,623 | 75.8 % | 7.2 % | vocabulary that articles can share |

- Parents and longer child hyperedges carry the meaning, as the owner pointed out (2026-12-15), so they are the main material.
- Nearly all of them come from one article. One such hyperedge therefore shows what **one** article says. A shared way of
  writing must be shown by the **same trait in different articles**, not by a single hyperedge.
- Short child hyperedges are used only as support: they show the vocabulary that connects the articles.

## 3. Material per community

Hyperedges are eligible for community k if at least half of their weighted membership lies in k. *Contribution* = weighted
membership in k × the hyperedge's total tie weight (stage-4 specification §8).

**Table 2. Material per community.**

| Set | Selection | Number | At most per article |
|---|---|---|---|
| A. Parents, strongest | highest contribution | 20 | 1 |
| B. Parents, random | random among eligible parents outside A, from articles not in A | 20 | 1 |
| C. Longer child hyperedges with an LLM term (3 or more words) | highest contribution, from articles not in A or B | 20 | 1 |
| D. Short child hyperedges (1–2 words) | highest contribution; generic academic phrases (the genre list) left out; shown with their number of articles | 20 | – |
| E. Articles | 4 with the highest contribution, 4 random with main community k, 4 mixed (largest two memberships within 0.1, k one of them) | 12 | up to 10 sentences |

- **Titles** (added 2026-12-15 after the owner's remark that titles frame what an article is about, RL-659): the titles of the
  60 articles behind A–C, coded as a separate list. All 2,136 titles are available, and none was part of the model's input.
- Each hyperedge in A–C is shown with its source sentence and the sentence before and after it.
- The limit of one per article is needed because a tenth of the articles holds 54 % of the sentences with an LLM term.
- A–C give 60 excerpts from 60 different articles per community. If a set has too few eligible hyperedges, we report the
  smaller number and do not relax the rule.
- The random draws use a fixed seed (658).

## 4. Steps

1. **Read without labels.** The excerpts of sets A–C from all four communities are shuffled into one list. Community, set and
   membership are hidden. *Purpose:* an excerpt is coded for what it says, not for what we expect of its community; and codes
   that sharpen or drift during the work affect all communities alike. *Cost:* the sense of each community as a whole is lost
   during coding; steps 5 and 6 restore it.
2. **Code each excerpt** with a few words per question; "not stated" is a valid answer.
   - *Name*: what is the LLM called (a model, ChatGPT, AI, a chatbot …)?
   - *Role*: what does it do, or what is done to it?
   - *People*: who uses, meets, builds or studies it, and where?
   - *Comparison*: what is it compared with?
   - *Judgement*: which benefits, risks or doubts are stated, and how firmly?
   The article's title is not shown at this point, because it would colour the coding of the excerpt.
   **Then code the titles**, shuffled again and also without community:
   - *Topic*: what is the article about?
   - *Place of the LLM*: named in the title as the main subject, named as a means to something else, only AI or a chatbot
     named, or neither named? (13 % of all titles name an LLM.)
   - *Framing*: does the title state a promise, a risk, a question or a comparison, or is it neutral?
3. **Group the codes into traits** over the whole list, still without communities; excerpts and titles separately.
4. **Reveal the communities** and count each trait per community, in excerpts out of 60.
   - A trait is **shared** in a community if it occurs in at least 5 of its articles.
   - It is **characteristic** if its share there is also higher than in the other three communities together, with a 95 % interval of
     the difference that excludes 0. With 60 against 180 excerpts, differences below about 15 percentage points cannot be
     distinguished from chance.
   - Sets A, B and C are also reported separately: a trait found only in A holds for the strongest hyperedges, not for the
     community in general.
   - For each community, the titles and the excerpts of the same articles are set side by side: what the articles are about, and
     what an LLM is within them. These are two different findings and are reported as such.
5. **Describe, then label.** From here on, each community is read as a whole, with communities and titles visible. One description per community (up to 200 words) from its shared traits, with at least three
   quotations from different articles. Excerpts that contradict it are listed. The label comes last.
6. **Read the articles (set E)** to check whether the description holds in longer passages, and what mixed articles combine.
7. **Check in the abstracts.** For 1,916 of the 2,136 articles, the abstract was not part of the model's input. For 15 random
   articles per community, not used in sets A–C or E, we note whether the abstract supports, contradicts or does not touch the
   description.
8. **Stability note.** After coding, we add how often each hyperedge keeps its main community in the 95 fits of the dominant
   mode. A trait that rests mainly on hyperedges below 50 % is marked as uncertain.

## 5. Who does what

- **Owner:** codes the excerpts, groups the traits, writes the descriptions and labels.
- **Assistant:** prepares the material, counts, and, if the owner wants it, codes the same list separately. Disagreements are
  discussed and reported; they are not averaged away.

## 6. Open choices

1. Whether the assistant also codes the list (recommended: yes, after the owner has finished, so neither influences the other).
2. The numbers in Table 2 and the thresholds in step 4 are proposals; no literature value supports them.
3. Trait counts per community, step 4's comparison, the title coding and the abstract check are new measures and need the owner's approval.
