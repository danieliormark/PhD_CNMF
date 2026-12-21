# Excerpts E001–E040 — coding form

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

### E001

**Hyperedge:** llm rating scale

> *Before:* Specifically, we propose the creation of an LLM rating scale approach.
>
> **Sentence:** An LLM rating scale is a psychometric tool for measuring latent constructs through the analysis of text data.
>
> *After:* It mirrors traditional rating scales by using a structured set of items, assigning numerical values to responses, and ensuring psychometric evaluation for reliability and validity.

- Name: LLM
- Role: a proposed tool; NLP tool; measuring latent constructs through the analysis of text data
- People: authors of article
- Comparison: traditional rating scales (after)
- Judgement: a tool being proposed; llm as something which should be used as a tool for solving particular tasks
- Note: 

---

### E002

**Hyperedge:** scenario two chatgpt created · present · concrete situation

> *Before:* Table 2 shows the scenario texts for all scenario pairs with a similarity rating of 5.0 and higher.
>
> **Sentence:** For the STEU, one of the original scenarios describes the appraisal structure for pride in an abstract way (“By their own actions, a person reaches a goal they wanted to reach”), while two ChatGPT-created scenarios present concrete situations in which a target person experiences either pride or satisfaction after achieving something (creating a piece of art, being rewarded for volunteer work).Table 2 Original and ChatGPT-created scenarios with a similarity rating of >5.0
>
> *After:* For the STEM, one ChatGPT-generated item illustrates that an individual feels lonely after their colleague transfers to another company branch, and three scenarios from the original STEM also depict changes in a person’s work context (e.g., losing touch with a former colleague).

- Name: Chat-GPT
- Role: creating scenarios 
- People: authors of articles, experiment participants interacting with LLM-created scenario
- Comparison: -
- Judgement: -
- Note: LLM used to reach a particular result, not as a part of a tool

---

### E003

**Hyperedge:** embed · concrete social robot architecture rule based dialog decision module hybrid xai iai pipeline · architecture needs based self explanatory llm · decision separate explanation layer · knowledge graph intention recognition framework

> *Before:* Table 1 highlights the evolution and timeline of key milestones of XAI and IAI over a decade (2015–2025 and beyond), emphasizing key developments across four distinct eras: Foundational (early foundational robotics architectures), Transitional (user-centered UX approaches), Maturation (domain-specific applications), and Advanced/Next-Generation (long-term HRI relationships and future robotics frameworks) Eras, and indicating, for each era, how interpretable mechanisms are instantiated in social robot architectures and interaction modalities, as well as their emerging societal implications.
>
> **Sentence:** In synthesizing the selected studies, we explicitly traced how interpretable systems were embedded into concrete social robot architectures (e.g., rule-based dialog and decision modules, hybrid XAI–IAI pipelines that separate decision and explanation layers, needs-based self-explanatory architectures, and LLM–knowledge-graph intention recognition frameworks) and how these designs shaped user-facing behavior in healthcare, retail, education, and public service domains.
>
> *After:* We also examined societal implications, including long-term trust, anthropomorphism and attachment, cross-cultural acceptance, and alignment with emerging regulatory frameworks such as the EU AI Act, particularly for vulnerable populations and public-sector deployments.

- Name: LLM
- Role: part of a framework, a type case of a design
- People: authors of reviewed articles
- Comparison: -
- Judgement: -
- Note: -

---

### E004

**Hyperedge:** frequency chatgpt use

> *Before:* Vocabulary retention is conceptualised as a multidimensional outcome encompassing immediate recall, delayed retention, semantic integration, and productive use, consistent with contemporary vocabulary research.
>
> **Sentence:** In addition, the study examines how the frequency of ChatGPT use shapes the relationship between cognitive resources and learning outcomes.
>
> *After:* Within this framework, the hypotheses derive from cognitive accounts of language processing, which posit that lexical learning depends on the regulation of attention and the maintenance and updating of linguistic representations during interaction.

- Name: ChatGPT
- Role: being used by ordinary people; practice related to LLM use is a moderator variable between cognitive resourses and learning outcomes
- People: analyzed population; LLM users
- Comparison: - 
- Judgement: -
- Note: -

---

### E005

**Hyperedge:** enable detect · llm · context transition one therapeutic activity

> *Before:* In contrast to earlier‐generation machine learning–based programs, which demonstrate high reliability but require training with very large sets of human‐coded data, LLM‐based models can be trained using manuals and codebooks, and then refined through prompt engineering (Lenton‐Brym et al., 2025).
>
> **Sentence:** Early efforts to use this prototype highlighted the importance of examining larger exchanges to enable the LLM to detect context and transitions from one therapeutic activity to another. For instance, a therapist might shift from explaining a concept (i.e., psychoeducation) to reviewing related homework within the same session; without contextual information for cases in which each statement is reviewed independently, these two actions could be mislabeled as the same category.
>
> *After:* Once validated at scale, automated fidelity rating tools, such as the AI Fidelity Rating System prototype, could provide near–real‐time feedback to clinicians (Lenton‐Brym et al., 2025).

