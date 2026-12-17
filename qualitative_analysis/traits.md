# Traits — one row per trait

Fill in after all codes are written (protocol §4a). Excerpts and titles separately. Aim: 10–15 traits for the excerpts.

**Rules**
- Join two codes if replacing one by the other would leave the LLM the same kind of thing to the authors.
- Word a trait as a statement, not as a topic. Opposites are separate traits. (Exception: the title question *Topic*.)
- *ID*: first letter of the question and a number: N (Name), R (Role), P (People), C (Comparison), J (Judgement); titles TT (Topic), TF (Framing).

## Examples (made up, not part of the data)

| ID | Name | Definition | Include | Exclude | Example (ID) |
|---|---|---|---|---|---|
| example R | The LLM judges what people produce | It scores, rates or classifies something made or said by people | scoring essays; rating answers | people rating the LLM's output; the LLM taking a test itself | "ChatGPT scored the students' essays" |
| example J | The LLM misses what is meant | It is said to overlook meaning that is not stated literally | overlooks irony; misreads a metaphor | factual errors | "it overlooked irony in some texts" |
| example TT | School assessment (a topic, so not a statement) | The article is about grading or testing pupils | essay scoring; exams | teaching without assessment | "Can ChatGPT Replace the Teacher? …" |

## Traits of the excerpts

*Drafted by the assistant on the owner's request (2026-12-17, RL-677: "it is better to delegate you … their grouping together maybe even to
traits"), to be reviewed by the owner. Grouped by meaning, not by the label in the code: "positive", "optimistic" and "opportunistic" were used
differently across the files, so a judgement goes to J1 or J2 by what it says (shown vs expected), not by its label. Approximate size: number of
cards whose codes fit the trait (my reading of the codes; the real marking is done later from the excerpts, step 7).*

| ID | Name | Definition | Include | Exclude | Example (excerpt ID) |
|---|---|---|---|---|---|
| N1 | A named generative model or product | The LLM is named as a product or model that generates text or other content | ChatGPT, GPT-2/3/4/5, Claude, Gemini, Llama, Gemma, MidJourney, "generative AI" (≈ 54 cards) | BERT-type encoders (N2); "LLM" without a name (N3) | E016 ChatGPT |
| N2 | A named encoder or other language-model architecture | The model named is a BERT-type encoder, a transformer or another non-generative language model | BERT and variants, RoBERTa, DeBERTa, XLM-R, HuBERT, Wav2Vec2, RNN or quantum language models, BERTopic (≈ 39) | generative products (N1) | E040 BERT-large embeddings |
| N3 | LLMs in general | The LLM is referred to only generically | "LLM(s)", "language model(s)", "LLM-based chatbot" without a product name (≈ 65) | any model named by name | E039 "LLMs" |
| R1 | The LLM is a component of the authors' computational model | It is built into, trained, fine-tuned or used as a part of a model or pipeline: encoding, embeddings, features, classification | being fine-tuned; generating embeddings; base for a network; part of a larger pipeline (≈ 45) | a ready LLM doing a task a person would do (R2) | E087 "being a base for a network"; note "research tool in a more complex pipeline" |
| R2 | The LLM does research work in place of a person | It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents | labelling; coding reports by criteria; scoring essays; generating items; simulating clients (≈ 30) | being trained or built into a model (R1); its performance being the point of the study (R3) | E058 "being prompted, coding reports by criteria" |
| R3 | The LLM's abilities or behaviour are the object of study | What the LLM can do, how it behaves, or what it outputs is tested or described | understanding humor; emulating personality; answering vignette questions; outperforming humans; running a shop (≈ 22) | using its output as data (R2) | E028 "understanding jokes and humor" |
| R4 | The LLM helps people directly | It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning | interlocutor; emotional support; preparing for therapy; feedback in learning (≈ 45) | people only being studied as users of it in society (R5) | E041 "being a conversation partner comforting the users" |
| R5 | The LLM is a social phenomenon | Its spread, use in society, effects or regulation are discussed | used by ordinary people; banned by journals; regulated; released; gaining popularity; students delegating assignments (≈ 14) | a specific helping function (R4) | E078 "being banned to generate text … in manuscripts" |
| P1 | Researchers use or study it | The people named are the article's authors or other researchers | authors; scientists; future researchers (≈ 47) | participants of a study (P2) | E061 "authors of article" |
| P2 | Lay people meet it | People outside research or professional roles use it or are its object | users; participants; patients; students; clients (≈ 45) | clinicians, experts, coders (P3) | E115 "user-patient" |
| P3 | Professionals are involved | Clinicians, therapists, experts, human coders or raters, teachers use it, work beside it or are its yardstick | psychiatrists; expert clinicians; human coders; human raters (≈ 15) | researchers as authors (P1) | E034 "human experts" |
| C1 | Compared with humans | Its output or performance is set against people's | human experts; therapists; participants; human coders (≈ 25) | other models (C2) | E093 "humans vs LLM: … norms they produced" |
| C2 | Compared with other models or benchmarks | It is set against other computational models, earlier versions or benchmark scores | BERT vs RoBERTa; SOTA benchmarks; earlier models (≈ 40) | non-computational practice (C3) | E037 "SOTA benchmarks" |
| C3 | Compared with established practice | It is set against existing non-LLM practice or services | traditional rating scales; rule-based scripts; existing clinical services; Google; iCBT; usual therapy (≈ 10) | other models (C2) | E017 "existing services and traditional clinical settings" |
| J1 | The LLM is shown to perform well | Its performance or helpfulness is stated as found: accurate, effective, outperforming, helpful | high accuracy; as accurate as clinicians; outperforms benchmarks; perceived as helpful (≈ 37) | only expected or potential benefit (J2) | E009 "almost as accurate as clinicians' assessment" |
| J2 | The LLM is promising | A benefit is expected, or the LLM is a developing area with potential | potential to improve engagement; expected to be more useful; developing area of research; positive expectations (≈ 12) | benefits stated as found (J1) | E094 "expected to be more useful … than earlier tools" |
| J3 | The LLM errs, is limited or does harm | A failure, limitation, bias or risk of the LLM is stated | hallucinates; biased; inconsistent; misclassifies; cold and unempathetic; poses risks of harm; poor job (≈ 26) | needing people to control it (J4) | E138 "grading was inconsistent" |
| J4 | The LLM needs human control | It works only when people set it up, check it or regulate it | requires prompting or fine-tuning; outputs to be checked by humans; should be combined with humans; regulation needed (≈ 18) | a failure itself (J3) | E020 "outputs should be triangulated with theory and human supervision" |
| J5 | The verdict is mixed or open | The text itself calls the verdict uncertain or conditional, or calls for more research (if a success and a failure are both stated, mark J1 and J3, not J5; RL-679) | good on some tasks, not on others; may perform otherwise in other settings; more research needed (≈ 11) | a clear positive (J1) or negative (J3) | E109 "can do some tasks but are not good for other tasks" |

