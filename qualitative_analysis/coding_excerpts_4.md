# Excerpts E121–E160 — coding form

**What you see.** Each card is one excerpt from one article. *Hyperedge*: the words the model worked with (groups separated by ·).
*Sentence*: where it comes from. *Before* and *After*: the sentences around it. The order is random and the community is hidden.

**What to code.** What the **sentence** says about the LLM that appears in the hyperedge. You may add information from the sentence before or
after if it is about the same LLM use; mark it `(before)` or `(after)`.

| Field | Question | Example of a code (invented) |
|---|---|---|
| Name | What is the LLM called? | ChatGPT; "an AI chatbot" |
| Role | What does it do, or what is done to it? Use a verb. | scores essays (not: "a scoring tool") |
| People | `users:` who uses, meets, builds or studies it, and where? `applied to:` whose texts, answers or data does it work on? | users: teachers, secondary school; applied to: students |
| Comparison | What is it compared with? | human raters |
| Judgement | Which benefits, risks or doubts are stated, and how firmly? | as strict as teachers, stated as a finding |

**Rules**
- A few words are enough. Stay close to the wording of the text.
- If the sentence does not say, write `-` (= not stated). Leave a field empty only if you have not coded it yet.
- Two different answers to one question: separate them with `;`.
- *People*: give only the part that is stated, for example only `applied to: patients`. If neither is stated, write `-`.
- Do not look up the article, and code the titles only after all 160 excerpts: 37 of the 80 titles belong to one of these articles.
- Do not group codes yet. Doubts and ideas go into *Note*.

## Example (made up, not part of the data)

**Hyperedge:** chatgpt score student essay · quick · overlook irony

> *Before:* We collected 200 essays from two secondary schools.
>
> **Sentence:** ChatGPT scored the students' essays quickly, but it overlooked irony in some texts.
>
> *After:* The teachers then discussed the scores in class.

- Name: ChatGPT
- Role: scores essays
- People: users: teachers (after), secondary school (before); applied to: students
- Comparison: -
- Judgement: quick, stated as a finding; overlooks irony in some texts, stated as a finding
- Note: the teachers do not score with it, but they work with its scores

*Why:* the sentence compares ChatGPT with nothing, so *Comparison* is `-`. It makes two judgements, so they are separated with `;`.

## Excerpts

---

### E121

**Hyperedge:** llm gpt 3 5 gpt 4

> *Before:* This work has investigated various aspects of how AI models understand and interact with human personality.
>
> **Sentence:** For instance, Peters and Matz23 demonstrated that LLMs like GPT-3.5 and GPT-4 can accurately infer individuals’ Big Five personality traits from social media posts, highlighting the potential of LLMs to analyze psychological dispositions.
>
> *After:* Zhang et al. evaluated LLMs’ ability to assess personality from asynchronous video interviews, finding that while LLMs can achieve validity comparable to task-specific AI models, they exhibit uneven performance across different traits.

- Name: llm gpt 3 5 gpt 4; LLM
- Role: individuals’ Big Five personality traits from social media posts; having a potential to analyze psychological dispositions.
- People: authors of other article
- Comparison: -
- Judgement: can perform certain tasks with high accuracy
- Note: -

---

### E122

**Hyperedge:** end · compute · color similarity · gpt 4 · follow complementary set input information

> *Before:* Specifically, we wanted to see to what extent the predictive power is driven by (i) direct sensory information, (ii) simple mathematical manipulations derived from the hex-code representation, and (iii) higher-order word associations.
>
> **Sentence:** To that end, we computed color similarity with GPT-4 based on the following complementary sets of input information that substitute the original hex-code values (see “Methods” and SI), (i) color pair images: images of color pairs were produced for each corresponding pair of color hex-codes, (ii) individual color terms: for each color hex-code we searched for a standard HTML color term that is as close as possible without imposing a one-to-one mapping between terms and codes (see “Methods”) to prevent reliance on specific hex-code manipulations (i.e., the model can no longer compute Euclidean distance between specific hex code values by converting them into perceptual color space coordinates), and (iii) sets of word associations that humans experience when a given color is observed: if the model indeed relies on such second-order information then we hypothesized that substituting the original stimuli with their indirect associations should still yield significant correlations (though possibly lower than the more accurate individual descriptors which is expected).
>
> *After:* Now, since such associations are difficult to extract from the training set of GPT-4, we elicited them directly from humans using a semantic mining framework known as STEP-tag23 whereby participants collaboratively describe stimuli using simple tags and evaluate tags provided by others (see “Methods” and SI).

- Name: GPT4 
- Role: computing color similarity
- People: authors of article
- Comparison: -
- Judgement: -
- Note: gpt is an element of larger computational pipeline

---

### E123

**Hyperedge:** context window llm

> *Before:* a11458034r11 have investigated a similar question, but using language model architectures which differ in how much of the context is considered, without including the transformer-based architecture nor performing reading simulations.
>
> **Sentence:** We emphasize that such investigation would require careful thinking on how to align the context window of the LLM with that of the model of reading simulation.
>
> *After:* Follow-up work may address such gap.