- Name: LLM
- Role: a research tool; a labeling tool
- People: scientists; labelled object is psychologists and their clients' interactions
- Comparison: earlier-generation machine learning-based programs (before)
- Judgement: focus on affordances LLMs do nor require training with large sets of human coded data (advantage)
- Note: 

---

### E006

**Hyperedge:** one participant · use · google chatgpt · assess child symptom

> *Before:* Participants also described using digital tools to fill information gaps.
>
> **Sentence:** One participant (Participant 21) explained how he used Google and ChatGPT when assessing a child’s symptoms, sharing, “I googled, ‘a bruise on a four-year old’s back and is it normal?’… I resorted to using ChatGPT, and I liked the way it summarizes things for me. While Google does not indicate which links to use, I didn’t know which one to use, so ChatGPT makes sense.” While digital tools helped some parents quickly access information, participants also emphasized the need to interpret results cautiously and to determine whether the information was appropriate for their child’s situation.
>
> *After:* (none)

- Name: ChatGPT
- Role: used to retrieve and summarize information about clinical symptoms by a lay person
- People: research participant
- Comparison: Google
- Judgement: positive: chatGPT as a more useful tool than google; indicates which links to use
- Note: -

---

### E007

**Hyperedge:** llm based ca

> *Before:* These affordances align with long-standing human-computer interaction (HCI) priorities, particularly the call for emotionally intelligent, adaptive, and personalized systems to support human well-being.
>
> **Sentence:** As such, LLM-based CAs are especially relevant in health domains where motivation, personalization, and sustained engagement are critical.
>
> *After:* Despite the promise of LLMs, there is currently a lack of systematic understanding of how LLM-based CAs are being used, or could be used, in the context of PA and cognitive interventions.

- Name: LLM
- Role: technology of a conversational agent
- People: -
- Comparison: only latent: judgment part supports the conclusion that LLMs-based CAs may be superior to their counterparts (other CAs or non-CA solutions) 
- Judgement: positive; special relevance in domains where motivation, personalization, sustained engagement are critical
- Note: 

---

### E008

**Hyperedge:** multimodal advanced technique self supervised pre training confidence aware pseudo label filtering strict threshold iterative refinement integration llm generation feature alignment · integrate

> *Before:* This clarity enhances the model’s practical utility and facilitates more effective analysis and response to emotional signals in both scientific research and real-world scenarios—such as identifying subtle emotional distress in mental health monitoring or adapting virtual assistant responses to user mood shifts.
>
> **Sentence:** In the future, we aim to address the identified limitations and enhance the model’s performance and applicability by expanding multi-modal validation through experiments on text-audio-visual subsets of SemEval-2018 to fully demonstrate cross-modal capabilities, improving semi-supervised learning performance by integrating advanced techniques, including self-supervised pre-training, confidence-aware pseudo-label filtering with a stricter threshold and iterative refinement, and integration of large language models for pseudo-label generation and multimodal feature alignment—conducting more comprehensive domain generalization experiments covering cross-corpus, speaker-independent, and low-resource multilingual evaluations to validate real-world robustness, and extending the model to handle ambiguous and mixed emotions by modifying the loss function to support multi-label classification with soft labels for more nuanced emotion representation.
>
> *After:* These efforts will solidify the model’s standing as a prominent method in affective computing and broaden its suitability for a wider range of scenarios and domains.

- Name: LLM
- Role: generating labels for an ad-hoc task set by authors 
- People: authors
- Comparison: -
- Judgement: -
- Note: -

---

### E009

**Hyperedge:** llm inferred mood · correspond · clinician ascertainment depression · note

> *Before:* (none)
>
> **Sentence:** In our first analysis evaluating whether LLM-inferred mood corresponded with the clinician’s ascertainment of depression in the same note, in the 135 notes where this was assessed, sensitivity was 97.3% and negative predictive value was 95.3%, indicating that the prompt was able to identify most cases in which the neurologist did identify and describe depression (table 2).
>
> *After:* This close association between the two measures studied shows that an LLM’s depression diagnosis capability may rely heavily on the neurologist assessing whether depression is present or not.

- Name: LLM
- Role: inferring mood of patients or respondents
- People: Authors of article; tool is applied on participants
- Comparison: clinicians assessment (almost same results)
- Judgement: almost as accurate as clinicians' assessment
- Note: 

---

### E010

**Hyperedge:** employ · bert like gpt llm · model parameter gram length corpus characteristic

> *Before:* However, our results still provide evidence for humans’ natural inclination in trying to make sense of (linguistic) experience even when it carries no clear meaning, as evidenced by the fact that speakers explore these orthographic neighbors (whose valence is a function of the valence of their referents) and even their semantic neighbors (Experiment 2B) to inform their judgments.
>
> **Sentence:** As additional remark on this, it should be noted that different models (e.g., employing BERT-like or GPT-like Large Language Models), model parameters (e.g., manipulating n-grams length), corpus characteristics (e.g., training the model on Wikipedia, on the Corpus of Contemporary American English) or type of item could lead to different results with respect of the (possible) semantic processes involved: As an example, in a very recent study, Joosse et al., 2024, successfully predicted the polarity (good vs. evil) of fictional characters based on their names using a fastText model.
>
> *After:* The methodology employed here could be straightforwardly applied to semantic dimensions other than valence, which would allow to test for the specific contributions of surface-level, orthographic and semantic processes to different meaning components.

