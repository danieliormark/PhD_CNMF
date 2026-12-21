# Trait marking, round 3 (final) — 20 new excerpts, final cards (RL-687)

**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`
between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly
the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts
are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.

**Unsure?** Tick every trait you hesitate between and add a note after the line (`/ note: ...`), as in round 1: several ticks with a note
mean "one of these"; several ticks without a note mean all apply. `x` or `1` both count as a tick.

*Sample: 20 of the 100 excerpts you did not mark in rounds 1–2, drawn at random (seed 686, `marking_sample_round3.json`). Name and titles are
not marked. Cards changed after round 2 (RL-686/687): R1, R3, R6, P1, P2, J3, J7; new: R7, P4, J6a, J6b (marked NEW). After this round the
cards are frozen.*

---

## Role — what is the LLM, or what does it do?

| Trait | Definition |
|---|---|
| **R1** part of a pipeline, model or research process | It is built into, trained, fine-tuned or used as a part of a pipeline, model or research process. Not ticked when this is unclear, or when the excerpt only reports its results (then R6 alone). |
| **R2** does research work in place of a person | It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents. |
| **R3** its own abilities or behaviour are studied | Its own abilities, behaviour or inner workings are studied: what it can do, how it reasons, what biases it shows, what it attends to. May be ticked with R6. |
| **R4** helps people directly | It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning. |
| **R5** a social phenomenon | Its spread, use in society, effects or regulation are discussed. |
| **R6** its performance in a task is evaluated | How well it does a job or task (classifying, scoring, assisting, recognising jokes, being creative) is measured or reported. May be ticked with R1, R2, R3 or R4. |
| **R7** described as a technology | NEW. What the model is or can do is described without being studied or measured: architecture, input types, training, features. |

**1. E100** · *Hyperedge:* bert wwm model

> *Before:* We perform tokenization for text data to clean and segment text data and then split the text information into tokens, which can be used for BERT feature extraction.
>
> **The operation is as follows:  Step 1: We pretrain the BERT-wwm model and import other corresponding models and classifiers.**
>
> *After:* Step 2: For the original text data, we first split the sentence into several words, remove the symbols and text words that are without emotional information, and add four auxiliary tokens for the sentence (PAD for padding, CLS for sentence beginning, SEP for sentence spacing, and MASK for obscuring words).

[x ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ x] R7 described as a technology  [ ] none

**2. E102** · *Hyperedge:* be transform · audio · spectrogram · cross modal bert

> *Before:* All input modalities, including text (emojis), photos, audio, and video, were standardized for data preparation.
>
> **Before being fed into BiConvLSTM, text was tokenized using RoBERTa’s tokenizer, emojis were mapped to affective embeddings, images were normalized and resized to pixels, audio was transformed into spectrograms for processing via Cross-Modal BERT, and video sequences were segmented into 16-frame intervals per clip.**
>
> *After:* Noise reduction and normalization were used to keep parameters consistent across all modalities.

[1 ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [1 ] R7 described as a technology  [ ] none

**3. E051** · *Hyperedge:* llm word frequency

> *Before:* Then, we compare word frequency between both corpora.
>
> **Finally, we utilize a large reading performance dataset (DeveL) that includes data from children, adolescents, and adults to evaluate whether LLM word frequency better fits reaction times than childLex word frequency.**
>
> *After:* This procedure is similar to previously performed evaluations of measures of word frequency.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [1 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [1 ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**4. E128** · *Hyperedge:* reverse increment · add · gpt 2 small surprisal · model

> *Before:* Adding cloze surprisal to a mixed-effects model that already contained GPT 2 Small word-level surprisal as a fixed effect produced a further significant ΔLL improvement on all three Provo measures (FFD GD TFD all pFDR<0.001).
>
> **The reverse increment, adding GPT 2 Small surprisal to a model that already contained cloze, was also significant on all three measures but smaller in magnitude on the first fixation duration (FFD GD TFD The two predictability sources thus carry partly distinct information, consistent with the view that human cloze norms reflect aspects of contextual expectation not fully captured by current neural surprisal estimates.**
>
> *After:* The Pearson correlation between cloze surprisal and GPT 2 Small word-level surprisal on the Provo items was indicating substantial but far from complete overlap.

[1 ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [2 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [1 ] R6 its performance in a task is evaluated  [2 ] R7 described as a technology  [ ] none

**5. E013** · *Hyperedge:* llm · ensure strictly adhere · evidence based cbt framework · without hallucinate clinical advice

> *Before:* (3) Technological advancement: given user frustrations with rigid, rule-based scripts, future chatbot development should carefully integrate large language models (LLMs).
>
> **Researchers must design studies to evaluate whether the adaptive, human-like conversational flows of LLMs can improve long-term engagement and efficacy, while ensuring that they strictly adhere to evidence-based CBT frameworks without hallucinating clinical advice. (4) Long-term follow-up: future trials should prioritize extended follow-up periods and test the integration of automated booster sessions to sustain therapeutic gains.**

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**6. E066** · *Hyperedge:* transformer model self attention mechanism

> *Before:* Moreover, models based on the attention mechanism, particularly the Transformer, have shown excellent performance in multimodal sentiment recognition.
>
> **The Transformer model, with its self-attention mechanism, making it highly effective in multimodal sentiment analysis.**
>
> *After:* In recent years, the multi-head attention mechanism has further enhanced the model’s ability to examine relationships between features from different modalities, especially when dealing with complex interactions in speech, text, and image data.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [1 ] R7 described as a technology  [ ] none

**7. E076** · *Hyperedge:* user llm mental health

> *Before:* The key screening item was used to classify participants into groups (“users of LLMs for mental health” vs “non-users”) for subsequent analyses.
>
> **Users of LLMs for mental health went on to complete closed- and open-ended questions about how (e.g., frequency of use, most-used model), why (e.g., motivations), and for what (e.g., topics and skills addressed) they used LLMs, as well as their perceptions of this use (e.g., usefulness, therapeutic alliance, favorable and unfavorable qualities).**
>
> *After:* Non-users completed a separate set of questions, including a free-text response to the idea of using LLMs for mental health.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [1 ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [1 ] none

**8. E124** · *Hyperedge:* llm · based chatbot · emerge · efficacious highly alternative icbt%2C40 · use population mental illness warrant careful regulatory oversight associate risk

> *Before:* The clinician side appears to be a particular lever here: large-scale data from an iCBT website suggest that clinician-prescribed iCBT is used substantially more than self-initiated access.
>
> **Engagement could be further increased through artificial intelligence augmentation: a 2026 RCT demonstrated that artificial intelligence–augmented iCBT achieved comparable efficacy with higher engagement and adherence than standard iCBT.39 Large language model–based chatbots are also emerging as an efficacious and highly used alternative to iCBT,40,41 although their use in populations with mental illness warrants careful regulatory oversight, given the associated risks.**
>
> *After:* Our finding of ENR’s superiority over OLS or other machine learning methods in this study aligns with prior comparisons favoring regularized regression in moderate-sized clinical datasets.

[1] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ 1] R7 described as a technology  [ ] none

**9. E083** · *Hyperedge:* llm based sud chatbot · should be regulate · medical device consumer tool

> *Before:* As a result, several specific regulatory gaps remain unaddressed.
>
> **These include: classification, as it remains unclear whether LLM-based SUD chatbots should be regulated as medical devices or consumer tools; privacy and secondary data use, given the lack of clear minimum standards for data storage, reuse, and transparency in anonymous AI-supported interventions; responsibility and liability, particularly when AI-generated advice is inaccurate or causes harm in non-clinical settings; post-deployment monitoring, including requirements for ongoing assessment of safety, bias, and performance; and safeguards for vulnerable and stigmatized populations, who face heightened risks when engaging with digital SUD tools.**
>
> *After:* Together, these gaps highlight the need for more SUD-specific regulatory guidance that clarifies expectations around data governance, accountability, and ongoing oversight, while recognizing the role of anonymous digital tools in substance use support.

[ 1] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ 1] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**10. E050** · *Hyperedge:* llm · can be · useful clinical psychiatry

> *Before:* Additionally, clinical diagnosis matching for patients with psychiatric problems, based on the history of present illness using an electronic health record fine-tuned Bidirectional Encoder Representations from Transformers (BERT) model, demonstrated performance comparable to that of residents and semidesignated psychiatrists.
>
> **Although these studies provide empirical evidence that LLMs can be useful in clinical psychiatry, little research has been conducted on their application for summarizing medical records and synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency.**
>
> *After:* Aligned with these expectations, we explore the potential use of LLMs to enhance psychiatric interviews.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [1 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [1 ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**11. E127** · *Hyperedge:* assistance driver monitoring pipeline · language model · be integrate

> *Before:* What was once limited to rigid detection and fixed interventions is now evolving into flexible systems capable of reasoning, adaptation, and interaction.
>
> **Motivated by this rapid emergence of VLM/MLLM-enabled in-cabin sensing and assistance, we conduct this survey to consolidate scattered evidence into a coherent taxonomy and benchmarking-oriented view, clarifying how language models are being integrated into driver monitoring and assistance pipelines and what system-level trade-offs recur across studies.**
>
> *After:* To support transparency and reproducibility of this survey, the next section details our search strategy, screening procedure, and inclusion criteria used to identify and select the studies reviewed in this paper.

[ 1] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**12. E020** · *Hyperedge:* recognize · epistemic risk llm confabulation variable consistency bias rhetorical persuasiveness

> *Before:* The SADAR addresses a theoretical gap, integrating the psychoanalytic/group-analytic tradition (transference, countertransference, and internal multiplicity) with the use of AI, without flattening complexity into procedures or delegating authority to technology.
>
> **We recognize the epistemic risks of LLMs—including confabulation, variable consistency, biases, and rhetorical persuasiveness—and propose practical mitigations: Treating AI as one voice among voices, prompting it with an explicitly stated symbolic function, triangulating outputs with theory and human supervision, and maintaining traceability of decisions.**
>
> *After:* LLMs do not hallucinate in the perceptual sense of the term; rather, they confabulate—producing internally coherent linguistic constructs that lack factual grounding.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [1 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [1 ] R7 described as a technology  [ ] none

**13. E106** · *Hyperedge:* aberrant case self ascribed state llm · self ascribed state be wildly untethered corresponding behavioural capacity control structure system · llm early appeal folk psychological explanatory role mentalise · fail · straightforward way

> *Before:* In a recent exercise, for example, Anthropic tasked a Claude instance nicknamed “Claudius” with running a real vending machine business in the Anthropic offices.
>
> **In addition to doing a very poor job of managing its accounts, Claudius claimed to have visited an address “in person” to handle restocking, and expressed an intention to deliver goods to customers itself wearing “a blue blazer and a red tie.” In such aberrant cases of self-ascribed states by LLMs, earlier appeals to the folk psychological explanatory role of mentalising LLMs fail in a straightforward way, insofar as the self-ascribed states are wildly untethered from any corresponding behavioural capacities or control structures of the system.**
>
> *After:* The challenge before us, then, is how to justify the utility of interpretation of LLMs in folk psychological terms without thereby committing to the thoroughgoing reality of all their self-ascriptions.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [1 ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**14. E145** · *Hyperedge:* chatgpt generated answer

> *Before:* Figure 2 shows significant differences in how young people and professional health participants evaluated the answers across the four variables.
>
> **For ChatGPT-generated answers, youth participants assigned all four variables nominally higher scores than professional health participants.**
>
> *After:* Before correction, differences were significant for Validation and Utility.

[ ] R1 part of a pipeline, model or research process  [ 1] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**15. E160** · *Hyperedge:* llm system · not inherently perform well

> *Before:* At each stage, AI may assist, but at each stage, someone needs to oversee safety, hold accountability, manage complexity, and ensure that the person receives a coherent and integrated experience.
>
> **This includes tasks that LLM systems do not inherently perform well: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.**
>
> *After:* The therapist is therefore not simply someone who supervises AI outputs from a distance but an individual who remains centrally involved in judgment, accountability, relationship-based work, and integration of the broader pathway of care.

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ 1] R7 described as a technology  [ ] none

**16. E139** · *Hyperedge:* language model · able predict · next word · percent time · natural text corpus

> *Before:* Conversely, these data reveal that the language model not only produces a graded distribution of probability values but also is superior in its predictions to almost all individual participants.
>
> **Finally, the fact that the language model was able to predict the next word 31% of the time in a natural text corpus, and that this figure rose to over 60% when the model's top 10 predictions were considered, suggests that natural language may be more predictable than has previously been asserted.**

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**17. E098** · *Hyperedge:* mist · combine · deberta resnet · conversational emotion recognition

> *Before:* Table 1. Performance comparison on multimodal emotion recognition.
>
> **The comparison includes recent state-of-the-art methods: MemoCMT using cross-modal transformer-based feature fusion, MIST combining DeBERTa and ResNet for conversational emotion recognition, GS-MMC employing graph-structured multimodal fusion, SUMMER leveraging sparse mixture-of-experts with multimodal distillation, and a12390569r29 providing a comprehensive deep learning framework.**
>
> *After:* Table 2 summarizes the detailed characteristics of the three datasets used in our evaluation.

[1 ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ 1] R7 described as a technology  [ ] none

**18. E019** · *Hyperedge:* result text string · be send · api · gpt

> *Before:* It entails that (in this case) a single patient talks to the social robot, after which a speech-to-text (S2T) process is triggered, relying on cloud-based recognition (Microsoft Azure Speech Services).
>
> **The resulting text-string is sent via the API to the GPT, which searches for relevant answers within the whitelisted web-based data sources detailed in Supplementary Material A. The returned answer is spoken out by the robot utilizing its text-to-speech (T2S, based on Amazon Polly speech synthesis services) and Furhat lip-sync speech services.**
>
> *After:* Diagram illustrating a communication system between a patient and a social robot.

[ ] R1 part of a pipeline, model or research process  [1 ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

**19. E039** · *Hyperedge:* llm rationale · accurately reflect · active fuzzy primitive versus ungrounded confabulation · rate symbolic contradiction

> *Before:* Empirical benchmarking demands strict operational criteria, in addition to high-level validation protocols.
>
> **In particular, future deployments should be assessed along seven orthogonal axes: epistemic alignment of reported confidence and empirical accuracy as measured by expected calibration error (ECE) and Brier scores; faithfulness of explanations as measured by whether LLM rationales accurately reflect the active fuzzy primitives vs. ungrounded confabulations; rate of symbolic contradictions as measured by how reliably cross-modal conflicts are surfaced; temporal stability penalty as measured by spurious high-frequency state fluctuations across contiguous windows; abstention accuracy as measured by the system’s ability to withhold attribution as signal quality degrades; user correction and repair rates as measured by the resolution efficacy of the reflexive dialog loop; and end-to-end execution latency as measured by edge vs. cloud reasoning tiers.**
>
> *After:* To demonstrate the practical implementation of this pipeline, let us look at a representative feasibility walkthrough over synchronized multimodal biosignal streams (e.g., continuous ECG, EDA, and behavioral logs).

[ ] R1 part of a pipeline, model or research process  [ ] R2 does research work in place of a person  [1 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ 1] R7 described as a technology  [ ] none

**20. E005** · *Hyperedge:* enable detect · llm · context transition one therapeutic activity

> *Before:* In contrast to earlier‐generation machine learning–based programs, which demonstrate high reliability but require training with very large sets of human‐coded data, LLM‐based models can be trained using manuals and codebooks, and then refined through prompt engineering (Lenton‐Brym et al., 2025).
>
> **Early efforts to use this prototype highlighted the importance of examining larger exchanges to enable the LLM to detect context and transitions from one therapeutic activity to another. For instance, a therapist might shift from explaining a concept (i.e., psychoeducation) to reviewing related homework within the same session; without contextual information for cases in which each statement is reviewed independently, these two actions could be mislabeled as the same category.**
>
> *After:* Once validated at scale, automated fidelity rating tools, such as the AI Fidelity Rating System prototype, could provide near–real‐time feedback to clinicians (Lenton‐Brym et al., 2025).

[ ] R1 part of a pipeline, model or research process  [ 1] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] R7 described as a technology  [ ] none

---

## People — who uses, meets or studies it, or whose data does it work on?

| Trait | Definition |
|---|---|
| **P1** the authors act | The article's own authors appear as agents: "we", "I". Not "our" (our dataset, our study). |
| **P2** lay people | People who use or meet the LLM, or whose data it works on: users, participants, patients, students, clients; participants or raters whose expertise is not stated. |
| **P3** professionals | Clinicians, therapists, experts, human coders or raters stated as such, teachers — using it, working beside it or as its yardstick. |
| **P4** collective entities | NEW. Groups or people in general: the research field ("a growing body of work", "studies have shown"), cited teams, other scientists; governments, regulators, journals, companies, professional bodies; generic "humans" or "people" as a contrast. |

**1. E100** · *Hyperedge:* bert wwm model

> *Before:* We perform tokenization for text data to clean and segment text data and then split the text information into tokens, which can be used for BERT feature extraction.
>
> **The operation is as follows:  Step 1: We pretrain the BERT-wwm model and import other corresponding models and classifiers.**
>
> *After:* Step 2: For the original text data, we first split the sentence into several words, remove the symbols and text words that are without emotional information, and add four auxiliary tokens for the sentence (PAD for padding, CLS for sentence beginning, SEP for sentence spacing, and MASK for obscuring words).

[ 1] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ ] none

**2. E102** · *Hyperedge:* be transform · audio · spectrogram · cross modal bert

> *Before:* All input modalities, including text (emojis), photos, audio, and video, were standardized for data preparation.
>
> **Before being fed into BiConvLSTM, text was tokenized using RoBERTa’s tokenizer, emojis were mapped to affective embeddings, images were normalized and resized to pixels, audio was transformed into spectrograms for processing via Cross-Modal BERT, and video sequences were segmented into 16-frame intervals per clip.**
>
> *After:* Noise reduction and normalization were used to keep parameters consistent across all modalities.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ 1] none

**3. E051** · *Hyperedge:* llm word frequency

> *Before:* Then, we compare word frequency between both corpora.
>
> **Finally, we utilize a large reading performance dataset (DeveL) that includes data from children, adolescents, and adults to evaluate whether LLM word frequency better fits reaction times than childLex word frequency.**
>
> *After:* This procedure is similar to previously performed evaluations of measures of word frequency.

[ 1] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ ] none

**4. E128** · *Hyperedge:* reverse increment · add · gpt 2 small surprisal · model

> *Before:* Adding cloze surprisal to a mixed-effects model that already contained GPT 2 Small word-level surprisal as a fixed effect produced a further significant ΔLL improvement on all three Provo measures (FFD GD TFD all pFDR<0.001).
>
> **The reverse increment, adding GPT 2 Small surprisal to a model that already contained cloze, was also significant on all three measures but smaller in magnitude on the first fixation duration (FFD GD TFD The two predictability sources thus carry partly distinct information, consistent with the view that human cloze norms reflect aspects of contextual expectation not fully captured by current neural surprisal estimates.**
>
> *After:* The Pearson correlation between cloze surprisal and GPT 2 Small word-level surprisal on the Provo items was indicating substantial but far from complete overlap.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ 1] none

**5. E013** · *Hyperedge:* llm · ensure strictly adhere · evidence based cbt framework · without hallucinate clinical advice

> *Before:* (3) Technological advancement: given user frustrations with rigid, rule-based scripts, future chatbot development should carefully integrate large language models (LLMs).
>
> **Researchers must design studies to evaluate whether the adaptive, human-like conversational flows of LLMs can improve long-term engagement and efficacy, while ensuring that they strictly adhere to evidence-based CBT frameworks without hallucinating clinical advice. (4) Long-term follow-up: future trials should prioritize extended follow-up periods and test the integration of automated booster sessions to sustain therapeutic gains.**

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ 1] P4 collective entities  [ ] none

**6. E066** · *Hyperedge:* transformer model self attention mechanism

> *Before:* Moreover, models based on the attention mechanism, particularly the Transformer, have shown excellent performance in multimodal sentiment recognition.
>
> **The Transformer model, with its self-attention mechanism, making it highly effective in multimodal sentiment analysis.**
>
> *After:* In recent years, the multi-head attention mechanism has further enhanced the model’s ability to examine relationships between features from different modalities, especially when dealing with complex interactions in speech, text, and image data.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [1 ] none

**7. E076** · *Hyperedge:* user llm mental health

> *Before:* The key screening item was used to classify participants into groups (“users of LLMs for mental health” vs “non-users”) for subsequent analyses.
>
> **Users of LLMs for mental health went on to complete closed- and open-ended questions about how (e.g., frequency of use, most-used model), why (e.g., motivations), and for what (e.g., topics and skills addressed) they used LLMs, as well as their perceptions of this use (e.g., usefulness, therapeutic alliance, favorable and unfavorable qualities).**
>
> *After:* Non-users completed a separate set of questions, including a free-text response to the idea of using LLMs for mental health.

[ ] P1 the authors act  [ 1] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ ] none

**8. E124** · *Hyperedge:* llm · based chatbot · emerge · efficacious highly alternative icbt%2C40 · use population mental illness warrant careful regulatory oversight associate risk

> *Before:* The clinician side appears to be a particular lever here: large-scale data from an iCBT website suggest that clinician-prescribed iCBT is used substantially more than self-initiated access.
>
> **Engagement could be further increased through artificial intelligence augmentation: a 2026 RCT demonstrated that artificial intelligence–augmented iCBT achieved comparable efficacy with higher engagement and adherence than standard iCBT.39 Large language model–based chatbots are also emerging as an efficacious and highly used alternative to iCBT,40,41 although their use in populations with mental illness warrants careful regulatory oversight, given the associated risks.**
>
> *After:* Our finding of ENR’s superiority over OLS or other machine learning methods in this study aligns with prior comparisons favoring regularized regression in moderate-sized clinical datasets.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [1 ] P4 collective entities  [ ] none

**9. E083** · *Hyperedge:* llm based sud chatbot · should be regulate · medical device consumer tool

> *Before:* As a result, several specific regulatory gaps remain unaddressed.
>
> **These include: classification, as it remains unclear whether LLM-based SUD chatbots should be regulated as medical devices or consumer tools; privacy and secondary data use, given the lack of clear minimum standards for data storage, reuse, and transparency in anonymous AI-supported interventions; responsibility and liability, particularly when AI-generated advice is inaccurate or causes harm in non-clinical settings; post-deployment monitoring, including requirements for ongoing assessment of safety, bias, and performance; and safeguards for vulnerable and stigmatized populations, who face heightened risks when engaging with digital SUD tools.**
>
> *After:* Together, these gaps highlight the need for more SUD-specific regulatory guidance that clarifies expectations around data governance, accountability, and ongoing oversight, while recognizing the role of anonymous digital tools in substance use support.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ 1] none

**10. E050** · *Hyperedge:* llm · can be · useful clinical psychiatry

> *Before:* Additionally, clinical diagnosis matching for patients with psychiatric problems, based on the history of present illness using an electronic health record fine-tuned Bidirectional Encoder Representations from Transformers (BERT) model, demonstrated performance comparable to that of residents and semidesignated psychiatrists.
>
> **Although these studies provide empirical evidence that LLMs can be useful in clinical psychiatry, little research has been conducted on their application for summarizing medical records and synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency.**
>
> *After:* Aligned with these expectations, we explore the potential use of LLMs to enhance psychiatric interviews.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [1 ] P4 collective entities  [ ] none

**11. E127** · *Hyperedge:* assistance driver monitoring pipeline · language model · be integrate

> *Before:* What was once limited to rigid detection and fixed interventions is now evolving into flexible systems capable of reasoning, adaptation, and interaction.
>
> **Motivated by this rapid emergence of VLM/MLLM-enabled in-cabin sensing and assistance, we conduct this survey to consolidate scattered evidence into a coherent taxonomy and benchmarking-oriented view, clarifying how language models are being integrated into driver monitoring and assistance pipelines and what system-level trade-offs recur across studies.**
>
> *After:* To support transparency and reproducibility of this survey, the next section details our search strategy, screening procedure, and inclusion criteria used to identify and select the studies reviewed in this paper.

[ 1] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ ] none

**12. E020** · *Hyperedge:* recognize · epistemic risk llm confabulation variable consistency bias rhetorical persuasiveness

> *Before:* The SADAR addresses a theoretical gap, integrating the psychoanalytic/group-analytic tradition (transference, countertransference, and internal multiplicity) with the use of AI, without flattening complexity into procedures or delegating authority to technology.
>
> **We recognize the epistemic risks of LLMs—including confabulation, variable consistency, biases, and rhetorical persuasiveness—and propose practical mitigations: Treating AI as one voice among voices, prompting it with an explicitly stated symbolic function, triangulating outputs with theory and human supervision, and maintaining traceability of decisions.**
>
> *After:* LLMs do not hallucinate in the perceptual sense of the term; rather, they confabulate—producing internally coherent linguistic constructs that lack factual grounding.

[1 ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ ] none

**13. E106** · *Hyperedge:* aberrant case self ascribed state llm · self ascribed state be wildly untethered corresponding behavioural capacity control structure system · llm early appeal folk psychological explanatory role mentalise · fail · straightforward way

> *Before:* In a recent exercise, for example, Anthropic tasked a Claude instance nicknamed “Claudius” with running a real vending machine business in the Anthropic offices.
>
> **In addition to doing a very poor job of managing its accounts, Claudius claimed to have visited an address “in person” to handle restocking, and expressed an intention to deliver goods to customers itself wearing “a blue blazer and a red tie.” In such aberrant cases of self-ascribed states by LLMs, earlier appeals to the folk psychological explanatory role of mentalising LLMs fail in a straightforward way, insofar as the self-ascribed states are wildly untethered from any corresponding behavioural capacities or control structures of the system.**
>
> *After:* The challenge before us, then, is how to justify the utility of interpretation of LLMs in folk psychological terms without thereby committing to the thoroughgoing reality of all their self-ascriptions.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [1 ] none

**14. E145** · *Hyperedge:* chatgpt generated answer

> *Before:* Figure 2 shows significant differences in how young people and professional health participants evaluated the answers across the four variables.
>
> **For ChatGPT-generated answers, youth participants assigned all four variables nominally higher scores than professional health participants.**
>
> *After:* Before correction, differences were significant for Validation and Utility.

[ ] P1 the authors act  [ 1] P2 lay people  [ 1] P3 professionals  [ ] P4 collective entities  [ ] none

**15. E160** · *Hyperedge:* llm system · not inherently perform well

> *Before:* At each stage, AI may assist, but at each stage, someone needs to oversee safety, hold accountability, manage complexity, and ensure that the person receives a coherent and integrated experience.
>
> **This includes tasks that LLM systems do not inherently perform well: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.**
>
> *After:* The therapist is therefore not simply someone who supervises AI outputs from a distance but an individual who remains centrally involved in judgment, accountability, relationship-based work, and integration of the broader pathway of care.

[ ] P1 the authors act  [ ] P2 lay people  [ 1] P3 professionals  [ 1] P4 collective entities  [ ] none / note: practitioners or psychiatrists can be both particular experts and abstract collective entities

**16. E139** · *Hyperedge:* language model · able predict · next word · percent time · natural text corpus

> *Before:* Conversely, these data reveal that the language model not only produces a graded distribution of probability values but also is superior in its predictions to almost all individual participants.
>
> **Finally, the fact that the language model was able to predict the next word 31% of the time in a natural text corpus, and that this figure rose to over 60% when the model's top 10 predictions were considered, suggests that natural language may be more predictable than has previously been asserted.**

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [x ] none

**17. E098** · *Hyperedge:* mist · combine · deberta resnet · conversational emotion recognition

> *Before:* Table 1. Performance comparison on multimodal emotion recognition.
>
> **The comparison includes recent state-of-the-art methods: MemoCMT using cross-modal transformer-based feature fusion, MIST combining DeBERTa and ResNet for conversational emotion recognition, GS-MMC employing graph-structured multimodal fusion, SUMMER leveraging sparse mixture-of-experts with multimodal distillation, and a12390569r29 providing a comprehensive deep learning framework.**
>
> *After:* Table 2 summarizes the detailed characteristics of the three datasets used in our evaluation.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ x] none

**18. E019** · *Hyperedge:* result text string · be send · api · gpt

> *Before:* It entails that (in this case) a single patient talks to the social robot, after which a speech-to-text (S2T) process is triggered, relying on cloud-based recognition (Microsoft Azure Speech Services).
>
> **The resulting text-string is sent via the API to the GPT, which searches for relevant answers within the whitelisted web-based data sources detailed in Supplementary Material A. The returned answer is spoken out by the robot utilizing its text-to-speech (T2S, based on Amazon Polly speech synthesis services) and Furhat lip-sync speech services.**
>
> *After:* Diagram illustrating a communication system between a patient and a social robot.

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [ x] none

**19. E039** · *Hyperedge:* llm rationale · accurately reflect · active fuzzy primitive versus ungrounded confabulation · rate symbolic contradiction

> *Before:* Empirical benchmarking demands strict operational criteria, in addition to high-level validation protocols.
>
> **In particular, future deployments should be assessed along seven orthogonal axes: epistemic alignment of reported confidence and empirical accuracy as measured by expected calibration error (ECE) and Brier scores; faithfulness of explanations as measured by whether LLM rationales accurately reflect the active fuzzy primitives vs. ungrounded confabulations; rate of symbolic contradictions as measured by how reliably cross-modal conflicts are surfaced; temporal stability penalty as measured by spurious high-frequency state fluctuations across contiguous windows; abstention accuracy as measured by the system’s ability to withhold attribution as signal quality degrades; user correction and repair rates as measured by the resolution efficacy of the reflexive dialog loop; and end-to-end execution latency as measured by edge vs. cloud reasoning tiers.**
>
> *After:* To demonstrate the practical implementation of this pipeline, let us look at a representative feasibility walkthrough over synchronized multimodal biosignal streams (e.g., continuous ECG, EDA, and behavioral logs).

[ ] P1 the authors act  [ ] P2 lay people  [ ] P3 professionals  [ ] P4 collective entities  [x ] none

**20. E005** · *Hyperedge:* enable detect · llm · context transition one therapeutic activity

> *Before:* In contrast to earlier‐generation machine learning–based programs, which demonstrate high reliability but require training with very large sets of human‐coded data, LLM‐based models can be trained using manuals and codebooks, and then refined through prompt engineering (Lenton‐Brym et al., 2025).
>
> **Early efforts to use this prototype highlighted the importance of examining larger exchanges to enable the LLM to detect context and transitions from one therapeutic activity to another. For instance, a therapist might shift from explaining a concept (i.e., psychoeducation) to reviewing related homework within the same session; without contextual information for cases in which each statement is reviewed independently, these two actions could be mislabeled as the same category.**
>
> *After:* Once validated at scale, automated fidelity rating tools, such as the AI Fidelity Rating System prototype, could provide near–real‐time feedback to clinicians (Lenton‐Brym et al., 2025).

[ ] P1 the authors act  [ ] P2 lay people  [1 ] P3 professionals  [ ] P4 collective entities  [ ] none

---

## Comparison — what is it compared with?

| Trait | Definition |
|---|---|
| **C1** humans | Its output or performance is set against people's. |
| **C2** other models or benchmarks | Another named computational model, version or benchmark. A performance score alone (recall, F1) is not C2. |
| **C3** established practice | Named non-LLM methods, tools or services: rating scales, usual therapy, rule-based systems, projective tests, a search engine. |
| **C4** no LLM | The same people or task with vs without the LLM: a no-LLM condition, before vs after adoption, students with vs without AI. |

**1. E100** · *Hyperedge:* bert wwm model

> *Before:* We perform tokenization for text data to clean and segment text data and then split the text information into tokens, which can be used for BERT feature extraction.
>
> **The operation is as follows:  Step 1: We pretrain the BERT-wwm model and import other corresponding models and classifiers.**
>
> *After:* Step 2: For the original text data, we first split the sentence into several words, remove the symbols and text words that are without emotional information, and add four auxiliary tokens for the sentence (PAD for padding, CLS for sentence beginning, SEP for sentence spacing, and MASK for obscuring words).

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [1 ] none

**2. E102** · *Hyperedge:* be transform · audio · spectrogram · cross modal bert

> *Before:* All input modalities, including text (emojis), photos, audio, and video, were standardized for data preparation.
>
> **Before being fed into BiConvLSTM, text was tokenized using RoBERTa’s tokenizer, emojis were mapped to affective embeddings, images were normalized and resized to pixels, audio was transformed into spectrograms for processing via Cross-Modal BERT, and video sequences were segmented into 16-frame intervals per clip.**
>
> *After:* Noise reduction and normalization were used to keep parameters consistent across all modalities.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ 1] none

**3. E051** · *Hyperedge:* llm word frequency

> *Before:* Then, we compare word frequency between both corpora.
>
> **Finally, we utilize a large reading performance dataset (DeveL) that includes data from children, adolescents, and adults to evaluate whether LLM word frequency better fits reaction times than childLex word frequency.**
>
> *After:* This procedure is similar to previously performed evaluations of measures of word frequency.

[ ] C1 humans  [ 1] C2 other models or benchmarks  [ 1] C3 established practice  [ ] C4 no LLM  [ ] none / note: i am not sure if childlex is LLM or not - you can judge better here

**4. E128** · *Hyperedge:* reverse increment · add · gpt 2 small surprisal · model

> *Before:* Adding cloze surprisal to a mixed-effects model that already contained GPT 2 Small word-level surprisal as a fixed effect produced a further significant ΔLL improvement on all three Provo measures (FFD GD TFD all pFDR<0.001).
>
> **The reverse increment, adding GPT 2 Small surprisal to a model that already contained cloze, was also significant on all three measures but smaller in magnitude on the first fixation duration (FFD GD TFD The two predictability sources thus carry partly distinct information, consistent with the view that human cloze norms reflect aspects of contextual expectation not fully captured by current neural surprisal estimates.**
>
> *After:* The Pearson correlation between cloze surprisal and GPT 2 Small word-level surprisal on the Provo items was indicating substantial but far from complete overlap.

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**5. E013** · *Hyperedge:* llm · ensure strictly adhere · evidence based cbt framework · without hallucinate clinical advice

> *Before:* (3) Technological advancement: given user frustrations with rigid, rule-based scripts, future chatbot development should carefully integrate large language models (LLMs).
>
> **Researchers must design studies to evaluate whether the adaptive, human-like conversational flows of LLMs can improve long-term engagement and efficacy, while ensuring that they strictly adhere to evidence-based CBT frameworks without hallucinating clinical advice. (4) Long-term follow-up: future trials should prioritize extended follow-up periods and test the integration of automated booster sessions to sustain therapeutic gains.**

[ ] C1 humans  [ ] C2 other models or benchmarks  [1 ] C3 established practice  [ ] C4 no LLM  [ ] none

**6. E066** · *Hyperedge:* transformer model self attention mechanism

> *Before:* Moreover, models based on the attention mechanism, particularly the Transformer, have shown excellent performance in multimodal sentiment recognition.
>
> **The Transformer model, with its self-attention mechanism, making it highly effective in multimodal sentiment analysis.**
>
> *After:* In recent years, the multi-head attention mechanism has further enhanced the model’s ability to examine relationships between features from different modalities, especially when dealing with complex interactions in speech, text, and image data.

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**7. E076** · *Hyperedge:* user llm mental health

> *Before:* The key screening item was used to classify participants into groups (“users of LLMs for mental health” vs “non-users”) for subsequent analyses.
>
> **Users of LLMs for mental health went on to complete closed- and open-ended questions about how (e.g., frequency of use, most-used model), why (e.g., motivations), and for what (e.g., topics and skills addressed) they used LLMs, as well as their perceptions of this use (e.g., usefulness, therapeutic alliance, favorable and unfavorable qualities).**
>
> *After:* Non-users completed a separate set of questions, including a free-text response to the idea of using LLMs for mental health.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [1 ] C4 no LLM  [ ] none

**8. E124** · *Hyperedge:* llm · based chatbot · emerge · efficacious highly alternative icbt%2C40 · use population mental illness warrant careful regulatory oversight associate risk

> *Before:* The clinician side appears to be a particular lever here: large-scale data from an iCBT website suggest that clinician-prescribed iCBT is used substantially more than self-initiated access.
>
> **Engagement could be further increased through artificial intelligence augmentation: a 2026 RCT demonstrated that artificial intelligence–augmented iCBT achieved comparable efficacy with higher engagement and adherence than standard iCBT.39 Large language model–based chatbots are also emerging as an efficacious and highly used alternative to iCBT,40,41 although their use in populations with mental illness warrants careful regulatory oversight, given the associated risks.**
>
> *After:* Our finding of ENR’s superiority over OLS or other machine learning methods in this study aligns with prior comparisons favoring regularized regression in moderate-sized clinical datasets.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ 1] C3 established practice  [1 ] C4 no LLM  [ ] none

**9. E083** · *Hyperedge:* llm based sud chatbot · should be regulate · medical device consumer tool

> *Before:* As a result, several specific regulatory gaps remain unaddressed.
>
> **These include: classification, as it remains unclear whether LLM-based SUD chatbots should be regulated as medical devices or consumer tools; privacy and secondary data use, given the lack of clear minimum standards for data storage, reuse, and transparency in anonymous AI-supported interventions; responsibility and liability, particularly when AI-generated advice is inaccurate or causes harm in non-clinical settings; post-deployment monitoring, including requirements for ongoing assessment of safety, bias, and performance; and safeguards for vulnerable and stigmatized populations, who face heightened risks when engaging with digital SUD tools.**
>
> *After:* Together, these gaps highlight the need for more SUD-specific regulatory guidance that clarifies expectations around data governance, accountability, and ongoing oversight, while recognizing the role of anonymous digital tools in substance use support.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**10. E050** · *Hyperedge:* llm · can be · useful clinical psychiatry

> *Before:* Additionally, clinical diagnosis matching for patients with psychiatric problems, based on the history of present illness using an electronic health record fine-tuned Bidirectional Encoder Representations from Transformers (BERT) model, demonstrated performance comparable to that of residents and semidesignated psychiatrists.
>
> **Although these studies provide empirical evidence that LLMs can be useful in clinical psychiatry, little research has been conducted on their application for summarizing medical records and synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency.**
>
> *After:* Aligned with these expectations, we explore the potential use of LLMs to enhance psychiatric interviews.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ 1] C4 no LLM  [ ] none 

**11. E127** · *Hyperedge:* assistance driver monitoring pipeline · language model · be integrate

> *Before:* What was once limited to rigid detection and fixed interventions is now evolving into flexible systems capable of reasoning, adaptation, and interaction.
>
> **Motivated by this rapid emergence of VLM/MLLM-enabled in-cabin sensing and assistance, we conduct this survey to consolidate scattered evidence into a coherent taxonomy and benchmarking-oriented view, clarifying how language models are being integrated into driver monitoring and assistance pipelines and what system-level trade-offs recur across studies.**
>
> *After:* To support transparency and reproducibility of this survey, the next section details our search strategy, screening procedure, and inclusion criteria used to identify and select the studies reviewed in this paper.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ 1] none

**12. E020** · *Hyperedge:* recognize · epistemic risk llm confabulation variable consistency bias rhetorical persuasiveness

> *Before:* The SADAR addresses a theoretical gap, integrating the psychoanalytic/group-analytic tradition (transference, countertransference, and internal multiplicity) with the use of AI, without flattening complexity into procedures or delegating authority to technology.
>
> **We recognize the epistemic risks of LLMs—including confabulation, variable consistency, biases, and rhetorical persuasiveness—and propose practical mitigations: Treating AI as one voice among voices, prompting it with an explicitly stated symbolic function, triangulating outputs with theory and human supervision, and maintaining traceability of decisions.**
>
> *After:* LLMs do not hallucinate in the perceptual sense of the term; rather, they confabulate—producing internally coherent linguistic constructs that lack factual grounding.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ 1] C3 established practice  [ ] C4 no LLM  [ ] none

**13. E106** · *Hyperedge:* aberrant case self ascribed state llm · self ascribed state be wildly untethered corresponding behavioural capacity control structure system · llm early appeal folk psychological explanatory role mentalise · fail · straightforward way

> *Before:* In a recent exercise, for example, Anthropic tasked a Claude instance nicknamed “Claudius” with running a real vending machine business in the Anthropic offices.
>
> **In addition to doing a very poor job of managing its accounts, Claudius claimed to have visited an address “in person” to handle restocking, and expressed an intention to deliver goods to customers itself wearing “a blue blazer and a red tie.” In such aberrant cases of self-ascribed states by LLMs, earlier appeals to the folk psychological explanatory role of mentalising LLMs fail in a straightforward way, insofar as the self-ascribed states are wildly untethered from any corresponding behavioural capacities or control structures of the system.**
>
> *After:* The challenge before us, then, is how to justify the utility of interpretation of LLMs in folk psychological terms without thereby committing to the thoroughgoing reality of all their self-ascriptions.

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [] none

**14. E145** · *Hyperedge:* chatgpt generated answer

> *Before:* Figure 2 shows significant differences in how young people and professional health participants evaluated the answers across the four variables.
>
> **For ChatGPT-generated answers, youth participants assigned all four variables nominally higher scores than professional health participants.**
>
> *After:* Before correction, differences were significant for Validation and Utility.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ 1] none

**15. E160** · *Hyperedge:* llm system · not inherently perform well

> *Before:* At each stage, AI may assist, but at each stage, someone needs to oversee safety, hold accountability, manage complexity, and ensure that the person receives a coherent and integrated experience.
>
> **This includes tasks that LLM systems do not inherently perform well: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.**
>
> *After:* The therapist is therefore not simply someone who supervises AI outputs from a distance but an individual who remains centrally involved in judgment, accountability, relationship-based work, and integration of the broader pathway of care.

[ ] C1 humans  [ 1] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ 1] none

**16. E139** · *Hyperedge:* language model · able predict · next word · percent time · natural text corpus

> *Before:* Conversely, these data reveal that the language model not only produces a graded distribution of probability values but also is superior in its predictions to almost all individual participants.
>
> **Finally, the fact that the language model was able to predict the next word 31% of the time in a natural text corpus, and that this figure rose to over 60% when the model's top 10 predictions were considered, suggests that natural language may be more predictable than has previously been asserted.**

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**17. E098** · *Hyperedge:* mist · combine · deberta resnet · conversational emotion recognition

> *Before:* Table 1. Performance comparison on multimodal emotion recognition.
>
> **The comparison includes recent state-of-the-art methods: MemoCMT using cross-modal transformer-based feature fusion, MIST combining DeBERTa and ResNet for conversational emotion recognition, GS-MMC employing graph-structured multimodal fusion, SUMMER leveraging sparse mixture-of-experts with multimodal distillation, and a12390569r29 providing a comprehensive deep learning framework.**
>
> *After:* Table 2 summarizes the detailed characteristics of the three datasets used in our evaluation.

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**18. E019** · *Hyperedge:* result text string · be send · api · gpt

> *Before:* It entails that (in this case) a single patient talks to the social robot, after which a speech-to-text (S2T) process is triggered, relying on cloud-based recognition (Microsoft Azure Speech Services).
>
> **The resulting text-string is sent via the API to the GPT, which searches for relevant answers within the whitelisted web-based data sources detailed in Supplementary Material A. The returned answer is spoken out by the robot utilizing its text-to-speech (T2S, based on Amazon Polly speech synthesis services) and Furhat lip-sync speech services.**
>
> *After:* Diagram illustrating a communication system between a patient and a social robot.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [1 ] none

**19. E039** · *Hyperedge:* llm rationale · accurately reflect · active fuzzy primitive versus ungrounded confabulation · rate symbolic contradiction

> *Before:* Empirical benchmarking demands strict operational criteria, in addition to high-level validation protocols.
>
> **In particular, future deployments should be assessed along seven orthogonal axes: epistemic alignment of reported confidence and empirical accuracy as measured by expected calibration error (ECE) and Brier scores; faithfulness of explanations as measured by whether LLM rationales accurately reflect the active fuzzy primitives vs. ungrounded confabulations; rate of symbolic contradictions as measured by how reliably cross-modal conflicts are surfaced; temporal stability penalty as measured by spurious high-frequency state fluctuations across contiguous windows; abstention accuracy as measured by the system’s ability to withhold attribution as signal quality degrades; user correction and repair rates as measured by the resolution efficacy of the reflexive dialog loop; and end-to-end execution latency as measured by edge vs. cloud reasoning tiers.**
>
> *After:* To demonstrate the practical implementation of this pipeline, let us look at a representative feasibility walkthrough over synchronized multimodal biosignal streams (e.g., continuous ECG, EDA, and behavioral logs).

[ ] C1 humans  [1 ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**20. E005** · *Hyperedge:* enable detect · llm · context transition one therapeutic activity

> *Before:* In contrast to earlier‐generation machine learning–based programs, which demonstrate high reliability but require training with very large sets of human‐coded data, LLM‐based models can be trained using manuals and codebooks, and then refined through prompt engineering (Lenton‐Brym et al., 2025).
>
> **Early efforts to use this prototype highlighted the importance of examining larger exchanges to enable the LLM to detect context and transitions from one therapeutic activity to another. For instance, a therapist might shift from explaining a concept (i.e., psychoeducation) to reviewing related homework within the same session; without contextual information for cases in which each statement is reviewed independently, these two actions could be mislabeled as the same category.**
>
> *After:* Once validated at scale, automated fidelity rating tools, such as the AI Fidelity Rating System prototype, could provide near–real‐time feedback to clinicians (Lenton‐Brym et al., 2025).

[ 1] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

---

## Judgement — what is said about it, and how?

| Trait | Definition |
|---|---|
| **J1** shown to perform well | Performance or helpfulness stated as found: accurate, effective, outperforming, helpful. |
| **J2** promising | A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1). |
| **J3** errs, is limited or does harm | A failure, limitation, bias or risk of the LLM is stated. A non-significant result alone is not J3. |
| **J4** needs human oversight | The text argues that people must check, supervise, regulate or stay responsible for it (a verdict). Not: a method that merely includes prompting or fine-tuning (J6a). |
| **J5** open | The text calls the verdict uncertain or not yet known, or says research is needed. |
| **J6a** people adapt the model | NEW (split of J6). People shape the model so that it works: prompting, fine-tuning, added layers, in-context examples, retrieval, training settings. A description. |
| **J6b** people build it into a system | NEW (split of J6). People build the model into a larger system: API back end, combined backbones or modules, toolkits, architecture design. A description. |
| **J7** mixed | The text weighs benefits against limits. Tick J7 alone; add J1 or J3 only if a specific success or failure is stated separately. |

**1. E100** · *Hyperedge:* bert wwm model

> *Before:* We perform tokenization for text data to clean and segment text data and then split the text information into tokens, which can be used for BERT feature extraction.
>
> **The operation is as follows:  Step 1: We pretrain the BERT-wwm model and import other corresponding models and classifiers.**
>
> *After:* Step 2: For the original text data, we first split the sentence into several words, remove the symbols and text words that are without emotional information, and add four auxiliary tokens for the sentence (PAD for padding, CLS for sentence beginning, SEP for sentence spacing, and MASK for obscuring words).

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [1 ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**2. E102** · *Hyperedge:* be transform · audio · spectrogram · cross modal bert

> *Before:* All input modalities, including text (emojis), photos, audio, and video, were standardized for data preparation.
>
> **Before being fed into BiConvLSTM, text was tokenized using RoBERTa’s tokenizer, emojis were mapped to affective embeddings, images were normalized and resized to pixels, audio was transformed into spectrograms for processing via Cross-Modal BERT, and video sequences were segmented into 16-frame intervals per clip.**
>
> *After:* Noise reduction and normalization were used to keep parameters consistent across all modalities.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ 1] J6b people build it into a system  [ ] J7 mixed  [ ] none

**3. E051** · *Hyperedge:* llm word frequency

> *Before:* Then, we compare word frequency between both corpora.
>
> **Finally, we utilize a large reading performance dataset (DeveL) that includes data from children, adolescents, and adults to evaluate whether LLM word frequency better fits reaction times than childLex word frequency.**
>
> *After:* This procedure is similar to previously performed evaluations of measures of word frequency.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ 1] none

**4. E128** · *Hyperedge:* reverse increment · add · gpt 2 small surprisal · model

> *Before:* Adding cloze surprisal to a mixed-effects model that already contained GPT 2 Small word-level surprisal as a fixed effect produced a further significant ΔLL improvement on all three Provo measures (FFD GD TFD all pFDR<0.001).
>
> **The reverse increment, adding GPT 2 Small surprisal to a model that already contained cloze, was also significant on all three measures but smaller in magnitude on the first fixation duration (FFD GD TFD The two predictability sources thus carry partly distinct information, consistent with the view that human cloze norms reflect aspects of contextual expectation not fully captured by current neural surprisal estimates.**
>
> *After:* The Pearson correlation between cloze surprisal and GPT 2 Small word-level surprisal on the Provo items was indicating substantial but far from complete overlap.

[1 ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**5. E013** · *Hyperedge:* llm · ensure strictly adhere · evidence based cbt framework · without hallucinate clinical advice

> *Before:* (3) Technological advancement: given user frustrations with rigid, rule-based scripts, future chatbot development should carefully integrate large language models (LLMs).
>
> **Researchers must design studies to evaluate whether the adaptive, human-like conversational flows of LLMs can improve long-term engagement and efficacy, while ensuring that they strictly adhere to evidence-based CBT frameworks without hallucinating clinical advice. (4) Long-term follow-up: future trials should prioritize extended follow-up periods and test the integration of automated booster sessions to sustain therapeutic gains.**

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ 1] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**6. E066** · *Hyperedge:* transformer model self attention mechanism

> *Before:* Moreover, models based on the attention mechanism, particularly the Transformer, have shown excellent performance in multimodal sentiment recognition.
>
> **The Transformer model, with its self-attention mechanism, making it highly effective in multimodal sentiment analysis.**
>
> *After:* In recent years, the multi-head attention mechanism has further enhanced the model’s ability to examine relationships between features from different modalities, especially when dealing with complex interactions in speech, text, and image data.

[1 ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**7. E076** · *Hyperedge:* user llm mental health

> *Before:* The key screening item was used to classify participants into groups (“users of LLMs for mental health” vs “non-users”) for subsequent analyses.
>
> **Users of LLMs for mental health went on to complete closed- and open-ended questions about how (e.g., frequency of use, most-used model), why (e.g., motivations), and for what (e.g., topics and skills addressed) they used LLMs, as well as their perceptions of this use (e.g., usefulness, therapeutic alliance, favorable and unfavorable qualities).**
>
> *After:* Non-users completed a separate set of questions, including a free-text response to the idea of using LLMs for mental health.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ 1] none

**8. E124** · *Hyperedge:* llm · based chatbot · emerge · efficacious highly alternative icbt%2C40 · use population mental illness warrant careful regulatory oversight associate risk

> *Before:* The clinician side appears to be a particular lever here: large-scale data from an iCBT website suggest that clinician-prescribed iCBT is used substantially more than self-initiated access.
>
> **Engagement could be further increased through artificial intelligence augmentation: a 2026 RCT demonstrated that artificial intelligence–augmented iCBT achieved comparable efficacy with higher engagement and adherence than standard iCBT.39 Large language model–based chatbots are also emerging as an efficacious and highly used alternative to iCBT,40,41 although their use in populations with mental illness warrants careful regulatory oversight, given the associated risks.**
>
> *After:* Our finding of ENR’s superiority over OLS or other machine learning methods in this study aligns with prior comparisons favoring regularized regression in moderate-sized clinical datasets.

[ ] J1 shown to perform well  [ 2] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ 1] J6b people build it into a system  [ ] J7 mixed  [ ] none

**9. E083** · *Hyperedge:* llm based sud chatbot · should be regulate · medical device consumer tool

> *Before:* As a result, several specific regulatory gaps remain unaddressed.
>
> **These include: classification, as it remains unclear whether LLM-based SUD chatbots should be regulated as medical devices or consumer tools; privacy and secondary data use, given the lack of clear minimum standards for data storage, reuse, and transparency in anonymous AI-supported interventions; responsibility and liability, particularly when AI-generated advice is inaccurate or causes harm in non-clinical settings; post-deployment monitoring, including requirements for ongoing assessment of safety, bias, and performance; and safeguards for vulnerable and stigmatized populations, who face heightened risks when engaging with digital SUD tools.**
>
> *After:* Together, these gaps highlight the need for more SUD-specific regulatory guidance that clarifies expectations around data governance, accountability, and ongoing oversight, while recognizing the role of anonymous digital tools in substance use support.

[ ] J1 shown to perform well  [ ] J2 promising  [ 1] J3 errs, is limited or does harm  [1] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**10. E050** · *Hyperedge:* llm · can be · useful clinical psychiatry

> *Before:* Additionally, clinical diagnosis matching for patients with psychiatric problems, based on the history of present illness using an electronic health record fine-tuned Bidirectional Encoder Representations from Transformers (BERT) model, demonstrated performance comparable to that of residents and semidesignated psychiatrists.
>
> **Although these studies provide empirical evidence that LLMs can be useful in clinical psychiatry, little research has been conducted on their application for summarizing medical records and synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency.**
>
> *After:* Aligned with these expectations, we explore the potential use of LLMs to enhance psychiatric interviews.

[  1] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [1 ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**11. E127** · *Hyperedge:* assistance driver monitoring pipeline · language model · be integrate

> *Before:* What was once limited to rigid detection and fixed interventions is now evolving into flexible systems capable of reasoning, adaptation, and interaction.
>
> **Motivated by this rapid emergence of VLM/MLLM-enabled in-cabin sensing and assistance, we conduct this survey to consolidate scattered evidence into a coherent taxonomy and benchmarking-oriented view, clarifying how language models are being integrated into driver monitoring and assistance pipelines and what system-level trade-offs recur across studies.**
>
> *After:* To support transparency and reproducibility of this survey, the next section details our search strategy, screening procedure, and inclusion criteria used to identify and select the studies reviewed in this paper.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ 1] J6b people build it into a system  [ ] J7 mixed  [ ] none

**12. E020** · *Hyperedge:* recognize · epistemic risk llm confabulation variable consistency bias rhetorical persuasiveness

> *Before:* The SADAR addresses a theoretical gap, integrating the psychoanalytic/group-analytic tradition (transference, countertransference, and internal multiplicity) with the use of AI, without flattening complexity into procedures or delegating authority to technology.
>
> **We recognize the epistemic risks of LLMs—including confabulation, variable consistency, biases, and rhetorical persuasiveness—and propose practical mitigations: Treating AI as one voice among voices, prompting it with an explicitly stated symbolic function, triangulating outputs with theory and human supervision, and maintaining traceability of decisions.**
>
> *After:* LLMs do not hallucinate in the perceptual sense of the term; rather, they confabulate—producing internally coherent linguistic constructs that lack factual grounding.

[ ] J1 shown to perform well  [ ] J2 promising  [ 1] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ 1] J6a people adapt the model  [ 1] J6b people build it into a system  [ ] J7 mixed  [ ] none

**13. E106** · *Hyperedge:* aberrant case self ascribed state llm · self ascribed state be wildly untethered corresponding behavioural capacity control structure system · llm early appeal folk psychological explanatory role mentalise · fail · straightforward way

> *Before:* In a recent exercise, for example, Anthropic tasked a Claude instance nicknamed “Claudius” with running a real vending machine business in the Anthropic offices.
>
> **In addition to doing a very poor job of managing its accounts, Claudius claimed to have visited an address “in person” to handle restocking, and expressed an intention to deliver goods to customers itself wearing “a blue blazer and a red tie.” In such aberrant cases of self-ascribed states by LLMs, earlier appeals to the folk psychological explanatory role of mentalising LLMs fail in a straightforward way, insofar as the self-ascribed states are wildly untethered from any corresponding behavioural capacities or control structures of the system.**
>
> *After:* The challenge before us, then, is how to justify the utility of interpretation of LLMs in folk psychological terms without thereby committing to the thoroughgoing reality of all their self-ascriptions.

[ ] J1 shown to perform well  [ ] J2 promising  [1 ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**14. E145** · *Hyperedge:* chatgpt generated answer

> *Before:* Figure 2 shows significant differences in how young people and professional health participants evaluated the answers across the four variables.
>
> **For ChatGPT-generated answers, youth participants assigned all four variables nominally higher scores than professional health participants.**
>
> *After:* Before correction, differences were significant for Validation and Utility.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ 1 ] none

**15. E160** · *Hyperedge:* llm system · not inherently perform well

> *Before:* At each stage, AI may assist, but at each stage, someone needs to oversee safety, hold accountability, manage complexity, and ensure that the person receives a coherent and integrated experience.
>
> **This includes tasks that LLM systems do not inherently perform well: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.**
>
> *After:* The therapist is therefore not simply someone who supervises AI outputs from a distance but an individual who remains centrally involved in judgment, accountability, relationship-based work, and integration of the broader pathway of care.

[ ] J1 shown to perform well  [ ] J2 promising  [1 ] J3 errs, is limited or does harm  [ 1] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none /note: J4 is concluded from after

**16. E139** · *Hyperedge:* language model · able predict · next word · percent time · natural text corpus

> *Before:* Conversely, these data reveal that the language model not only produces a graded distribution of probability values but also is superior in its predictions to almost all individual participants.
>
> **Finally, the fact that the language model was able to predict the next word 31% of the time in a natural text corpus, and that this figure rose to over 60% when the model's top 10 predictions were considered, suggests that natural language may be more predictable than has previously been asserted.**

[1 ] J1 shown to perform well  [ 1] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**17. E098** · *Hyperedge:* mist · combine · deberta resnet · conversational emotion recognition

> *Before:* Table 1. Performance comparison on multimodal emotion recognition.
>
> **The comparison includes recent state-of-the-art methods: MemoCMT using cross-modal transformer-based feature fusion, MIST combining DeBERTa and ResNet for conversational emotion recognition, GS-MMC employing graph-structured multimodal fusion, SUMMER leveraging sparse mixture-of-experts with multimodal distillation, and a12390569r29 providing a comprehensive deep learning framework.**
>
> *After:* Table 2 summarizes the detailed characteristics of the three datasets used in our evaluation.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [1 ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**18. E019** · *Hyperedge:* result text string · be send · api · gpt

> *Before:* It entails that (in this case) a single patient talks to the social robot, after which a speech-to-text (S2T) process is triggered, relying on cloud-based recognition (Microsoft Azure Speech Services).
>
> **The resulting text-string is sent via the API to the GPT, which searches for relevant answers within the whitelisted web-based data sources detailed in Supplementary Material A. The returned answer is spoken out by the robot utilizing its text-to-speech (T2S, based on Amazon Polly speech synthesis services) and Furhat lip-sync speech services.**
>
> *After:* Diagram illustrating a communication system between a patient and a social robot.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ 1] none

**19. E039** · *Hyperedge:* llm rationale · accurately reflect · active fuzzy primitive versus ungrounded confabulation · rate symbolic contradiction

> *Before:* Empirical benchmarking demands strict operational criteria, in addition to high-level validation protocols.
>
> **In particular, future deployments should be assessed along seven orthogonal axes: epistemic alignment of reported confidence and empirical accuracy as measured by expected calibration error (ECE) and Brier scores; faithfulness of explanations as measured by whether LLM rationales accurately reflect the active fuzzy primitives vs. ungrounded confabulations; rate of symbolic contradictions as measured by how reliably cross-modal conflicts are surfaced; temporal stability penalty as measured by spurious high-frequency state fluctuations across contiguous windows; abstention accuracy as measured by the system’s ability to withhold attribution as signal quality degrades; user correction and repair rates as measured by the resolution efficacy of the reflexive dialog loop; and end-to-end execution latency as measured by edge vs. cloud reasoning tiers.**
>
> *After:* To demonstrate the practical implementation of this pipeline, let us look at a representative feasibility walkthrough over synchronized multimodal biosignal streams (e.g., continuous ECG, EDA, and behavioral logs).

[ ] J1 shown to perform well  [ ] J2 promising  [1 ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

**20. E005** · *Hyperedge:* enable detect · llm · context transition one therapeutic activity

> *Before:* In contrast to earlier‐generation machine learning–based programs, which demonstrate high reliability but require training with very large sets of human‐coded data, LLM‐based models can be trained using manuals and codebooks, and then refined through prompt engineering (Lenton‐Brym et al., 2025).
>
> **Early efforts to use this prototype highlighted the importance of examining larger exchanges to enable the LLM to detect context and transitions from one therapeutic activity to another. For instance, a therapist might shift from explaining a concept (i.e., psychoeducation) to reviewing related homework within the same session; without contextual information for cases in which each statement is reviewed independently, these two actions could be mislabeled as the same category.**
>
> *After:* Once validated at scale, automated fidelity rating tools, such as the AI Fidelity Rating System prototype, could provide near–real‐time feedback to clinicians (Lenton‐Brym et al., 2025).

[ ] J1 shown to perform well  [ ] J2 promising  [ 1] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ 1] J5 open  [ ] J6a people adapt the model  [ ] J6b people build it into a system  [ ] J7 mixed  [ ] none