- Name: LLM
- Role: having a context windoe
- People: -
- Comparison: transformer-based models (indirect); model of reading simulation
- Judgement: -
- Note: LLM model as method/tool is compared to its alternatives; different aspects of use are disucssed

---

### E124

**Hyperedge:** llm · based chatbot · emerge · efficacious highly alternative icbt%2C40 · use population mental illness warrant careful regulatory oversight associate risk

> *Before:* The clinician side appears to be a particular lever here: large-scale data from an iCBT website suggest that clinician-prescribed iCBT is used substantially more than self-initiated access.
>
> **Sentence:** Engagement could be further increased through artificial intelligence augmentation: a 2026 RCT demonstrated that artificial intelligence–augmented iCBT achieved comparable efficacy with higher engagement and adherence than standard iCBT.39 Large language model–based chatbots are also emerging as an efficacious and highly used alternative to iCBT,40,41 although their use in populations with mental illness warrants careful regulatory oversight, given the associated risks.
>
> *After:* Our finding of ENR’s superiority over OLS or other machine learning methods in this study aligns with prior comparisons favoring regularized regression in moderate-sized clinical datasets.

- Name: LLM
- Role: being base for chatbot; emerging; use requires regulations and poses risks
- People: -
- Comparison: iCBT
- Judgement: LLM-based chatbots as an emerging family of moldels which are an effective alternative to existing ones; their use requires s warrants careful regulatory oversight, given the associated risks
- Note: -

---

### E125

**Hyperedge:** call · gpt 4 · api · python based backend · datum processing

> *Before:* Moreover, GPT-4’s large context window of up to 128K tokens and its 99.9% API uptime support consistent, multi-turn intervention dialogues.
>
> **Sentence:** Accordingly, we call the GPT-4 API on a Python-based backend for data processing and build the frontend with Gradio—using global variables and the State feature to track sessions and history, storing dialogue logs in a hash map, and deploying via the Gradio server for web access.
>
> *After:* Figure 4 illustrates its front−end interface, and we named it “Mind Guardian” to humanize the AI and reduce psychological distance.

- Name: GPT4
- Role: being called by an API
- People: -
- Comparison: -
- Judgement: -
- Note: a part of a larger computational pipeline

---

### E126

**Hyperedge:** additional knowledge previous suicide attempt · significantly increase · sensitivity gpt 4

> *Before:* Additional knowledge of the previous suicide attempt increased overall performance across clinicians (accuracy equals 0.75; sensitivity equals 0.59; specificity equals 0.86; precision equals 0.77).
>
> **Sentence:** Additional knowledge of the previous suicide attempts significantly increased sensitivity for GPT-4 but decreased accuracy, specificity, and precision (accuracy equals 0.64; sensitivity equals 0.84; specificity equals 0.51; precision equals 0.54).
>
> *After:* The interrater agreement between GPT-4 and each clinician also decreased to an average Cohen κ of 0.39 with the additional information of the previous suicide attempts.

- Name: GPT-4 
- Role: performing ML tasks
- People: -
- Comparison: with the same model but different input (percision, accuracy, sensitivity, specificity)
- Judgement: different input iincreased sensitivity but decreased accuracy, specificity, and precision
- Note: a deep description of input affects model performance

---

### E127

**Hyperedge:** assistance driver monitoring pipeline · language model · be integrate

> *Before:* What was once limited to rigid detection and fixed interventions is now evolving into flexible systems capable of reasoning, adaptation, and interaction.
>
> **Sentence:** Motivated by this rapid emergence of VLM/MLLM-enabled in-cabin sensing and assistance, we conduct this survey to consolidate scattered evidence into a coherent taxonomy and benchmarking-oriented view, clarifying how language models are being integrated into driver monitoring and assistance pipelines and what system-level trade-offs recur across studies.
>
> *After:* To support transparency and reproducibility of this survey, the next section details our search strategy, screening procedure, and inclusion criteria used to identify and select the studies reviewed in this paper.

- Name: language models
- Role: being integrated into driver monitoring and assistance pipelines
- People: authors of article
- Comparison: -
- Judgement: MLLM undergo a rapid emergence and development
- Note: -

---

### E128

**Hyperedge:** reverse increment · add · gpt 2 small surprisal · model