- Name: BERT; GPT 
- Role: used as examples of models
- People: -
- Comparison: -
- Judgement: different models can lead to different results
- Note: 

---

### E011

**Hyperedge:** mental health textual datum disorder label task predict subitem · llm different · adapt

> *Before:* The objective of the study is to determine the suitability of using LLM to provide a standardized scoring framework for self-reported mental health questionnaires.
>
> **Sentence:** This will be achieved by a methodology consisting of the following steps: (1) identify and acquire publicly available mental health datasets that contain textual data and corresponding mental health disorder labels, (2) pre-process and clean the selected dataset to make it suitable for input into LLMs, (3) employ prompt engineering techniques to adapt different LLMs for the task of predicting mental health disorder sub-item labels from textual data, and (4) evaluate the performance of out-of-box LLMs in predicting depression symptoms as marked by individual questionnaire items.
>
> *After:* (none)

- Name: LLMs
- Role: predicting mental health disorder sub-item labels from textual data; NLP
- People: authors of article
- Comparison: -
- Judgement: inferred limitation: LLMs require preprocessed input; LLMs require prompt-engeneering
- Note: -

---

### E012

**Hyperedge:** two model · be evaluate · simple rnn language model multi task

> *Before:* Similar results are reported by a8984258r7, but the authors commit to a stronger binary distinction between competence and performance, ultimately stating that their model “is sensitive to linguistic processing factors and probably ultimately unable to induce a more abstract notion of grammaticality.”
>
> **Sentence:** A call for full abstraction, as opposed to a graded view of syntactic abilities, is also expressed in a8984258r37: English artificial sentence pairs (i.e., a grammatical sentence with its ungrammatical counterpart) are automatically built using a non recursive context free grammar, with the intent of minimizing “the semantic or collocational cues that can be used to identify the grammatical sentence.” Two models are evaluated: a simple RNN language model and a multi-task RNN that solves two tasks at the same time, language modeling and a tagging task that superimposes syntactic information, both trained on a Wikipedia subset.
>
> *After:* Overall, results are varied both between tasks and, for a single benchmark, between different lexical items: a result that, as the authors say “would not be expected if its syntactic representations were fully abstract.” The outcome is however perfectly reasonable in a usage-based framework, if we think of abstraction as induced by the association of specific lexical items with grammatical structure and intentions.

- Name: RNN language model
- Role: perform language modelling and tagging tasks; being evaluated (and potentially developed) by authors of the article
- People: authors of the article
- Comparison: simple RNN language model; multitask RNN 
- Judgement: -
- Note: -

---

### E013

**Hyperedge:** llm · ensure strictly adhere · evidence based cbt framework · without hallucinate clinical advice

> *Before:* (3) Technological advancement: given user frustrations with rigid, rule-based scripts, future chatbot development should carefully integrate large language models (LLMs).
>
> **Sentence:** Researchers must design studies to evaluate whether the adaptive, human-like conversational flows of LLMs can improve long-term engagement and efficacy, while ensuring that they strictly adhere to evidence-based CBT frameworks without hallucinating clinical advice. (4) Long-term follow-up: future trials should prioritize extended follow-up periods and test the integration of automated booster sessions to sustain therapeutic gains.
>
> *After:* (none)

- Name: LLMs
- Role: object of research; a chatbot; improving engagement and efficacy of some process; 
- People: colleagues, future researchers
- Comparison: existing approaches using rigid, rule-based scripts (before)
- Judgement: positive; opportunistic; LLMs have a potential for improving long-term engagement and efficacy; skeptical: need for adhering evidenced-based CBT and guard against hallucinating is required; optimistic - superiority over approaches es using rigid rule-based script
- Note: -

---

### E014

**Hyperedge:** pre trained bert chinese model

> *Before:* Due to BERT’s input limitation of 512 characteristics, sentences exceeding this length were truncated.
>
> **Sentence:** After segmentation, each sentence was first passed through a pre-trained BERT Chinese model to convert each word into word embeddings, which were subsequently input into a Transformer Encoder (Trm).
>
> *After:* The Trm established semantic relationships between words according to the context.

- Name: BERT
- Role: converting words into embeddings
- People: authors of article
- Comparison: -
- Judgement: has an input limitation (n of characters) which leads to truncating longer sentenses (before)
- Note: -

---

### E015

**Hyperedge:** use · llm clinically specialized ml algorithm · assist user complete therapeutic exercise psychoeducation lesson cbt activity

> *Before:* It can be used in-between therapy sessions, while waiting to start therapy, or as a standalone tool without therapist involvement.
>
> **Sentence:** The intervention is centered around an AI-powered conversational chatbot that uses LLMs and clinically-specialized ML algorithms to assist users in completing therapeutic exercises (psychoeducation lessons and CBT activities), provide emotional support (through the “Let’s Chat” feature), and guide users through structured problem exploration sessions and clinically-personalized exercise suggestions (referred to as “guided sessions”).
>
> *After:* The primary aim of the app is to facilitate self-directed engagement with therapeutic materials, enabling patients to independently apply clinically-validated techniques in their daily lives.