**Not stated** is not a trait: People 64, Comparison 80, Judgement 53 cards have `-`. E099 is not about an LLM (owner's note): no trait.

## Traits of the titles

*Place and Framing are already categories (coded by the agents, RL-674): their six and four values are the traits (TF = Framing, TP = Place).
Topic is grouped into four topic traits (a topic, not a statement, as allowed for titles). Sizes from the 80 titles.*

| ID | Name | Definition | Include | Exclude | Example (title ID) |
|---|---|---|---|---|---|
| TP1–TP4 | Place: subject / means / AI / none | as coded (31 / 21 / 14 / 14 titles) | | | T37 subject, T18 means, T40 AI, T12 none |
| TF1–TF6 | Framing: capacity / neutral / promise / comparison / risk / question | as coded (46 / 19 / 16 / 11 / 8 / 5) | | | T34 capacity, T73 risk |
| TT1 | Mental health care and support | The article is about treating, counselling or supporting people | chatbots for therapy or counselling; crisis handling; depression intervention; policy for AI therapy (≈ 20) | detecting a condition without care (TT2) | T14 "LLM-based chatbots … for mental health counseling" |
| TT2 | Detecting states and traits from text or speech | The article is about recognising mental states, disorders, emotions or personality from data | depression or suicide detection; stress; emotion recognition; personality inference; body image (≈ 25) | treatment (TT1); human cognition (TT3) | T12 "depression detection on social media" |
| TT3 | Human cognition and language, and the LLM's own mind | The article is about how people (or LLMs) think, perceive, feel or use language | reading and surprisal; concepts; theory of mind; humor; creativity; word norms; AI mentality (≈ 22) | applied detection (TT2) | T26 "grounding … features of human concepts" |
| TT4 | Interaction with AI in everyday life, learning and robots | The article is about people using AI in education, work, exercise, driving or with robots | design education; reliance in decision-making; companion robots; physical activity; driver monitoring (≈ 13) | care (TT1) | T40 "generative-AI reliance" |
