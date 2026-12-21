# Protocol for the qualitative analysis of the communities — APPROVED (owner 2026-12-15: "yes, I approve the protocol, prepare the two shuffled lists"; RL-664; ticket 107)

Written before any community of the reported fit is opened. Drafted in RL-658 to RL-663; the word PROPOSAL further down dates from then. Changes after the approval are marked with their RL number.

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

Changed in RL-662. Owner (2026-12-15): "titles as well as other hyperedges originate from those strongly associated to each
community. We need those closer to the 'centroid' of each latent space". The random set B is therefore dropped.

**Selection rule for community k**, the same for hyperedges and articles:
1. *Belongs mainly to k:* membership share in k of at least 0.5.
2. *Belongs there reliably:* k is its main community in at least 80 % of the other 94 fits of the dominant mode.
3. *Ranked by loading:* its value in column k of the factor matrix of its facet, highest first.

Membership share alone cannot rank: in each community thousands of parents and hundreds of articles have a share of 0.99 or more.
Loading separates them. Ranking by contribution (membership × tie weight, stage-4 specification §8) gives almost the same lists
(26–28 of 30 parents, 9–10 of 10 children, 18–20 of 20 articles in common).

**Table 2. Material per community.**

| Set | Selection | Number | At most per article |
|---|---|---|---|
| A. Parents | strongest, at least 6 words | 30 | 1 |
| C. Longer child hyperedges with an LLM term | strongest, at least 3 words | 10 | 1 |
| T. Titles | titles of the strongest articles | 20 | 1 |
| D. Short child hyperedges (1–2 words) | strongest; generic academic phrases (the genre list) left out; shown with their number of articles | 20 | – |
| E. Articles | 4 strongest, 4 random with main community k, 4 mixed (largest two memberships within 0.1, k one of them) | 12 | up to 10 sentences |

- **Titles** (added RL-659 after the owner's remark that titles frame what an article is about; changed RL-661, because the owner
  found 240 separate titles too many): titles now take a third of the 60 items per community, instead of forming a second list of
  240. They may belong to the same articles as the excerpts (in the test, 7–15 of the 20 per community do). All 2,136 titles are
  available, and none was part of the model's input.
- **At least 6 words for parents**, because the very strongest parents are short: without the limit the median length of the 30 strongest parents
  is 4–8 words, against 9–10 among all eligible ones. With the limit it is 9–10, and the parents still come from the top 1–2 %.
- **The strongest articles are those that write most about LLMs:** within a community, the rank correlation between an article's
  loading and its number of sentences with an LLM term is 0.87–0.95. The 20 strongest articles have a median of 58–112 such
  sentences, against 3–6 among all articles belonging mainly to the community.
- Children are drawn first, then parents from articles that contain none of the selected children, because children lose more
  when drawn second. A selected child is therefore never a member of a selected parent.