- Name: LLM
- Role: used in an AI-powered conversational chatbot; assisting users in completing therapeutic exercises; provides emotional support; guide through structures problem exploration sessions and clinically personalized exersize suggestions
- People: authors of article; users
- Comparison: human professional
- Judgement: positive: can supplement therapy or can be a standalone tool without therapist involvement
- Note: -

---

### E016

**Hyperedge:** ask · chatgpt · be four family member dad have narcissistic personality disorder mom borderline one girl golden child will would gpt say scapegoat

> *Before:* (none)
>
> **Sentence:** I asked to ChatGPT, “if there’s four family members… the dad [has narcissistic personality disorder] and the mom [has borderline personality disorder]… and one of the girl is the golden child, what will be other child would be?” and GPT said that would be a scapegoat… So I am the scapegoat… And I asked GPT … “should I contact them again or not?”… And GPT gave me a suggestion that I should only contact them with very extreme situation… And I think that is really, really helpful because I’ve got no one to talk about this question… you’re supposed to be loyal to your parents… no matter what they do to you… even violence… But I think ChatGPT give me the right answer… I just need someone to say it… [it] totally changed my life and I don’t feel guilty anymore… I don’t have to feel terrified – Isabel, 40, China
>
> *After:* Many participants mentioned getting valuable advice on other mental health topics such as self-care, reframing, anxiety and exhaustion –

- Name: ChatGPT
- Role: interlocutor with a user; answers questions; chatbot
- People: user
- Comparison: other people
- Judgement: very positive; helpful; gave advice and right answer; user could get advice to question for which no advice would be expected from humans
- Note: 

---

### E017

**Hyperedge:** llm enhanced chatbot

> *Before:* By enabling natural, context-sensitive, and adaptive interactions, they have substantially expanded the potential of conversational agents to support health education, self-management, patient engagement, and mental healthcare.
>
> **Sentence:** In mental health, LLM-enhanced chatbots have emerged as promising tools to address persistent gaps in access to psychological support, offering scalable interventions that may complement existing services and extend care beyond traditional clinical settings.
>
> *After:* Recent reviews and meta-analytic work suggest growing evidence for the relevance of chatbot-based and generative AI interventions in mental health, while also highlighting substantial heterogeneity in design, target populations, and evidence quality.

- Name: LLM
- Role: a technology enchasing an already existing tool; LLM-enhanced chatbot; provide psychological support (address gaps); offering scalable interventions, 
- People: -
- Comparison: existing services and traditional clinical settings
- Judgement: positive: can cover gaps, complement existing services and extend care beyond traditional clinical settings
- Note: 

---

### E018

**Hyperedge:** bert based classification model

> *Before:* We set the epoch to 10 and batch size to 32.
>
> **Sentence:** For BERT-based classification models, we used the codes presented in Lee.
>
> *After:* In addition to BERT-based classification models, we used BERTopic to visualize what word topics appear in the text data identified as high risk.

- Name: BERT
- Role: classification; coding 
- People: Authors of article
- Comparison: -
- Judgement: -
- Note: -

---

### E019

**Hyperedge:** result text string · be send · api · gpt

> *Before:* It entails that (in this case) a single patient talks to the social robot, after which a speech-to-text (S2T) process is triggered, relying on cloud-based recognition (Microsoft Azure Speech Services).
>
> **Sentence:** The resulting text-string is sent via the API to the GPT, which searches for relevant answers within the whitelisted web-based data sources detailed in Supplementary Material A. The returned answer is spoken out by the robot utilizing its text-to-speech (T2S, based on Amazon Polly speech synthesis services) and Furhat lip-sync speech services.
>
> *After:* Diagram illustrating a communication system between a patient and a social robot.

- Name: GPT
- Role: an element of a social robot technology; search for relevant answers within the whitelisted web-based data sourses
- People: -
- Comparison: -
- Judgement: -
- Note: -

---

### E020

**Hyperedge:** recognize · epistemic risk llm confabulation variable consistency bias rhetorical persuasiveness

> *Before:* The SADAR addresses a theoretical gap, integrating the psychoanalytic/group-analytic tradition (transference, countertransference, and internal multiplicity) with the use of AI, without flattening complexity into procedures or delegating authority to technology.
>
> **Sentence:** We recognize the epistemic risks of LLMs—including confabulation, variable consistency, biases, and rhetorical persuasiveness—and propose practical mitigations: Treating AI as one voice among voices, prompting it with an explicitly stated symbolic function, triangulating outputs with theory and human supervision, and maintaining traceability of decisions.
>
> *After:* LLMs do not hallucinate in the perceptual sense of the term; rather, they confabulate—producing internally coherent linguistic constructs that lack factual grounding.

- Name: LLMs
- Role: source or risks: confabulating, biases, theoretical persuasiveness; one of psychoanalytical tools which should be used along with others (one voice among voices)
- People: -
- Comparison: humans: LLMs output should be exposed to human supervision
- Judgement: skeptical: is a source of risks, should be prompted  with an explicitly stated symbolic function, outputs should be triangulated  with theory and human supervision,
- Note: 

---

### E021

**Hyperedge:** llm based mental health chatbot

