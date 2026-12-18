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
| R1 | The LLM is a component of a larger pipeline, model or research process | It is built into, trained, fine-tuned or used as a part of a pipeline, model or research process (owner, RL-686: "when it is not clear I do not tick it"); an excerpt that only reports its results is R6 alone | being fine-tuned; generating embeddings; base for a network; part of a larger pipeline | results only (R6); unclear role | E087 "being a base for a network" |
| R2 | The LLM does research work in place of a person | It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents | labelling; coding reports by criteria; scoring essays; generating items; simulating clients (≈ 30) | being trained or built into a model (R1); its performance being the point of the study (R3) | E058 "being prompted, coding reports by criteria" |
| R3 | The LLM's own abilities or behaviour are the object of study | Its own abilities, behaviour or inner workings are studied: what it can do, how it reasons, what biases it shows, what it attends to; may be ticked with R6 (RL-686) | understanding humor; emulating personality; theory of mind; stereotyped drawings; attention to word categories | a description without study (R7); using its output as data (R2) | E028 "understanding jokes and humor"; E084 reading emotions vs human crowds |
| R4 | The LLM helps people directly | It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning | interlocutor; emotional support; preparing for therapy; feedback in learning (≈ 45) | people only being studied as users of it in society (R5) | E041 "being a conversation partner comforting the users" |
| R5 | The LLM is a social phenomenon | Its spread, use in society, effects or regulation are discussed | used by ordinary people; banned by journals; regulated; released; gaining popularity; students delegating assignments (≈ 14) | a specific helping function (R4) | E078 "being banned to generate text … in manuscripts" |
| R6 | The LLM's performance in a task is evaluated (new, RL-683) | How well it does a job or task (classifying, scoring, assisting, recognising jokes, being creative) is measured or reported; usually ticked with R1, R2 or R4, and may be ticked with R3 (owner, RL-686: R3 and R6 are often evaluated together in a task) | recall or F1 of a classifier; accuracy against coders; effect of a chatbot on users; jokes understood | a description without measurement (R7) | E129 recall rises with in-context examples; E088 classification above .80 |
| R7 | The LLM is described as a technology (new, RL-686) | What the model is or can do is described, without being studied: architecture, input types, training, features | how BERT is pre-trained; text-to-text vs text-to-image; a model's layers and parameters | its abilities studied (R3); its performance measured (R6) | E064 ChatGPT and MidJourney input types; E119 BERT encoder |
| P1 | The authors act | The article's own authors appear as agents: "we", "I" (owner, RL-686: "we but not our - the latter refers to object (e.g. our research) not to agency (we decided)") | we prompted; we compare; I selected | "our dataset", "our study"; cited teams and other scientists (P4) | E058 "We prompted GPT-4" |
| P2 | Lay people meet it | People who use or meet the LLM, or whose data it works on: users, participants, patients, students, clients, and participants or raters whose expertise is not stated (RL-686) | users; study participants; patients; students | generic "humans" or "people" as a contrast (P4); clinicians, experts, coders stated as such (P3) | E115 "user-patient" |
| P3 | Professionals are involved | Clinicians, therapists, experts, human coders or raters, teachers use it, work beside it or are its yardstick | psychiatrists; expert clinicians; human coders; human raters (≈ 15) | researchers as authors (P1) | E034 "human experts" |
| P4 | Collective entities (new, RL-686; owner's proposal) | Groups or people in general rather than specific persons | the research field ("a growing body of work", "studies have shown"), cited teams, other scientists; governments, regulators, journals, companies, professional bodies; generic "humans" or "people" as a contrast | the authors (P1); specific participants (P2) | E080 "a growing body of work" |
| C1 | Compared with humans | Its output or performance is set against people's | human experts; therapists; participants; human coders (≈ 25) | other models (C2) | E093 "humans vs LLM: … norms they produced" |
| C2 | Compared with other models or benchmarks | It is set against another named computational model, version or benchmark (clarified RL-683: a performance score alone is R6, not C2) | BERT vs RoBERTa; SOTA benchmarks; earlier models | a score with nothing named to compare (R6); non-computational practice (C3) | E037 "SOTA benchmarks" |
| C3 | Compared with established practice | It is set against named non-LLM methods, tools or services (narrowed RL-683) | rating scales; rule-based scripts; usual therapy; projective tests; iCBT; a search engine | the same task or people simply without the LLM (C4); other models (C2) | E017 "existing services and traditional clinical settings" |
| C4 | Compared with no LLM (new, RL-683) | The same people or task with vs without the LLM | a no-LLM condition; before vs after adoption; students with vs without AI; independent decisions vs with ChatGPT support | named established practice (C3) | E046 students with vs without AI; E091 ChatGPT support vs independent decisions |
| J1 | The LLM is shown to perform well | Its performance or helpfulness is stated as found: accurate, effective, outperforming, helpful | high accuracy; as accurate as clinicians; outperforms benchmarks; perceived as helpful (≈ 37) | only expected or potential benefit (J2) | E009 "almost as accurate as clinicians' assessment" |
| J2 | The LLM is promising | A benefit is expected, or the LLM is a developing area with potential | potential to improve engagement; expected to be more useful; developing area of research; positive expectations (≈ 12) | benefits stated as found (J1) | E094 "expected to be more useful … than earlier tools" |
| J3 | The LLM errs, is limited or does harm | A failure, limitation, bias or risk of the LLM is stated; a non-significant result alone is not J3 (RL-686) | hallucinates; biased; inconsistent; misclassifies; cold and unempathetic; poses risks of harm; poor job | needing people to control it (J4); a mixed verdict stated in one statement (J7) | E138 "grading was inconsistent" |
| J4 | The LLM needs human oversight | The text argues that people must check, supervise, regulate or stay responsible for it: a verdict (narrowed RL-683) | outputs to be checked by humans; caution advised; regulation needed; humans select and refine outputs | a method that merely includes prompting or fine-tuning (J6); a failure itself (J3) | E020 "outputs should be triangulated with theory and human supervision" |
| J5 | The verdict is open | The text calls the verdict uncertain or not yet known, or says research is needed (narrowed RL-683) | may perform otherwise in other settings; future work is needed; open question | benefits weighed against limits (J7) | E099 "Future work is needed" |
| J6a | People adapt the model (split RL-687; a description, not a verdict) | People shape the model so that it works: prompting, fine-tuning, added layers, in-context examples, retrieval, training settings | prompt templates; fine-tuning with a regression head; in-context demonstrations; RAG | building it into a system (J6b); arguing that people must control it (J4) | E024 prompt templates; E111 regression head for fine-tuning |
| J6b | People build it into a system (split RL-687; a description, not a verdict) | People build the model into a larger system: API back end, combined backbones or modules, toolkits, architecture design | GPT-4 API back end; WavLM + RoBERTa backbones; LLM inside a robot dialogue system | adapting the model itself (J6a) | E125 GPT-4 API back end; E133 two backbones |
| J7 | The verdict is mixed (new, RL-683) | The text weighs benefits against limits; tick J7 alone, adding J1 or J3 only if a specific success or failure is stated separately (RL-686) | opportunities and challenges; outperforms most people but cannot match crowds; good on some tasks, not on others | a clear positive (J1) or negative (J3) only | E109 "can do some tasks but are not good for other tasks"; E136 |

*Round 2 (owner 2026-12-18, RL-683: "yes, I approve the new traits and changed cards"): P1 narrowed (approved RL-682); new R6, C4, J6, J7;
R3, C3, J4, J5 narrowed; P2, C2 clarified. Sizes (≈) of changed and new traits are from the round-1 drafting and will be replaced by the round-2 marks.*

*Round 3 cards (owner 2026-12-18, RL-686): P4 and R7 new; P1 = "we"/"I" (not "our"); P2 = people who use or meet it or whose data it works on, generic humans to P4; R1 only when clearly part of a pipeline, model or research process; R3 and R6 may co-occur; J6 widened to building it in, then split into J6a (adapt the model) and J6b (build it into a system) (owner 2026-12-18, RL-687: "yes, split J6 and prepare round 3"); J7 alone for a mixed verdict; a non-significant result is not J3.*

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
