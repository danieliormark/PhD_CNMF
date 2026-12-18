# OpenAlex context: expected subfields per community, written before the comparison (RL-694)

Written 2026-12-18 **before** any OpenAlex topic or concept was counted per community. Basis: the step-4 trait profiles (RL-691) and
the title topics TT1–TT4 only. The only OpenAlex counts seen so far are over all 2,136 articles together (109 subfields; most frequent among
the three topics of each article: Social Psychology 1,191, Experimental and Cognitive Psychology 794, Artificial Intelligence 623, Applied
Psychology 540, Clinical Psychology 469). Primary field is Psychology for every article (how the data set was selected), so subfields, not
fields, are compared.

Owner approved (2026-12-18): "yes, approve measures 1–4 and fetch the author topics and make the check for concepts as well".

## Expectations

**Table 1. Expected subfields.** *Basis*: the step-4 results the expectation rests on (characteristic traits in bold; descriptive counts
otherwise). *Expected higher than in the other three communities*: OpenAlex subfields (names as in OpenAlex).

| Community | Basis (RL-691) | Expected higher than in the other three communities |
|---|---|---|
| 0 | **TT3** human cognition and language, and the LLM's own mind (13/20 titles); **P1** authors act; descriptively R6 performance evaluated, R2 research work, C1 compared with humans | Experimental and Cognitive Psychology; Language and Linguistics; Cognitive Neuroscience |
| 1 | **TT1** mental health care and support; **TT4** interaction with AI in everyday life, learning and robots; **R4** helps people directly; descriptively N3 LLMs in general | Clinical Psychology; Psychiatry and Mental health; Human-Computer Interaction; Health Informatics |
| 2 | **R4** helps people; **R5** social phenomenon; **P2** lay people meet it; **J3** errs or harms; descriptively N1 ChatGPT; titles spread over TT1, TT3, TT4 | Developmental and Educational Psychology; Education; Sociology and Political Science (weakest expectation: no characteristic title topic) |
| 3 | **TT2** detecting states and traits from text or speech (18/20 titles); descriptively N2 encoders, R1 component of a pipeline, C2 compared with other models | Artificial Intelligence; Computer Vision and Pattern Recognition; Signal Processing; Information Systems |

**Rule for the verdict** (measure 1, core articles; the same reading for core authors, measure 3): an expectation is *met* when the subfield's
95 % interval of the difference (community vs the other three) lies above 0; *in the expected direction* when the difference is positive but
the interval includes 0; *not met* otherwise. Subfields that stand out without being expected are reported as exploration, not as confirmation.
Concepts (OpenAlex's deprecated classification) are a robustness check: the same expectations, read on level-1 concepts with the nearest
names, without a separate rule.

**Nearest level-1 concepts** (added after the fetch, still before any count per community; chosen from the overall list of level-1 concepts with
score ≥ 0.3): c0 Cognitive psychology, Linguistics, Cognitive science, Neuroscience; c1 Clinical psychology, Psychiatry, Human–computer
interaction, Psychotherapist; c2 Developmental psychology, Medical education, Mathematics education, Pedagogy (no level-1 concept for
sociology: Sociology is level 0); c3 Artificial intelligence, Natural language processing, Speech recognition, Computer vision, Machine learning.