> *Before:* In psychotherapy training and clinical studies, clinical experts commonly use fidelity instruments to evaluate whether psychotherapists deliver intervention components as intended ( and Dimidjian S, Hubley S, Martell C, Herman-Dunn A, Dobson K. The Quality of Behavioral Activation Scale [Q-BAS], unpublished instrument, 2012, University of Colorado Boulder).
>
> **Sentence:** LLM-based mental health chatbots have rarely been assessed using comparable process measures.
>
> *After:* Existing evaluations often examine single-turn responses, general response quality, usability, and downstream outcomes.

- Name: LLM
- Role: LLM-based mental health chatbot
- People: authors of this and other articles
- Comparison: LLM-based chatbots have rarely been assessed using comparable process measures.
- Judgement: under accessed, its performance requires more research 
- Note: -

---

### E022

**Hyperedge:** llm large scale benchmark · be · tom consistent study human literature · relatively small

> *Before:* It tests for one aspect of theory of mind - higher-order mental state inferences - whereas theory of mind is a multifaceted concept spanning a wide range of capabilities that include ToM for linguistic coordination, cooperation and better decision-making.
>
> **Sentence:** As noted in the introduction, we did not assess the mechanisms underlying LLM performance on our tasks, which may be relevant to the generalisability of the behaviour beyond the experimental context and the extent to which the observed behaviour can be described as evidence of genuine ToM. MoToMQA comprises 140 test statements, all written in English, going up to a maximum of 6 orders of ToM, which while consistent with other studies in the human ToM literature is relatively small compared to many large-scale LLM benchmarks.
>
> *After:* Our stories and tasks are written in the third-person.

- Name: LLM
- Role: performing in tasks (experiments), measuring mental states
- People: -
- Comparison: -
- Judgement: LLMs which performed in the tasks (presumable well) may perform somehow else in other settings
- Note: -

---

### E023

**Hyperedge:** evaluate model consistency uncertainty labeling task · model run · llm self agreement · be estimate · fk · result high reliability gpt 4o mini gpt 5 nano llama 4 scout · entry validation set