> *Before:* Adding cloze surprisal to a mixed-effects model that already contained GPT 2 Small word-level surprisal as a fixed effect produced a further significant ΔLL improvement on all three Provo measures (FFD GD TFD all pFDR&lt;0.001).
>
> **Sentence:** The reverse increment, adding GPT 2 Small surprisal to a model that already contained cloze, was also significant on all three measures but smaller in magnitude on the first fixation duration (FFD GD TFD The two predictability sources thus carry partly distinct information, consistent with the view that human cloze norms reflect aspects of contextual expectation not fully captured by current neural surprisal estimates.
>
> *After:* The Pearson correlation between cloze surprisal and GPT 2 Small word-level surprisal on the Provo items was indicating substantial but far from complete overlap.

- Name: GPT 2; Small surprisal
- Role: being added to a model (pipeline)
- People: -
- Comparison:  GPT 2; Small surprisal; their combination
- Judgement: adding  GPT 2 changes the output of the larger pipeline
- Note: LLM as a part of larger computational pipeline

---

### E129

**Hyperedge:** distribution target class provide demonstration reflect · suggest able recognize · llm · symptom transition

> *Before:* Specifically, gender alignment is defined as the proportion of in-context examples with the same gender as the query subject; age difference denotes the mean absolute age difference between demonstrations and the query subject; and label distribution represents the proportion of demonstrations whose labels match the query label.
>
> **Sentence:** The results show that including in-context examples with more similar label distributions to the target participant is beneficial: recall for the worsening state increases from 0.28 to 0.49, and recall for the less depressed class increases from 0.22 to 0.59 as label alignment improves, suggesting that LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution.
>
> *After:* Recall for the more depressed class also improves with age similarity (from 0.28 to 0.50), indicating that demographically closer examples may provide more relevant behavioral reference points, though this pattern does not hold for the less depressed class.

- Name: llm
- Role: recognition of symptom transitions
- People: -
- Comparison: recall, precision
- Judgement: LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution
- Note: excerpt supplies reach performance data

---

### E130

**Hyperedge:** our work · make · three contribution llm output · dsm diagnostic criterion · expert annotated training datum

> *Before:* Fine-tuning on the ReDSM5 dataset using GRPO yields consistent gains over supervised learning alone, with relative improvements exceeding 10% for mid-size models and weighted F1 scores above 0.60.
>
> **Sentence:** Our work makes three contributions: (i) we align LLM outputs with DSM diagnostic criteria through expert-annotated training data providing sentence-level symptom labels; (ii) we adapt GRPO to mental health assessment, enabling models to compare candidate interpretations and refine reasoning toward clinical consistency; and (iii) we show that generating structured reasoning improves classification across all model scales while providing transparency for clinical validation.
>
> *After:* Important limitations constrain immediate clinical application: training data remain modest (1,484 posts) and Reddit-specific, requiring validation across platforms and populations.

- Name: LLM
- Role: producing outputs; providing sentence-level symptom labels
- People: experts
- Comparison: expert-annotated tr
- Judgement: -
- Note: -

---

### E131

**Hyperedge:** modality model temporal dependency · use · transformer model · instead lstms

> *Before:* (none)
>
> **Sentence:** We compare our model with the following state of the art (SOTA) works where the audio, visual and text modalities are considered: (1) Late Fusion LSTM (LF-LSTM), where each modality uses an individual LSTM to extract global features followed by an MLP for unimodal decision, and the final prediction is obtained by weighted fusion; (2) Late Fusion Transformer (LF-TRANS) which is similar to LF-LSTM except that the Transformer models are used instead of LSTMs to model the temporal dependency for each modality; (3) EmoEmbs where three LSTMs are adopted to obtain the global features for each modality and generates modality-specific emotion embeddings through mapping the GloVe textual emotion embeddings to the non-textual modalities respectively, and finally the similarity scores between the emotion embedding and the global features are calculated and fused to get the final prediction; (4) MulT that employs six cross-modal attention modules for any two pairs of the three modalities, and then three self-attention modules to collect temporal information within each modality.
>
> *After:* Finally the concatenated features are passed through the fully-connected layers to make predictions; (5) BIMHA mainly consists of two parts: inter-modal interaction and inter-bimodal interaction, where the outer product is first used to represent three pairs of bimodal global features and then the bimodal attention is calculated via an extended multi-head attention mechanism; (6) CMHA where the core is connecting multiple multi-head attention modules in series, to model the interactions between two unimodal feature sequences first and then with the third one.

- Name: late dusion transformer (LF-TRANS)
- Role: being a benchmark to the model developed by authors
- People: authors
- Comparison: several SOTA works
- Judgement: -
- Note: -

---

### E132

**Hyperedge:** add symptom · bert sym f1 score 0%2e62 · be · close

> *Before:* For example, this would translate into a 1–2 point difference on the MADRS-S scale which would be considered a minimal difference and not clinically meaningful.
>
> **Sentence:** The F1 score is on par with which had an F1 of 0.52 on a sample of 6500. While our results were below the F1 score of 0.73 found with text categorisations that was achieved with a sample size of 69. Adding the symptoms the BERT-sym F1 score of 0.62 is closer to the 0.69 found by with TF-IDF, however in that study the text used was closer to the timepoint of the outcome, the outcome definition was different, and the data filtered based on no missing data.
>
> *After:* Furthermore, Gogoulou et al., used a different embedding procedure and classifier, which could have improved their results.

- Name: BERT sym
- Role: performing some tasks
- People: - 
- Comparison: unnamed benchmark: f1 score
- Judgement: - 
- Note: the excerpt compares model performance with other benchmarks

---

### E133

**Hyperedge:** harness large scale self supervised representation · propose system · integrate · two transformer based backbone wavlm audio encoding roberta text

> *Before:* (none)
>
> **Sentence:** To harness large-scale self-supervised representations, the proposed system integrates two transformer-based backbones: WavLM for audio encoding and RoBERTa for text encoding Figure 2. Although both follow the canonical “embeddings → stacked transformer” paradigm, In this paradigm, raw inputs are first mapped into dense vector representations using subword lookup embeddings for text and linear or convolutional feature projections for speech, followed by positional encodings to preserve sequence order Algorithm 2.
>
> *After:* The resulting embedding sequence is processed by a deep stack of Transformer layers, where multi-head self-attention captures long-range contextual interactions and position-wise feed-forward networks iteratively refine representations, supported by residual connections and normalization for stable optimization.

- Name: transformer; transformer based backbone; Roberta
- Role: being a base of a model; text encoding;  canonical “embeddings → stacked transformer” paradigm
- People: -
- Comparison: Roberta and WavLM
- Judgement: -
- Note: transformers are based of a model in a larger computational pipeline; principles of how roberta works are discussed

---

### E134

**Hyperedge:** document minilm l6 v2 sentence transformer model capable capture semantic similarity · use

> *Before:* (none)
>
> **Sentence:** The preprocessed posts were then passed to the BERTopic model following 6 steps: (1) transforming documents into numerical representations using all-MiniLM-L6-v2, a sentence transformer model capable of capturing semantic similarity between documents; (2) using Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensionality of input embeddings, preparing them for topic clustering; (3) applying Hierarchical Density-Based Spatial Clustering of Applications with Noise (HDBSCAN), a hierarchical clustering algorithm, to find the natural groupings or topic structure of the documents; (4) implementing sklearn’s CountVectorizer to convert the collection of documents to a matrix of token counts, namely a bag-of-words representation; (5) adding a c-TF-IDF representation to the BERTopic model, with additional BM-25 weighting to reduce frequent words in topic generation; and (6) fine-tuning the BERTopic representation by adjusting hyperparameters, including n_neighbors, n_components, min_dist, min_cluster_size, and min_samples.
>
> *After:* (none)

- Name: BERTopic model
- Role: NLP
- People: -
- Comparison: -
- Judgement: -
- Note: the excerpt describes a huge NLP pipeline involving bert transformer

---

### E135

**Hyperedge:** adjust · timing · user state preference · conversational agent rule based llm chatbot

> *Before:* Besides, some interventions, require smart home infrastructure, which may not be accessible to low-income or older caregivers.
>
> **Sentence:** In order to provide more background of our study, we group the technologies discussed in this paper into six components: (1) natural language processing (NLP): analyzes text (eg, notes, messages, and forum posts) to detect topics, symptoms, or risk; (2) recommender systems and personalization policies: select the “next best” tip, task, or content and adjust timing based on user state and preferences; (3) conversational agents: rule-based or large language model chatbots that deliver check-ins or guidance; (4) multimodal sensing: passive phone/wearable signals (eg, sleep, steps, and heart rate) optionally combined with brief ecological momentary assessments (EMA); (5) modeling approaches: classical machine learning such as logistic regression, random forests and deep learning, for example, recurrent/transformer networks used for prediction; and (6) explainability and deployment practices: methods that show why a model made a suggestion such as feature importance, saliency and operational safeguards (calibration, drift monitoring, and privacy).
>
> *After:* We use this taxonomy throughout the paper, such as research question (RQ) 1 (RQ1) addresses data and processing, RQ2 addresses personalization and monitoring, and RQ3 addresses explainability and clinical integration.

- Name: LLM chatbot aka conversational agebts
- Role: deliver check-ins or guidance
- People: -
- Comparison: -
- Judgement: -
- Note: the paper discusses different technologies (after); llm chatbots as one of 6 technologies

---

### E136

**Hyperedge:** system integration llm robot dialogue · follow

> *Before:* Understanding these relationships is essential for informing adaptive robot design and deployment strategies that are inclusive and responsive to diverse user needs.
>
> **Sentence:** Given these gaps, this study investigated the deployment of a SAR in a hospital geriatric unit, focusing on three main objectives (1) to assess changes in system performance and interaction success following the integration of an LLM into the robot’s dialogue system, comparing 2 experimental waves; (2) to examine the relationships between robot errors, interaction success, and user engagement, considering verbal, physical, and emotional dimensions; and (3) to explore how user characteristics relate to system performance and subjective evaluations of acceptability and usability.
>
> *After:* By combining quantitative measures of performance, engagement, and user ratings with qualitative analysis of participant perceptions, this study provides a real-world grounded perspective on the opportunities and challenges of SAR deployment in aging care contexts.

- Name: LLM
- Role: being integrated into robot's dialogue system; potentially improving performance in interactions
- People: users interacting with robots
- Comparison: -
- Judgement: -
- Note: -

---

### E137

**Hyperedge:** datum support compliance relevant protection law health insurance portability accountability act hipaa · pursue · llm

> *Before:* Policies related to data security should be strict and in line with relevant mental health data protection regulations.
>
> **Sentence:** Solutions such as developing on-device storage that does not require transmission of personal data or systems with robust cloud-based encryption, pursuing LLMs that support compliance with relevant data protection laws (eg, Health Insurance Portability and Accountability Act [HIPAA]), and responsibly aggregating and deidentifying mental health data to fine-tune and test models all help to protect confidentiality.
>
> *After:* Human mental health providers establish trusting relationships with those with whom they work and are obligated to ensure that the nature of the trusting provider-patient relationship does not lead to exploitation or harm.

- Name: LLMs
- Role: supporting compliance with data protection laws
- People: -
- Comparison: -
- Judgement: normative: authors argue about the necessity of data security policies (before) and list requirements to solutions
- Note: -

---

### E138

**Hyperedge:** chatgpt · chatgpt judge be not significantly correlate · be · inconsistent

> *Before:* Using some prompt engineering, we transcribed the human rules of the EPOC test regarding how it should grade different kinds of stories.
>
> **Sentence:** Convinced that it could do the job, “Code Interpreter” scored the different stories according to the human rules (Score 1 equals minimal story (usually a single sentence that combines elements from the title or elements provided) or off-topic to original story, well-constructed with many details, very good integration of the meaning of the title or the characters imposed in the instructions) but ChatGPT was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.
>
> *After:* Indeed, its scores (IV1:; IV2:) did not correlate well with those of the experimenters, and the correlations were not significantly different from zero correlation (from to 0.14; NS, see Table 4).

- Name: chatgpt
- Role: judging (evaluation); grading (before)
- People: -
- Comparison: with other chatgpt doing the same job
- Judgement: ghatgpt grading was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.
- Note: -

---

### E139

**Hyperedge:** language model · able predict · next word · percent time · natural text corpus

> *Before:* Conversely, these data reveal that the language model not only produces a graded distribution of probability values but also is superior in its predictions to almost all individual participants.
>
> **Sentence:** Finally, the fact that the language model was able to predict the next word 31% of the time in a natural text corpus, and that this figure rose to over 60% when the model's top 10 predictions were considered, suggests that natural language may be more predictable than has previously been asserted.
>
> *After:* (none)

- Name: language model
- Role: predicting the next word
- People: scientists
- Comparison: -
- Judgement: LLMs demonstrate higher predictive abilities than expected
- Note: -

---

### E140

**Hyperedge:** quantum quantum inspired language model · use · interference superposition entanglement · semantic correlation · algorithmic level

> *Before:* In this setting, understanding a semantic element would correspond to a specific configuration of phases and amplitudes in a multimode optical field, stabilized and updated by the circuit's dynamics.
>
> **Sentence:** While quantum and quantum-inspired language models already use interference, superposition, and entanglement for semantic correlations at the algorithmic level, photonic and quantum-photonic hardware offer a direct way to embed these representations intrinsically into the physics of computation, instead of emulating them on architectures not designed for such dynamic processes.
>
> *After:* From this perspective, an “embodied Artificial Intelligence” doesn't strictly need to mimic biological tissue.

- Name: quantum language models; quantum imspired language mdoels 
- Role: using use interference, superposition, and entanglement for semantic correlations at the algorithmic level
- People: -
- Comparison: -
- Judgement: -
- Note: -

---

### E141

**Hyperedge:** use · llm · chatbot · simulate behavior mental health client

> *Before:* Additionally, chatbots offer the advantage of being readily accessible platforms for simulated therapeutic interactions at any time.
>
> **Sentence:** In this study, we present Client101, a web-based conversational platform that uses LLMs as chatbots to simulate the behavior of mental health clients.
>
> *After:* We used 2 distinct prompt configurations to generate 2 types of virtual clients: one simulating the experience of depression and the other representing individuals coping with generalized anxiety disorder (GAD).

- Name: llm charbot; conversational platform
- Role: simulating the behavior of mental health clients
- People: mental health clients; authors
- Comparison: -
- Judgement: -
- Note: in the article the authors introduce a new LLM tool

---

### E142

**Hyperedge:** model bert · pre train general corpus · will have · predictive power

> *Before:* Beyond the issues discussed thus far, a10620349r25 point out that the isolated investigation of text data overlooks the likely interaction with non-text features such as the age of participants – a hypothesis supported by several other authors’ findings.
>
> **Sentence:** Hence, the main motives driving this research are (1) the open question of how to best combine automated text analysis with non-text features to optimize resource allocation in DMHIs, (2) the hypothesis that previous performances of word embeddings in DMHIs are limited by the subsequent classification models used, not the word embeddings themselves, and (3) the proposition that a BERT model pre-trained on a general corpus will have predictive power in the intervention setting as well.
>
> *After:* Joining the rising efforts of ML applications and automatization in the health sector, we tackle the problem of machine-learning-aided decision-making in E-mental health research.

- Name: bert
- Role: being pre-trained; having a predictive power
- People: -
- Comparison: other classification models
- Judgement: authors expect bert to have higher performance than differently designed older models
- Note: -

---

### E143

**Hyperedge:** average · gemini inference · year · extraversion 0%2e21 0%2e25 openness 0%2e19 disattenuate 0%2e29

> *Before:* For Gemini 1.5 Pro, correlations at T 0 ranged from ρ 0.06 (disattenuated ρ 0.08, Neuroticism) to ρ 0.18 (disattenuated ρ 0.21, Extraversion), while at T −1, correlations ranged from ρ 0.11 (disattenuated ρ 0.16, Neuroticism) to ρ 0.19 (disattenuated ρ 0.22, Extraversion).
>
> **Sentence:** When averaging Gemini inferences across years, Extraversion (ρ 0.21, disattenuated ρ 0.25) and Openness (ρ 0.19, disattenuated ρ 0.29) showed the strongest associations, with Agreeableness (ρ 0.13, disattenuated ρ 0.24), Conscientiousness (ρ 0.13, disattenuated ρ 0.17), and Neuroticism (ρ 0.11, disattenuated ρ 0.15) showing weaker but significant correlations.
>
> *After:* For GPT‐4o, correlations at T 0 ranged from ρ 0.11 (disattenuated ρ 0.15, Neuroticism) to ρ 0.18 (disattenuated ρ 0.28, Openness), while at T −1, they ranged from ρ 0.11 (disattenuated ρ 0.14, Conscientiousness) to ρ 0.21 (disattenuated ρ 0.25, Extraversion).

- Name: Gemini; gpt4 (after)
- Role: presumably being the object of research: big 5 of models
- People: -
- Comparison: gpt4(after)
- Judgement: -
- Note: -

---

### E144

**Hyperedge:** human participant llm

> *Before:* Analyzing LLM-derived psychological features within these categories allows us to examine whether the correspondence with human ratings varied across lexical classes.
>
> **Sentence:** We next assessed the degree to which the predictability of each psychological feature for AoA was similar or different between human participants and LLMs.
>
> *After:* We calculated Spearman's correlation coefficient between the words’ AoA and psychological features and the differences in these coefficients between humans and LLMs.

- Name: LLMs
- Role: rating (before) or being object of study
- People: human participants
- Comparison: with human participants
- Judgement: -
- Note: difficult to say whether llm was rating human participants or was rating something and being compared to human participants

---

### E145

**Hyperedge:** chatgpt generated answer

> *Before:* Figure 2 shows significant differences in how young people and professional health participants evaluated the answers across the four variables.
>
> **Sentence:** For ChatGPT-generated answers, youth participants assigned all four variables nominally higher scores than professional health participants.
>
> *After:* Before correction, differences were significant for Validation and Utility.

- Name: chatgpt
- Role: generating asnwers
- People: youth and professional health participants.
- Comparison: youth and professional health participants.
- Judgement: -
- Note: llm answers were rated by humans; llm output as research object

---

### E146

**Hyperedge:** llm vr cbt system

> *Before:* However, studies that integrate an LLM-RAG-supported virtual agent, VR-based academic stress contexts, and CBT procedures, and empirically examine this integration through a randomized controlled design, remain limited.
>
> **Sentence:** This study developed an LLM-VR-CBT system that integrates an LLM-RAG-supported virtual agent with VR-based academic stress contexts.
>
> *After:* Within a CBT framework, we preliminarily examined its short-term intervention effects on academic anxiety among university students.

- Name: LLM
- Role: being a part of LLM-VR-CBT system
- People: -
- Comparison: -
- Judgement: -
- Note: LLM is a part of a larger computational pipeline

---

### E147

**Hyperedge:** student user · content llm generated · trust

> *Before:* Indeed, evidence from Cohn et al. suggests that, after engaging with a pseudo-LLM, participants’ anthropomorphic beliefs predicted how trustworthy they found the LLM to be.
>
> **Sentence:** To be sure, students do report being aware that these systems can generate inaccurate content through hallucination; there are even instances where student users would have done better academically if they had trusted LLM-generated content more. But the problem remains: Students remain generally unaware of how often hallucination occurs, meaning that their trust in AI-generated content may be unfounded.
>
> *After:* We expect this challenge to become even greater as LLMs become further anthropomorphic, persuasive, and potentially even deceptive.

- Name: LLMs
- Role: generating inaccurate content; hallucinating
- People: students
- Comparison: -
- Judgement: can be unreliable but distrusting them can also decrease students' performance
- Note: LLMs perceived trustworthiness is dicussed in the excerpt (before; after)

---

### E148

**Hyperedge:** be ask draw would probably · chatgpt · picture polar scientist · picture · middle aged man big beard

> *Before:* A lot of the needed equipment and clothing is designed for men, and it is in general easier for men than women to be out on cruises and field work when it comes to sanitary conditions.
>
> **Sentence:** “(…) if you were to ask Chat GPT to draw you a picture of a polar scientist it would probably be a middle-aged man with a big beard and we're trying to get away from that you know, we're trying to make sure that maybe smaller women can understand that they can play an active role as well you know, that logistically that's always been a bit of a problem because when you start looking at survival suits and so on they tend to always be large sizes.” (Teacher 1)
>
> *After:* Staff at UNIS told us that they are actively trying to combat these stereotypes, making the student environment more inclusive.

- Name: chatgpt
- Role: drawing pictures
- People: teacher; female users
- Comparison: -
- Judgement: chatgpt can reproduce gender biases
- Note: -

---

### E149

**Hyperedge:** llm core architecture · language understanding generation task · revolve

> *Before:* Meanwhile, the PsychoGAT framework uses LLM to transform traditional scales into interactive novel formats, infer psychological characteristics through players’ behavioral data, and effectively reduce resistance to testing.
>
> **Sentence:** In the concept of combining LLM with projective tests, since language is the core of all psychological fields, and the core architecture of LLMs revolves around language understanding and generation tasks, SCT has greater data interpretability and potential to leverage NLP technology advantages compared to other projective methods that rely on ink blot or image interpretation.
>
> *After:* Intelligent Agent systems, by standardizing human-machine interaction, can solve the output instability problem of LLMs caused by prompt input variations.

- Name: LLM
- Role: being combined with projective tests; understanding language; performing generation tasks
- People: -
- Comparison: SCT
- Judgement: -
- Note: -

---

### E150

**Hyperedge:** bias cultural gender socioeconomic · llm · train dataset lack demographic diversity · may inadvertently reinforce

> *Before:* Privacy and confidentiality are paramount, as LLMs process highly sensitive mental health data.
>
> **Sentence:** Ensuring data security and adherence to privacy laws is essential to protect users’ personal information from misuse or breaches​. Another significant issue is algorithmic bias; LLMs trained on datasets lacking demographic diversity may inadvertently reinforce cultural, gender, or socioeconomic biases, potentially leading to inequitable mental health assessments​. This is particularly problematic in suicide prevention, where accurate assessments are critical.
>
> *After:* The ‘black box’ nature of LLMs presents another ethical challenge, as the opacity of AI decision-making can make it difficult for clinicians to trust these models or understand their outputs.

- Name: LLMs
- Role: being trained on datasets
- People: -
- Comparison: -
- Judgement: LLMs can have a bias and reinforce stereotypes and inequality potentially leading to inequitable mental health assessments​
- Note: -

---

### E151

**Hyperedge:** chatgpt · feel be help · little online therapist

> *Before:* For instance, PID16 commented “I talk to ChatGPT.
>
> **Sentence:** I'll admit it, I talk to ChatGPT sometimes. And honestly, that's pretty helpful for me” and PID12 similarly stated “This is really dumb, but I don't care, I guess,” before describing AI chatbots as “dull and stupid sometimes” yet “surprisingly helpful when you have nobody else to talk to.” Likewise, PID11 noted, “I message ChatGPT… it feels like it's my little online therapist, and that helps,” emphasizing that talking to an AI could feel more comfortable than confiding in someone they knew.
>
> *After:* These accounts illustrate that participants relied on AI tools as accessible, low-stakes conversational partners, even as they expressed some embarrassment about doing so.

- Name: Chatgpt
- Role: being an interlocutor, being helpful for a user
- People: user
- Comparison: -
- Judgement: user regards chatgpt helpful
- Note: research on human-llm interaction/percception in online therapy context

---

### E152

**Hyperedge:** generate · topic miscellaneous · bert natural language processing nlp model

> *Before:* Fig. 1 Flowchart illustrating the tweets abstraction and selection process.
>
> **Sentence:** BERTopic generated 16 topics related to the public perception and understanding of healthy ageing and the total prevalence of these 16 topics was 82.3%; the remaining 17.7% was from a topic that was omitted from the current results as the BERT natural language processing (NLP) model generates a Miscellaneous topic that groups all remaining (unfitted) tweets together.
>
> *After:* Thematic analysis grouped the 16 topics into three major themes.

- Name: BERTopic
- Role: generating topics
- People: -
- Comparison: -
- Judgement: -
- Note: -

---

### E153

**Hyperedge:** chatgpt launch november

> *Before:* Recently, a ChatGPT-based agent from OpenAI in California gained significant internet attention due to its ability to produce human-like text from varied prompts.
>
> **Sentence:** In fact, since its launch in November 2022, ChatGPT swiftly gained millions of users.
>
> *After:* Its ability to handle complex tasks and generate human-like language marks a breakthrough in artificial intelligence (AI) and natural language processing.

- Name: ChatGPT-based agent
- Role: being base for an agent; gaining attention of audience; producing human-like text from varied prompts
- People: -
- Comparison: -
- Judgement: authors acknowledge rapid growth of attention by the model
- Note: -

---

### E154

**Hyperedge:** can not detect accurately · emotion feeling human · chatgpt

> *Before:* Despite optimism for technological progress, students were aware of AI's current and foreseeable limitations.
>
> **Sentence:** Some remarked that ‘although AI therapists [can] be trained to be more human‐like, we aren't sure that it will be able to imitate human empathy … or understand our emotions’ and ‘ChatGPT cannot detect emotions and feelings of human accurately’, highlighting that even if AI can simulate empathy through well‐trained responses, it lacks the intrinsic human qualities that contribute to genuine emotional connection and empathetic understanding.
>
> *After:* Similarly, others noted that ‘therapists in the real world do their job better as they may have experiences similar to your own, and [are] living life just like you’, highlighting the sentiment that no amount of programming can replace the inherent human ability to empathise based on shared experiences, making AI feel detached and superficial in its support.

- Name: chatgpt
- Role: psychotherapeutic context use 
- People: users
- Comparison: -
- Judgement: users think that chatgpt may fail to accurately detect human emotions or feelings
- Note: -

---

### E155

**Hyperedge:** avhubert model variant · present · mcgurk syllable · record eight different talker

> *Before:* (none)
>
> **Sentence:** In the McGurk effect, pairing auditory “ba” with an incongruent visual “ga” results in a nonveridical percept (something other than “ba”). For AVHuBERT model variants presented with McGurk syllables recorded from eight different talkers, nonveridical responses were observed at a rate of 59% (Fig. 1; means across recordings and model variants).
>
> *After:* Human participants presented with the same stimuli reported nonveridical percepts at a similar rate (56%; from an unpaired t test with unequal variance).Fig.

- Name: avhubert
- Role: analyzing recordings
- People: human participants (after)
- Comparison: with human participants (after)
- Judgement: the avhubert has similar error rate as human participants
- Note: -

---

### E156

**Hyperedge:** use statistic compute happen · counting algorithm lexical frequency surprisal gpt 2 · algorithm cognitive claim underlie · not want make

> *Before:* Note that we use both computational models as normative models; tools to estimate how much information is in principle available from linguistic context (prediction) or parafoveal perception (preview) on a moment-by-moment basis.
>
> **Sentence:** In other words, we use these models much in the same way as we rely on the counting algorithms used to aggregate lexical frequency statistics: in both cases we are interested in the computed statistic (e.g., lexical surprisal or entropy, or lexical frequency) but we do not want to make any cognitive claim about the underlying algorithm that we happened to use to compute this statistic (e.g., GPT-2 for lexical surprisal, or a counting algorithm for lexical frequency).
>
> *After:* For more details on the exact choice, and relation to alternative metrics (e.g., GPT-3 or cloze probabilities) see Methods and Discussion.

- Name: gpt2
- Role: computing lexical surprisal
- People: authors of the article
- Comparison: -
- Judgement: -
- Note: -

---

### E157

**Hyperedge:** ai therapy group chatgpt

> *Before:* (none)
>
> **Sentence:** Overall, both the AI therapy group and the ChatGPT group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC.
>
> *After:* Changes in well-being scores were not significant in any group.

- Name: chatgpt
- Role: being used by a chatgpt group
- People: participants
- Comparison: therapy group: both it and chatgpt group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC
- Judgement: -
- Note: -

---

### E158

**Hyperedge:** gpt generated item · base diagnostic description · capture

> *Before:* For the BFI, facet-level alphas ranged from 0.41 to 0.85, with high reliability across the five broader factors.
>
> **Sentence:** The DSM-based model showed facet-level alphas of 0.40–0.65, with one exception: the obsessive-compulsive personality disorder facet, which showed At the broader level, cluster-level consistency was higher: Clusters A and B both showed, and Cluster C This pattern suggests that GPT-generated items based on diagnostic descriptions captured meaningful shared variance, particularly at the cluster level.
>
> *After:* In contrast, astrology-based facets showed weaker internal consistency, and cluster-level alphas for the four classical elements were lower.

- Name: gpt
- Role: generating items based on diagnostic descriptions
- People: -
- Comparison: -
- Judgement: positive: items generated by GPT captured meaningful shared variance, particularly at the cluster level.
- Note: -

---

### E159

**Hyperedge:** application llm mental health

> *Before:* LLMs would help address insufficient mental health care system capacity and provide efficient or personalized treatments.
>
> **Sentence:** Therefore, the application of LLMs in mental health is expanding across diverse domains.
>
> *After:* (none)

- Name: LLM
- Role: insufficient mental health care system capacity and provide efficient or personalized treatments.
- People: -
- Comparison: -
- Judgement: llm future potential capacities are discussed; positive expectations
- Note: -

---

### E160

**Hyperedge:** llm system · not inherently perform well

> *Before:* At each stage, AI may assist, but at each stage, someone needs to oversee safety, hold accountability, manage complexity, and ensure that the person receives a coherent and integrated experience.
>
> **Sentence:** This includes tasks that LLM systems do not inherently perform well: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.
>
> *After:* The therapist is therefore not simply someone who supervises AI outputs from a distance but an individual who remains centrally involved in judgment, accountability, relationship-based work, and integration of the broader pathway of care.

- Name: LLM
- Role: liaising with referrers; integrating collateral information; coordinating with general practitioners or psychiatrists; making differential judgments in complex assessments; and deciding when escalation, transfer, or shared care is required.
- People: -
- Comparison: -
- Judgement: sceptical: authors suggest that LLMs do not inherently perform well in such tasks
- Note: -