- **No repetition** (RL-663; owner 2026-12-15: longer child hyperedges should not "be members of (longer) parental hyperedges.
  otherwise we will lose information"). A parent that contains all words of a selected child is skipped and the next strongest
  taken (in the test 0–2 of 10 children were affected; median loading of the parents falls by at most 2 %). If one child contains
  all words of another, the longer one is kept. *Not done:* excluding children that belong to any longer parent, selected or not.
  All longer children with an LLM term belong to a parent, 92 % to one of 6 or more words; the median loading of the selected ones
  would fall to 26–37 %.
- A child hyperedge that occurs in several articles is shown in the sentence of its article with the highest loading in k.
- Each hyperedge in A and C is shown with its source sentence and the sentence before and after it.
- The limit of one per article is needed because a tenth of the articles holds 54 % of the sentences with an LLM term.
- Per community: 40 excerpts (A, C) from 40 different articles, and 20 titles. In total: 160 excerpts and 80 titles. If a set has
  too few eligible entities, we report the smaller number and do not relax the rule.
- **What the material stands for:** the most pronounced members of each community, not its average member. Findings are worded
  "the core of the community". Whether they hold more widely is checked with the random articles in E and the random abstracts
  in step 7.
- The random draws use a fixed seed (658).

## 4. Steps

1. **Read without labels.** The excerpts of sets A and C from all four communities are shuffled into one list. Community, set and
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
   **Excerpts and titles are counted separately:** only 13.5 % of all titles name an LLM, so most titles would be "not stated" on
   Role and Judgement, and a joint count would make every trait look rarer.
   **Then code the 80 titles**, shuffled and also without community:
   - *Topic*: what is the article about?
   - *Place of the LLM*: named in the title as the main subject, named as a means to something else, only AI or a chatbot
     named, or neither named? (13 % of all titles name an LLM.)
   - *Framing*: does the title state a promise, a risk, a question or a comparison, or is it neutral?
3. **Group the codes into traits** over the whole list, still without communities; excerpts and titles separately. Procedure: §4a.
4. **Reveal the communities** and count each trait per community: excerpts out of 40, titles out of 20.
   - A trait is **shared** in a community if it occurs in at least 5 of its articles (12.5 % of 40 excerpts, 25 % of 20 titles).
   - It is **characteristic** if its share there is also higher than in the other three communities together, with a 95 % interval of
     the difference that excludes 0. Half-width of that interval, for shares of 30–50 %: about 16–18 percentage points for
     excerpts (40 against 120) and 23–25 for titles (20 against 60). Smaller differences cannot be distinguished from chance.
   - Because both sides consist of the strongest members, differences between communities will look larger than among all
     hyperedges. The interval is a guide to size, not an inference to the whole data set.
   - Sets A and C are also reported separately.
   - For each community, title traits and excerpt traits are reported side by side: what the articles are about, and what an LLM is
     within them. Where title and excerpt come from the same article, they are also compared directly.
5. **Describe, then label.** From here on, each community is read as a whole, with communities and titles visible. One description per community (up to 200 words) from its shared traits, with at least three
   quotations from different articles. Excerpts that contradict it are listed. The label comes last.
6. **Read the articles (set E)** to check whether the description holds in longer passages, what mixed articles combine, and
   whether title and text of one article frame the LLM alike.
7. **Check in the abstracts.** For 1,916 of the 2,136 articles, the abstract was not part of the model's input. For 15 random
   articles per community, not used in sets A, C, T or E, we note whether the abstract supports, contradicts or does not touch the
   description.
8. **Stability.** Now part of the selection rule (§3, condition 2), so no separate step is needed for sets A, C, D and T.

## 4a. How the codes are grouped into traits (step 3; added 2026-12-15, RL-660, PROPOSAL)

- **Code:** a short note on one excerpt for one question ("scores essays").
- **Trait:** a defined statement that covers several codes given to the same question ("the LLM judges what people produce").
- **Perception:** the combination of traits found in one community. It is described only after the communities are revealed.

1. **One question at a time.** Role codes are grouped only with role codes, and so on. *Name* and *Place of the LLM* need
   little grouping, because their answers are already categories.
2. **Compare each code with the groups made so far.** It joins a group or starts a new one. Test: *if one code replaced the
   other, would the LLM still be the same kind of thing to the authors?* Yes: same group. No: different groups.
3. **Word each trait as a statement, not as a topic.** "Accuracy" would join "is accurate" and "is inaccurate", which are
   opposite judgements. Opposites are always separate traits. (Titles: *Topic* is the exception, it records topics.)
4. **Leave out what another question records.** "Scores essays" and "rates therapists' answers" are one role in two settings;
   the setting is kept under *People*.
5. **Write a card per trait:** name, definition, include, exclude, one example excerpt.
6. **Check the size.** Aim: 2–4 traits per question, 10–15 for the excerpts in total. A trait found in fewer than 5 articles of the
   whole list cannot be shared in any community (step 4); it is merged if the test in 2 allows it, otherwise listed as rare. A
   trait covering more than half of the excerpts is checked for a missed distinction, but not split automatically.
7. **Return to the excerpts.** All 160 excerpts, and then the 80 titles, are gone through again with their cards, and each trait is marked present or absent from
   the excerpt, not from the code. An excerpt can have several traits of one question, or none ("not stated").
8. **Second coder, then freeze.** The assistant marks the same excerpts with the cards, without seeing the owner's marks or the
   communities. Agreement is reported as it was before discussion. Where a disagreement shows an unclear card, the owner
   rewrites the card and re-marks that trait. Then the cards and marks are frozen, and the communities are revealed.

**Literature.** Codes taken from the text, sorted into categories by how they relate, then defined and given examples: conventional
content analysis (Hsieh & Shannon 2005, who cite Morse & Field 1995 for ideally 10–15 clusters). Comparing each new piece with those
already in a category: constant comparison (Glaser 1965). Cards with inclusion and exclusion rules: MacQueen et al. 1998 (known to
us from its abstract and a reader's notes; full text to be read before citing). Statement, not topic: Braun & Clarke (2021)
distinguish patterns of shared meaning from topic summaries. They also reject agreement between coders as a quality measure *for
reflexive thematic analysis*; ours is not reflexive thematic analysis and should not be called that.

**Limits.**
- With 15 traits and 4 communities there are 60 comparisons. If no community differed, about 1–2 would still be called
  characteristic by chance (2.5 % each, since only higher shares count). Number of comparisons reported beside the result.
- The 95 % interval assumes random draws, and no set is random any more (RL-662). It is a guide to the size of a difference, not
  an inference to all articles.
- Grouping by question separates things said together in one excerpt. Step 5 brings them back.
- The second coder is itself an LLM, coding texts about LLMs, and has seen stage-2 material. Agreement with it shows that the
  cards can be applied by someone else; it does not replace a second human coder.

## 5. Who does what

- **Owner:** codes the excerpts, groups the traits, writes the descriptions and labels.
- **Assistant:** prepares the material, counts, and, if the owner wants it, applies the owner's trait cards to the same list
  (§4a, 8). Changed in RL-660: not a separate free coding, because agreement can only be calculated on the same traits.
  Disagreements are discussed and reported; they are not averaged away.

## 6. Open choices

1. Whether the assistant is second coder (recommended: yes, with the owner's cards, before the communities are revealed).
2. The numbers in Table 2 and the thresholds in steps 4 and 4a are proposals; no literature value supports them, except the
   10–15 categories.
3. Optional addition without coding (RL-661): the share of titles that name an LLM, per community, over all 2,136 titles weighted by
   article membership. It would make up for the small number of coded titles on this one point. New measure, needs approval.
4. Trait counts per community, step 4's comparison, the title coding, the abstract check, and the agreement between coders
   (percentage of excerpts marked alike, and Cohen's kappa, per trait) are new measures and need the owner's approval.

## 7. Lists and forms (RL-664)

- Lists drawn by `fullscale_pipeline/m1/fit/qualitative_lists_rl664.py` (deterministic; order shuffled with seed 658). Key with the
  communities on RDS only: `m1_fits/stage4/_analysis/qualitative_key_rl664/KEY_do_not_open.json`. Not to be opened before the traits are frozen.
- Forms made by `fit/qualitative_forms_rl664.py` in this folder (moved from `plans/ticket107_layer2/qualitative/` in RL-666): excerpts as cards, titles and traits as
  tables, each with a made-up example on top. **Interface DECIDED** (owner 2026-12-15: "Looks good. I would also add a made up
  example at the top of each files"; RL-665).
- **Clarification of step 2** (part of the same approval): coded is what the *sentence* says about the LLM that appears in the hyperedge; the sentences
  before and after serve only for understanding.
- **Trial first** (part of the same approval): E001–E010 are coded, then the questions are reviewed before the rest is coded.
- **After the trial** (owner 2026-12-15: "yes, I agree, add the three suggestions to the guidelines"; RL-668): (1) information from the sentence
  before or after may be coded if it is about the same LLM use, marked `(before)` or `(after)`; traits are counted with and without it;
  (2) *People* has two parts, `users:` and `applied to:`; (3) the role is described with a verb.