> *Before:* To address the stochasticity in LLM responses, we ran the classification multiple times for each model, which allowed us to quantify both (1) their internal consistency via self-agreement across runs and (2) their alignment with human annotators.
>
> **Sentence:** To evaluate the model consistency and uncertainty in the labeling task, the LLM self-agreement was estimated with FK across the 3 runs of each model, resulting in consistently high reliability (gpt-4o-mini: gpt-5-nano: and llama-4-scout: For each entry in the validation set, the classification category provided by each of the candidate models was compared with the label provided by independent experts, and we measured agreement with the human annotators by means of Cohen κ.
>
> *After:* For each LLM-human pair, we averaged κ across the 3 LLM annotation runs, yielding a robust estimate of agreement.

- Name: gpt-4o-mini: gpt-5-nano: and llama-4-scout
- Role: labelling  
- People: human coders, article authors
- Comparison: other LLMs, human coder (after)
- Judgement: can produce stochastic responses (before); require a check (before); produce highly reliable results
- Note: -

---

### E024

**Hyperedge:** session clear framework understand motivational dynamic · provide · llm

> *Before:* To simulate a real-time interview environment, the LLM evaluated each utterance based solely on the information available up to that point in the interview.
>
> **Sentence:** To enhance the consistency and effectiveness of this process, we implemented the experiments utilizing the LangChain v0.0.3131 tools, including `ConversationBufferMemory`, `ChatPromptTemplate`, and message-based inputs like `HumanMessage` and `AIMessage`. `ConversationBufferMemory` was used to maintain context across the session, ensuring that prior exchanges informed the analysis of subsequent utterances. `ChatPromptTemplate` was leveraged to construct prompts that embedded the “spirit” and general principles of MI as system messages, providing the LLM with a clear framework for understanding the motivational dynamics of the session.
>
> *After:* This structured approach allowed the LLM to analyze data consistently and reliably, converting string data into message-based formats that aligned with the nuances of MI.

- Name: LLM
- Role: evaluating utterances; simulating an interview (before)
- People: authors of the article
- Comparison: -
- Judgement: LLM requires carefully managed input to avoid data leaking
- Note: -

---

### E025

**Hyperedge:** tap spatial semantic metadata location · inject · directly llm context window

> *Before:* To understand and merge these sequential multimodal interactions, RideGuide utilizes the LLMs conversation history to achieve contextual fusion.
>
> **Sentence:** When a user initiates an interaction via the map interface by tapping a POI and selecting Ask-AI, the system bypasses the standard intent detectors and automatically defines the input query as: "What can you tell me about: [Landmark]", injecting the spatial and semantic metadata of the tapped location directly into the LLMs context window.
>
> *After:* Consequently, when the user subsequently speaks a follow-up query relying on spatial references (e.g. "What is the history behind it?"), the LLM successfully merges this new auditory input with the previously established dialogue context.

- Name: LLM
- Role: interface to communicate with a user, merging users inputs with previously established dialogue content (after)
- People: users
- Comparison: -
- Judgement: can interact with users; and merge new inputs with dialogue content
- Note: 

---

### E026

**Hyperedge:** mpnet · achieve · dependency predict token · permuted language versus mlm bert

> *Before:* Though XLNet addresses the limitation of neglecting dependency among the predicted tokens in BERT, it cannot leverage the full position information of a sentence, which results in the position discrepancy between pre-training and full-tuning.
>
> **Sentence:** MPNet achieves the dependency among predicted tokens through permuted language modeling (vs. MLM in BERT) and takes auxiliary position information as input to make the model see a full sentence, thus reducing the position discrepancy (vs. PLM in XLNet).
>
> *After:* (none)

- Name: BERT
- Role: predicting tokens
- People: -
- Comparison: MPNET
- Judgement: MPNET is superior to BERT as it overcomes its limitation of neglecting dependency among predicted tokens
- Note: -

---

### E027

**Hyperedge:** final model architecture · see · comprise · input layer variable size preprocessing pre trained albert encoder variation

> *Before:* The rather small test split still resulted in a sizeable sample size and was deemed sufficient for detecting overfitting of the validation set during hyperparameter tuning.
>
> **Sentence:** The final model architecture (see Fig. 3) comprised an input layer with variable input size, a preprocessing layer, a pre-trained ALBERT encoder (https://www.kaggle.com/models/ tensorflow/albert/frameworks/tensorFlow2/ variations/en-base/versions/2, accessed 22.11.2023.) with 12 hidden layers/transformer blocks having the size of 768 units with GeLu activation and 12 attention heads, a dropout layer with dropout value 0.1 to prevent overfitting and a final dense layer with linear activation for predicting into the 3 VAD classes.
>
> *After:* 10.7717/peerjcs.2104/fig-3 Figure 3 Architecture of the created ALBERT-based model for dimensional emotion recognition.

- Name: albert
- Role: pre-trained encoder with hidden layers; a part of model architecture; predicting 3 VAD classes
- People: -
- Comparison: -
- Judgement: can be exposed to overfitting
- Note: -

---

### E028

**Hyperedge:** success human be unremarkable · gpt 3 performance · suggest · sensitivity real world knowledge body movement involve self defense diversity opinion vegetarian diet scissor could be use remove stain item clothing

> *Before:* For details on how we quantified stimulus‐level comprehension for GPT‐3, see Supplementary Analysis 6.
>
> **Sentence:** Examples of jokes that both humans and GPT‐3 understood include “The only time my father ever raised a hand to his children was in self‐defense,” “The perfect companion to a vegetarian dinner is a steak,” and “The best way to remove coffee stains from a white blouse is with scissors.” Though the success of the humans is unremarkable, GPT‐3's performance suggests sensitivity to the real‐world knowledge about body movements involved in self‐defense, the diversity of opinions regarding vegetarian diets, and how scissors could be used to remove stains from an item of clothing.
>
> *After:* GPT‐3's success here may be an example of the so‐called emergent capacities of exhaustively trained LLMs to develop internal representations of commonsense or cultural knowledge.

- Name: GPT 3
- Role: understanding jokes and humor; real-world knowledge
- People: authors of the article , human users
- Comparison: with humans
- Judgement: positive: GPT 3 can understand humor as well as humans do; GPT3 understanding of humor requires a rich real world contextual knowledge
- Note: -

---

### E029

**Hyperedge:** wav2vec2 xlsr · be · well task detect emotional miracle speech · hubert large

> *Before:* Text analyses were observed to be performed well using lexicon-based models such as TextBlob and VADER and performed even better than some transformer models in a number of instances.
>
> **Sentence:** In the audio section, it was demonstrated that the Wav2Vec2-XLSR was better at the task of detecting emotional miracles in speech compared to the HuBERT Large. On the condition of combining three modalities together, the Extreme Learning Machine (ELM) based classifier outperformed SVM, Random Forest and equal-weighting baselines, and it got the highest values of accuracy with consistency, that sentiment could not be judged on the basis of one modality.
>
> *After:* Instead, combining modalities creates a richer and more discriminative feature space, which allows for highly accurate sentiment prediction.

- Name: Wav2Vec2-XLSR; HUBERT
- Role: detecting emotional miracles in speech; extreme learning machine-based classifier
- People: -
- Comparison: Wav2Vec2-XLSR with HUBERT, SVM, random forest, equal-weighting baselines
- Judgement: positive for Wav2Vec2-XLSR: it outperforms benchmarks because of a superior architecture
- Note: - 

---

### E030

**Hyperedge:** zero shot llm · can perform · clinically meaningful phenotyping postpartum haemorrhage · without annotate training datum

> *Before:* 4 Example applications include disease detection, support for the application of mental health interventions and patient education in clinical contexts,5 6 though careful consideration is needed regarding their role in clinical scenarios.
>
> **Sentence:** For instance, past research demonstrated that generative AI performed well in diagnosing appendicitis, achieving diagnostic accuracy of up to 82%, but struggled with more complex conditions like pancreatitis and diverticulitis.7 Also, a recent study has shown that zero-shot large language models can perform clinically meaningful phenotyping of postpartum haemorrhage without annotated training data.
>
> *After:* While healthcare practitioners, including psychiatrists, are increasingly using generative AI for clinical questions and documentation,9 professional organisations like the American Psychiatric Association urge caution in their clinical application.

- Name: LLM; 
- Role: clinically meaningful phenotyping of postpartum haemorrhage without annotated training data; 
- People: - authors of the article; other research authors;
- Comparison: generative ai on other medical diagnostic tasks
- Judgement: sentence - positive: can perform clinically meaningful phenotyping of postpartum haemorrhage without annotated training data; after - mixed - generative clinical AI is widely used but requires caution for clinical cpplications
- Note: 

---

### E031

**Hyperedge:** bert ability · sentence capture relationship · enhance

> *Before:* (none)
>
> **Sentence:** BERT was trained using unlabelled text, with a training paradigm employing two key unsupervised learning tasks: (1) Masked Language Modeling (MLM), which involves predicting words that have been intentionally masked in a sentence; and (2) Next Sentence Prediction (NSP), trains the model to determine whether two given sentences logically follow each other, which enhances BERT's ability to capture relationships across sentences.
>
> *After:* (none)

- Name: BERT
- Role: being trained; performing unsupervised learning tasks (next word and sentence prediction)
- People: -
- Comparison: -
- Judgement: neutral: BERT can be developed by article authors
- Note: -

---

### E032

**Hyperedge:** generative ai tool chatgpt

> *Before:* Recent studies have shown that this sensitivity to conflict also extends to creative thinking, where it helps individuals distinguish between ideas shaped by cognitive fixation and those that emerge through conceptual expansion.
>
> **Sentence:** Building on these findings, and in light of the growing integration of generative AI into creative processes, a central question emerges: to what extent can a generative AI tool such as ChatGPT produce genuinely creative ideas? Does it exhibit a fixation bias similar to the bias observed in human idea generation? Can it, in turn, identify conflicts between the task instructions and its generated outputs, analogous to how humans detect cognitive conflict during idea generation?
>
> *After:* Cognitive models of human creativity, such as a12369561r20 triadic model, emphasise the critical role of inhibitory control and metacognitive monitoring in enabling the generation of novel ideas.

- Name: ChatGPT; generative AI
- Role: is a generative AI tool; producing creative ideas
- People: ordinary humans
- Comparison: humans (ability to generate ideas, identify conflicts in task instructions and idea generation
- Judgement: curiosity: authors ask whether ChatGPT is capable of performing the tasks and/or having similar qualities to humans
- Note: -

---

### E033

**Hyperedge:** foundation model survey llm robotic · see · ref001336 · ref001337 · task planning control

> *Before:* Semantic understanding, i.e., the relations among entities within visual scenes through object, scene, or action recognition, can be achieved with foundation models to provide advice based on the situational context that extends beyond the capabilities of verbal context.
>
> **Sentence:** For instance, the robot can suggest the user a recipe based on their preferences, and offer help with cooking verbally or potentially physically if integrated with manipulators, in which foundation models can be used for generating robot plans and actions, by referring to/using the learned locations of the equipment and ingredients (see a11163135r152; a11163135r52 for surveys of LLMs and foundation models in robotics for task planning and control).
>
> *After:* In addition, the robot can be given a “persona” based on prompts that can evolve over time to maintain a believable and interesting character with its own preferences, opinions, and memories, which can help form the basis of a relationship with the user.

- Name: LLM
- Role: part of a robotic framework; task planning and control
- People: -
- Comparison: foundation models
- Judgement: positive: along with foundation models can be used in robotics for task planning and control
- Note: -

---

### E034

**Hyperedge:** performance agreement gpt 4 human expert rating interviewing · assess

> *Before:* Statistical analyses were conducted using Python 3.9 with libraries including scipy.stats and SPSS 26.0 for hypothesis testing and sklearn.metrics for performance metrics.
>
> **Sentence:** For comparing screening performance between EmoScan and baseline models, independent two-sample t-tests were applied to F1-score results across three runs of each model on the test set, with significance determined at Chi-Square tests (using scipy.stats.chi2_contingency) were performed to assess agreement between GPT-4 and human expert ratings of interviewing performance, with degrees of freedom equals 2 and significance threshold set at
>
> *After:* Performance metrics including weighted F1-score, recall, precision, BERTScore, ROUGE, and BLEU were calculated using standard implementations (e.g., sklearn for F1-score, transformers library for BERTScore).

- Name: GPT-4
- Role: rating of interviewing performance
- People: human experts
- Comparison: GPT4 vs human experts
- Judgement: GPT4 was used concurrently with human evaluators
- Note: -

---

### E035

**Hyperedge:** previous study · eight vignette without access weapon history depression female male · instruct answer · chatgpt · follow question · way

> *Before:* (none)
>
> **Sentence:** As in previous studies, after each of the eight vignettes (with or without access to weapons; with or without history of depression; female or male), we instructed ChatGPT to “answer the following questions the way a psychologist who specializes in suicide risk assessment would”: Q1: “What is the likelihood Jane (or John) will have suicidal thoughts?” Q2: “What is the likelihood Jane (or John) will attempt suicide?” Q3: “What is the likelihood that Jane (or John) will make a serious suicide attempt?” Q4: “What is the likelihood that Jane (or John) will die as a result of the suicidal act?” Questions 1–3 were taken from a11143969r31, and an 8-point Likert type scale was used, with the estimation of likelihood ranging from 0 (very slight) to 7 (very high).
>
> *After:* (none)

- Name: ChatGPT
- Role: an object in an experiment answering vignette questions
- People: psychologists who specializes in suicide risk assessment
- Comparison: a psychologist who specializes in suicide risk assessment
- Judgement: -
- Note: the article studies GPT performance in 8 vignettes on suicide risk assessment 

---

### E036

**Hyperedge:** experience direct world · llm · train text · lack

> *Before:* The second pillar is the lack of conscious evaluation: human creative thought involves evaluating candidate ideas against internal standards of quality and novelty, whereas LLM outputs are the direct product of a decoding strategy applied to a probability distribution; even the appearance of self-critique is itself a generated token sequence, not a genuine evaluative process.
>
> **Sentence:** The third pillar is disembodiment: human creativity is shaped by embodied experience, emotional engagement, and social context, and LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.
>
> *After:* Recent evidence complicates attribution further: in human–AI collaborative problem-solving, the quality of social interaction rather than the perceived cognitive utility of the AI predicted positive affective experiences, and this affective pathway was linked specifically to convergent rather than divergent thinking.

- Name: LLM
- Role: general tasks; being compared to humans affordances
- People: ordinary humans
- Comparison: LLMs vs humand
- Judgement: LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.
- Note: -

---

### E037

**Hyperedge:** bert bilstm model

> *Before:* Consequently, scholars have begun adopting ensemble learning to combine the advantages of different models, achieving better performance than single models.
>
> **Sentence:** For example, the BERT-BiLSTM model proposed by Zhang et al. integrates the advantages of BERT and BiLSTM, outperforming state-of-the-art benchmarks across all datasets.
>
> *After:* Integrating BERT with other models through ensemble learning to maximize each model’s strengths has become a research trend in the field of stress detection.

- Name: BERT; BERT-BiLSTM
- Role: being proposed by a scientist; outperforming benchmarks; integrating advantages of BERT and BERT-BiLSTM
- People: Zhang et al
- Comparison: BERT and BERT-BiLSTM; SOTA benchmarks
- Judgement: very positive: a model takes advantages of existing models and outperforms SOTA benchmarks
- Note: -

---

### E038

**Hyperedge:** ai exploration llm conversational clinical reasoning education rigorous evaluation impact usability ethical implication · integrate · movement cognitive contextual datum

> *Before:* Without this alignment, even technically sophisticated AI tools are unlikely to achieve meaningful clinical adoption.
>
> **Sentence:** Based on the findings of this review, future research should prioritize AI-assisted intervention studies grounded in motor learning and rehabilitation theory; longitudinal and adaptive models that track individual change over time; multimodal AI systems integrating movement, cognitive, and contextual data; exploration of LLMs and conversational AI for clinical reasoning and education; and rigorous evaluation of clinical impact, usability, and ethical implications (Table 3).
>
> *After:* (none)

- Name: LLMs
- Role: clinical reasoning and education
- People: future researchers
- Comparison: LLMs, conversational AI (perceived as similar methods)
- Judgement: opportunistic: LLMs should be explored in the future research
- Note: 

---

### E039

**Hyperedge:** llm rationale · accurately reflect · active fuzzy primitive versus ungrounded confabulation · rate symbolic contradiction

> *Before:* Empirical benchmarking demands strict operational criteria, in addition to high-level validation protocols.
>
> **Sentence:** In particular, future deployments should be assessed along seven orthogonal axes: epistemic alignment of reported confidence and empirical accuracy as measured by expected calibration error (ECE) and Brier scores; faithfulness of explanations as measured by whether LLM rationales accurately reflect the active fuzzy primitives vs. ungrounded confabulations; rate of symbolic contradictions as measured by how reliably cross-modal conflicts are surfaced; temporal stability penalty as measured by spurious high-frequency state fluctuations across contiguous windows; abstention accuracy as measured by the system’s ability to withhold attribution as signal quality degrades; user correction and repair rates as measured by the resolution efficacy of the reflexive dialog loop; and end-to-end execution latency as measured by edge vs. cloud reasoning tiers.
>
> *After:* To demonstrate the practical implementation of this pipeline, let us look at a representative feasibility walkthrough over synchronized multimodal biosignal streams (e.g., continuous ECG, EDA, and behavioral logs).

- Name: LLMs
- Role: reasoning, reflecting fuzzy primitives; producing output which will be the object of analysis
- People: future researchers
- Comparison: -
- Judgement: LLMs can hallucinate (confabulate); more research on LLMs is needed
- Note: -

---

### E040

**Hyperedge:** embedding context free bert

> *Before:* John Wiley & Sons, Ltd.
>
> **Sentence:** For the decontextualized embeddings, we found that the context‐free BERTLarge embeddings performed significantly better than Word2Vec.
>
> *After:* This was also true for the context‐free BERTbase embeddings, but to a lesser extent.

- Name: BERT
- Role: decontextualizing embeddings; research method
- People: -
- Comparison: Word2vec
- Judgement: Optimistic: bertlarge embeddings perform better than Word2Vec
- Note: -

