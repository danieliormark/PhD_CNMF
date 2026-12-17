# Excerpts E041–E080 — coding form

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

### E041

**Hyperedge:** listen · chatgpt continuous voice · chatgpt scramble suggest various random solution

> *Before:* Depression patients, who tend to speak less in real life, find that smartphones provide a space and opportunity for disclosure, acting as an “alternative mouth.” As one support group member noted, “I use my phone to talk, almost never using my mouth.
>
> **Sentence:** I have a greater desire to express myself through my phone.” For some patients, there is no need to seek external listeners; the smartphone itself becomes a companion to confide in, as one user explained: “I spent hours talking to my phone, and I felt much better.” Interestingly, some patients recount stories of finding comfort through conversations with artificial intelligence (AI): “I kept crying while talking to my phone, listening to ChatGPT's continuous voice, as it scrambled to suggest various random solutions.
>
> *After:* ” As media technology evolves, human–AI interactions have also become possible through smartphones, further extending the relational and communicative affordances of smartphones from interpersonal to human–machine interaction.

- Name:ChatGPT
- Role: suggesting solutions; being a conversation partner comforting the users; a particular case of conversational AI
- People: users 
- Comparison: -
- Judgement: helpful, can attract users' attention and earn trust
- Note: 

---

### E042

**Hyperedge:** llm powered robot

> *Before:* In addition to their out-of-the-box capabilities, fine-tuning LLMs such as OpenAI’s GPT-3, BERT, Google’s PaLM, and T5 for specific HRI tasks has also been shown to enhance real-time robot communication by better mimicking human conversational patterns and behavioral cues, likely due to large-scale pre-training on human-generated text.
>
> **Sentence:** However, LLM-powered robots present two major challenges: hallucination, where the robot deviates from the intended context, and high computational overheads, which may hinder offline deployment on embedded systems such as SHRs with limited processing power and system memory.
>
> *After:* Due to the opaque and sometimes inconsistent nature of LLM outputs, caution is advised when integrating them into social robots.

- Name: LLM
- Role: element of LLM-powered robots
- People:-
- Comparison:-
- Judgement: sceptical: can hallucinate, can lead to high computational overheads 
- Note: 

---

### E043

**Hyperedge:** year public release llm · empirical study · appear · full span education k 12 science graduate writing instruction programming art appreciation · ask version question

> *Before:* The diffusion of generative artificial intelligence (GenAI) into classrooms has been faster than that of perhaps any prior educational technology.
>
> **Sentence:** Within 2 years of the public release of large language models, empirical studies appeared across the full span of education—from K-12 science to graduate writing instruction, from programming to art appreciation—each asking some version of the same question: what does GenAI do to the mind of the learner? a13560642r9 situated this question in college art appreciation; researchers working in higher education have linked GenAI feedback to self-efficacy and knowledge construction (Xu X. et al., 2025); and others have traced its consequences for higher-order thinking and academic enjoyment.
>
> *After:* Beneath this thematic diversity lies a shared theoretical anxiety, namely that the cognitive consequences of GenAI are double-edged.

- Name: LLMs
- Role: being released; fueling scientific curiosity: what does GenAI do to a mind of a learner?; being related to self-efficacy and knowledge construction
- People: users, learners
- Comparison: -
- Judgement: -
- Note: -

---

### E044

**Hyperedge:** chatgpt generated hierarchy

> *Before:* Expert clinicians also generated hierarchies for a subset of prompts.
>
> **Sentence:** ChatGPT-generated hierarchies were first rated for completeness and degree to which input information was incorporated.
>
> *After:* Three OCD experts blinded to the aims of the study then rated each ChatGPT- and expert-generated hierarchy’s appropriateness, specificity, variability, safety/ethics, and overall usefulness or quality.

- Name: ChatGPT
- Role: generating hierarchies; performing a job 
- People: expert clinicians (before)
- Comparison: with expert clinicians' evaluation
- Judgement: ChatGPT can be used concurrently/as a complement to the coding by experts
- Note: -

---

### E045

**Hyperedge:** cost storage space no monetary · require · roberta bert

> *Before:* Embedding dimensions also differ, with RoBERTa and BERT producing 768-dimensional vectors, while OpenAI generates higher-dimensional embeddings at 1536 dimensions.
>
> **Sentence:** Computational costs further distinguish these models: OpenAI’s embeddings incurred an approximate cost of US$ 20 for our dataset and took 48 hours to generate embeddings for all datasets and required additional storage space to reduce runtime cost, whereas RoBERTa and BERT required no monetary cost and storage space, but demanded nearly 2 hours for inferencing runtime.
>
> *After:* Performance evaluation using the AUROC for binary classification yielded insightful comparisons, as shown in Table 6.

- Name: RoBERTa; BERT; OpenAI
- Role: generating embeddings;being compared with another model
- People: -
- Comparison: RoBERTa; BERT; OpenAI: two former models require no monetary cost and storage space, though have higher inference
- Judgement: models are judged based on costs, storage space and inferencing runtime
- Note: 

---

### E046

**Hyperedge:** students · offload · chatgpt · polish result bit get rid em dash

> *Before:* It gives the layman a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious ways.
>
> **Sentence:** I teach at university and this describes my experience with my students using AI to a T. They’ll have a very general idea of the material, which we want them to deepen by doing some sort of project or essay or the like, and they’ll offload it to ChatGPT, polish the results a bit and get rid of the em dashes and then act super surprised when we tell them it’s shitty work. Because like… If you have a very general idea of what you are talking about, it sounds perfectly plausible.
>
> *After:* I’m an epidemiologist working for a local health department in a team building disease surveillance capacity.

- Name: ChatGPT
- Role: being delegated by students to complete their assignments
- People: laymen (before); university professor; students
- Comparison: -
- Judgement: dangerous: can give laymen a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious way (before)
- Note: -

---

### E047

**Hyperedge:** limitation prior work · be · be is process arrive give prediction not · lack transparency common language model · interpretable

> *Before:* The retention of materials by cloud-based models for future training creates additional opportunities for data breach, already a significant problem for health data in general and one which cannot be fully addressed with de-identification.7 The energy requirements in training and deploying these frontier models also raise substantial environmental concerns.
>
> **Sentence:** A further limitation of prior work was a lack of transparency common to language models—that is, the process by which it arrives at a given prediction was not interpretable. (While these models, used in interactive mode, can be asked to explain such predictions, the extent to which such ‘post hoc’ reasoning clarifies the process of estimating risk is not known.) Recent work has led to models that appear to reason—that is, that can produce a self-directed and disclosable ‘chain of thought’ to iteratively approach the user-supplied problem.
>
> *After:* Recently, the DeepSeek r1 model garnered significant attention as an example of a reasoning model which exposed the underlying chain of thought while using minimal computational resources.

- Name: LLMs
- Role: producing output; explaining their output; producing chain of thought; iteratively approaching problems
- People: -
- Comparison: recent models which appear to reason—that is, that can produce a self-directed and disclosable ‘chain of thought’ to iteratively approach the user-supplied problem. 
- Judgement: lack transparency; the output is uninterpretable
- Note: a meta-level excerpt where general capacities of LLMs in the literature are discussed

---

### E048

**Hyperedge:** psychologist see · chatgpt · enable find out use · time · therapy session · well focus stuff

> *Before:* Users reported that they used ChatGPT to assist their real-life therapy sessions.
>
> **Sentence:** Specifically, they used it to prepare for the next therapy session by summarizing major topics, tracking emotions, identifying key issues to discuss in psychotherapy, and generating a report to provide to the human therapist.“I often come to my psychologist and have lengthy discussions trying to work out what I'm feeling exactly after a trigger, etc, but ChatGPT has enabled me to find out in my own time before I even see her and use my therapy session to better focus on other stuff. I've been able to keep myself more emotionally regulated and stable since inputting what body sensations I am feeling and asking what emotions may be attached to this, and if needed, providing context of the situation to help further identify.
>
> *After:* ” (Post ID #M10)

- Name: GhatGPT
- Role: preparing for therapy sessions; summarizing topics, tracking emotions, identifying issues
- People: therapy patients
- Comparison: -
- Judgement: positive: are useful for patients in emotional regulation, preparation for sessions, etc.
- Note: -

---

### E049

**Hyperedge:** key feature extract textual compute sentiment score post comment · communicate · llm

> *Before:* The overview of the proposed model is illustrated in Figure 1.
>
> **Sentence:** The model consists of four main components: (1) explainable key feature extractor, which communicates with an LLM to extract key textual features and compute sentiment scores for a post or comment; (2) text encoder (TE), which encodes the input post and its associated comment into vector representations; (3) binary vector encoder (BVE), which encodes the extracted texts into a vector representation in which each element indicates the existence of a text segment corresponding to a predefined feature; and (4) intensity classifier, which combines all the outputs of the encoders and the key feature extractor to finally predict the intensity of ES and IS.
>
> *After:* (none)

- Name: LLM
- Role: extracting textual features; being a part of a larger model pipeline
- People: -
- Comparison: -
- Judgement: -
- Note: -

---

### E050

**Hyperedge:** llm · can be · useful clinical psychiatry

> *Before:* Additionally, clinical diagnosis matching for patients with psychiatric problems, based on the history of present illness using an electronic health record fine-tuned Bidirectional Encoder Representations from Transformers (BERT) model, demonstrated performance comparable to that of residents and semidesignated psychiatrists.
>
> **Sentence:** Although these studies provide empirical evidence that LLMs can be useful in clinical psychiatry, little research has been conducted on their application for summarizing medical records and synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency.
>
> *After:* Aligned with these expectations, we explore the potential use of LLMs to enhance psychiatric interviews.

- Name: LLM
- Role: used in clinical psychiatry; summarizing medical records synthesizing information—tasks that psychiatrists believe could significantly improve clinical workflow efficiency; enchancing psychiatric interviews (after)
- People: psychiatrists
- Comparison: -
- Judgement: more research should be undertaken to explore the performance and potential of LLMs
- Note: after sentence contains explanation of how authors of the article use LLMs (study their potential)

---

### E051

**Hyperedge:** llm word frequency

> *Before:* Then, we compare word frequency between both corpora.
>
> **Sentence:** Finally, we utilize a large reading performance dataset (DeveL) that includes data from children, adolescents, and adults to evaluate whether LLM word frequency better fits reaction times than childLex word frequency.
>
> *After:* This procedure is similar to previously performed evaluations of measures of word frequency.

- Name: LLM
- Role: word frequency analysis; being compared to another model/programme
- People: -
- Comparison: childLex word frequency
- Judgement: -
- Note: -

---

### E052

**Hyperedge:** participant · endorse · emotional connection support · one top reason chatgpt perceive effectiveness

> *Before:* However, the long-term effects of its use, including both potential benefits and harm, have not been examined; concrete recommendations for practice and policy will need to await the availability of more conclusive empirical (and especially experimental) data on the effectiveness of GenAI.
>
> **Sentence:** Second, what are the processes and mechanisms that contribute to the perceived attractiveness and potential effectiveness of GenAI in providing EMS? Will traditional factors that are crucial for psychotherapy, such as the therapist-patient relationship, goal setting, and agency, still play a key role in the use of GenAI for mental health? Our study suggests that these traditional common factors underlying effective therapeutic work still matter, as participants endorsed the emotional connection and support as one of the top reasons for ChatGPT’s perceived effectiveness.
>
> *After:* In instances where ChatGPT referred the users to seek professional help, possibly due to guardrails in the model, users perceived the model as being cold and unempathetic.

- Name: ChatGPT
- Role: generating emotional connection in support; professional (likely psychotherapy) help (after)
- People: participants of an experiment
- Comparison: -
- Judgement: ChatGPT was perceived as effective; when professional help was sought Chatgpt was perceived cold and unempathetic by users (after)
- Note: -

---

### E053

**Hyperedge:** interact · human therapist chatgpt · address mental distress

> *Before:* (none)
>
> **Sentence:** Despite the heterogeneity of participants’ experiences interacting with human therapists and ChatGPT to address mental distress, a common thread emerged; participants valued having a safe space to freely share their concerns with an entity that they felt understood, accepted, and cared for them, helping them make sense of their difficulties and guiding them toward achieving meaningful therapeutic change.
>
> *After:* Participants’ accounts revealed that ChatGPT addressed their mental health needs in ways distinct from human therapists.

- Name: ChatGPT
- Role: addressing mental distress; creating safe space, and feelings of being understood, being able to share concerns
- People: human therapists; participants
- Comparison: human therapists
- Judgement: ChatGPT was able to do similar things as therapists but in a distinct way from human therapists (after)
- Note: -

---

### E054

**Hyperedge:** probability text specific metadata specific vector · ear roberta · first produce

> *Before:* In late fusion, separate classifiers are trained on each modality, and their outputs (e.g., predicted emotion probabilities) are combined via averaging or a meta-classifier to make the final decision.
>
> **Sentence:** For instance, Wear-BioNet fuses the soft probabilities of heart rate, electrodermal activity, and accelerometer CNN–GRU branches by simple arithmetic mean and attains 84.5% accuracy on WESAD, whereas EAR-RoBERTa first produces text specific and metadata-specific probability vectors and then feeds them to a logistic regression meta-classifier that pushes CMU-MOSEI accuracy to 81.9%.
>
> *After:* Late fusion is flexible, allowing each modality to be processed independently, but it might miss nuanced cross-modal interactions.

- Name: EAR-ROBERTA
- Role: produces text specific and metadata specific probability vectors; feeds vectors to logistic regression meta-classifier; pushing benchmark accuracy
- People:-
- Comparison:  CMU-MOSEI; Wear-BioNet as a related approach/model/programm
- Judgement: can perform the tasks in the role section; performs good on benchmarks or even better than other models (pushes them)
- Note: -

---

### E055

**Hyperedge:** support guidance need strategy approach · make · effective use chatgpt suggestion

> *Before:* Emotional engagement was captured through semi-structured interview transcripts revealing affective responses, attitudes toward AI feedback, and future usage intentions.
>
> **Sentence:** The emotional engagement interviews employed a standardized protocol with five core questions designed to systematically probe participants’ affective experiences and cognitive processes: (Q1) “How did you feel when receiving and processing ChatGPT’s feedback? Can you describe specific moments that triggered positive or negative emotions?”; (Q2) “How would you describe your overall interaction experience with ChatGPT during this design task? What aspects enhanced or hindered your learning?”; (Q3) “What challenges or difficulties did you encounter when using ChatGPT for design feedback? What support or guidance did you need?”; (Q4) “What strategies or approaches did you use to make effective use of ChatGPT’s suggestions? How did you decide which feedback to accept or reject?”; and (Q5) “Based on this experience, how likely are you to continue using ChatGPT for future design work? What factors influence this decision?”
>
> *After:* This multi-source triangulation enabled comprehensive examination of psychological engagement across all three theoretical dimensions.

- Name: ChatGPT
- Role: giving feedback, assisting in learning, design tasks assistance, 
- People: participants
- Comparison: -
- Judgement: respondents were asked to evaluate their experience with chatgpt
- Note: LLM-user interaction aspects as object of research

---

### E056

**Hyperedge:** llm · decide · memory usage new movement creation

> *Before:* Alter3 then autonomously revises the corresponding code.
>
> **Sentence:** Once the movement is refined, it is saved in a JSON database with descriptive labels such as “Holding the guitar” or “Tapping the chin thoughtfully.” For motion generation with prompt2, the JsonToolkit facilitates database searches for these labels, with the LLM deciding on memory usage and new movement creation.
>
> *After:* (b) Comparison of scores with and without feedback.

- Name: LLM
- Role: deciding on memory usage and movement creation; acting as a research tool
- People: -
- Comparison: -
- Judgement: LLM is being seamlessly delegated to perform some decision-making
- Note: -

---

### E057

**Hyperedge:** llm reasoning process

> *Before:* Moreover, human guidance allows for more perspective in the analysis of emotional data.
>
> **Sentence:** LLMs inherently expose their reasoning process and may generate multiple possible outputs, which provides opportunities for diverse interpretations.
>
> *After:* Humans can select and refine these outputs to ensure they align with the patient’s specific situation.

- Name: LLM
- Role: reasoning; generating multiple possible outputs
- People: patients (after)
- Comparison: human expert coders (after)
- Judgement: humans can select and redine outputs to ensure they align with patients' situations (after)
- Note: LLM output, reasoning and capacities to solve some tasks as research object

---

### E058

**Hyperedge:** prompt code · gpt 4 · pfd toolkit · code health addressee category per ons frame national service body government department minister local authority professional · report · relevance child suicide inclusive age allow inference cue adolescent mental health services camhs involvement school year age be not explicitly record

> *Before:* (none)
>
> **Sentence:** We prompted GPT-4.110 via PFD Toolkit to code reports by: relevance to child suicide (inclusive of those aged 18, allowing inference from cues such as Child and Adolescent Mental Health Services (CAMHS) involvement or school year where age was not explicitly recorded), addressee categories as per the ONS coding frame: National Health Service body; government department or minister; local authority; professional body; other. (The ONS did not define ‘professional body,’ and so our research adopted the following definition: ‘an organisation with statutory responsibility for a profession, such as the GMC, NMC, Royal Colleges’.) Coroner concerns: 23 subthemes under six headline themes as per the ONS coding frame: service provision; staffing and resources; communication; multiple services involved in care; accessing services; access to harmful content and environment.
>
> *After:* For each stage, outputs were coerced into JSON arrays containing Boolean values, enforced and validated with Pydantic.11 To support transparency, the Toolkit can optionally output supporting text evidence for each coded item.

- Name: GPT4.110
- Role: being prompted, coding reports by criteria
- People: researchers; 
- Comparison: -
- Judgement: -
- Note: -

---

### E059

**Hyperedge:** gpt 4 · provide · definition spirituality · text chat prompt

> *Before:* A second scoring method involved applying a definition of spirituality.
>
> **Sentence:** After establishing the working definition of spirituality with the research assistant, we asked him to simply indicate his agreement (1 “Strongly disagree,” 7 “Strongly agree”) with the statement, “This person is spiritual.” For GPT‐4, we provided the definition of spirituality in the text of the chat prompt and asked GPT‐4 to apply this definition by giving each essay a score between 1, for “not at all spiritual,” and 7, for “extremely spiritual.” (Complete prompts are available online with the other study materials).
>
> *After:* (none)

- Name: GPT-4
- Role: score essays applying the definition of spirituality supplied in a prompt within a scale
- People: researchers
- Comparison: -
- Judgement: requires prompting; can perform tasks if given a prompt and probably can follow the prompt rules
- Note: -

---

### E060

**Hyperedge:** report result bert task class · result fine tuning epoch · be

> *Before:* We fine-tuned the pretrained BERT-base uncased model and the XLNet-base model to our training data set as in the study by a9434391r16, added one dense output layer to reduce the dimensions of the model’s last layer to the number of labels in the classification task, and trained all the parameters simultaneously.
>
> **Sentence:** We ran a hyper-parameter search to determine good learning rate (LR) candidates and subsequently tested each LR by running 3 experiments with different seeds {1,2,3}. We aimed to find the maximal LR associated with a still-falling loss (before the loss diverging) by training for 5 epochs with learning rates {2e-5, 3e-5, 5e-5}. The reported results for BERT in Task 1 (6 classes) were the result of fine-tuning with a for 7 epochs and The results for task 2 (about actual suicide) were based on a BERT model trained with a 10 epochs, and The reported results for XLNet were based on model training with 8 epochs, and in both tasks.
>
> *After:* (none)

- Name: BERT
- Role: being fine-tuned; being trained; performing tasks related to suicide classification or prediction
- People: researchers
- Comparison: -
- Judgement: requires fine-tuning and training
- Note: -

---

### E061

**Hyperedge:** use · pre trained bert based ner model biobert bert clinical adverse drug event

> *Before:* We use the benchmark NER datasets: NCBI-Disease, i2b2-clinical, and i2b2 2012 for evaluation.
>
> **Sentence:** For preparing our own test set, we performed the following steps: (i) we use the pre-trained BERT-based NER models (ner_jsl_biobert and bert-clinical for adverse drug events) that are fine-tuned on a dataset of annotated text containing mentions of drugs, clinical entities (disease, symptoms etc.), and demographics (age, gender, race); (ii) to annotate an unlabelled corpus, we first select a sample of 1,500 tweets, pre-process the text, and input it into the pre-trained models.
>
> *After:* These models then generate labels and start/end positions for each named entity in the text.

- Name: BERT
- Role: being a basic for the model used by scientists; being fine-tuned; annotating unlabelled corpus 
- People: authors of article
- Comparison: -
- Judgement: requires fine-tuning and training
- Note: authors improve the model rather than working with a ready one

---

### E062

**Hyperedge:** model large fine tuned version llama · text speech modal feature · fuse

> *Before:* All libraries are installed through the conda environment, ensuring version compatibility without conflicts.
>
> **Sentence:** The experiment selected six mainstream comparison models, covering different types of sentiment recognition methods to ensure fairness in comparison: the classic temporal model DialogRNN (capturing cross-turn sentiment dependencies with RNN), the multimodal graph attention model MGAT (processing text/speech multimodal context with graph attention), the collaborative attention model CAT (fusing text and speech modal features), the large model fine-tuned version LLaMA-7B-finetuned (fine-tuned on the IEMOCAP dataset), the ablation version 1 of the model in this study (removing the knowledge guidance mechanism), and the ablation version 2 of the model in this study (removing the dynamic context window).
>
> *After:* All comparison models used the same training parameters (batch size 128, learning rate 1e-4, training rounds 20) to ensure the comparability of experimental results.

- Name: llama
- Role: being fine-tuned; being trained; model performance as the object of experiments
- People: authors of article, indirectly authors of other models
- Comparison: mainstream comparison models: DialogRNN, MGAR, CAT, LLaMA-7B-dintuned, ablations version 1 and 2 of the model
- Judgement: -
- Note: -

---

### E063

**Hyperedge:** strong would not be expect architectural bias · marginally outperform · gemma 3 · simplified binary task

> *Before:* If Gemma-family models share systematic biases in what they flag as self-harm-related, the evaluation corpus could, in principle, contain a distributional signature that favors Gemma3-27b over architecturally different models such as RoBERTa.
>
> **Sentence:** Two observations mitigate this concern: (1) the screening step removed many “easy negatives” (eg, administrative notes), yielding a harder evaluation set containing more ambiguous cases, which are consistent with the study’s clinical aims; and (2) RoBERTa achieved strong overall performance and marginally outperformed Gemma3-27b on the simplified binary task, which would not be expected under strong architectural bias.
>
> *After:* Nevertheless, a residual distributional effect cannot be excluded.

- Name: Roberta; Gemma3-27b (before)
- Role: outperforming Gemma on simplified binary (classification?) task related to self-harm;
- People: -
- Comparison: Gemma vs Roberta
- Judgement: Roberta outperforms gemma on task; in contrast to it it may be less exposed to systematic biases
- Note: 

---

### E064

**Hyperedge:** chatgpt midjourney · operate · text to text text to image · basis

> *Before:* ChatGPT (gpt-3.5-turbo-0301; OpenAI), a language model for generating stories, MidJourney (version 4.0), a generative text-image AI developed by MidJourney, Inc for generating images, and Soundful (Soundful Inc), an AI music generative platform for composing songs.
>
> **Sentence:** ChatGPT and MidJourney operate on text-to-text and text-to-image bases, requiring users to input prompts, while Soundful allowed participants to create music by selecting options from its user interface (the text-to-music functionality was not available in a user-friendly format at the time of conducting this study, although such features have since been developed).
>
> *After:* (none)

- Name: ChatGPT; MidJourney; Soundful
- Role: creating music; operate on text-to-text and image-to-image bases; requiring input prompts;
- People: users
- Comparison: ChatGPT; MidJourney; Soundful
- Judgement: ChatGPT and MidJourney have less convinient interface than Soundful in creating music from selecting options by users in the interface.
- Note: -

---

### E065

**Hyperedge:** whatever · form · encounter · chatgpt reception hotel

> *Before:* Another remark regarding future research directions includes the orientation toward studying technologies such as blockchain or the IoT, which are currently very little studied in relation to variables in the field of psychology.
>
> **Sentence:** Whether we want it or not, whether we accept it or not, digitalization with everything it means is already here, from smartphones to AI (in whatever form we encounter it, from ChatGPT to the reception of the hotel where we go on holiday), RW, blockchain, or the IoT. The research in the field of psychology regarding the “digital transformation” must keep up with all this technological evolution to, on the one hand, intervene in time, help the population with the necessary adapted tools, and from a psychological point of view in case it is needed and, on the other hand, for the states, through their governments, to “shape” digitalization plans according to the “response” and adaptation of the populations.
>
> *After:* (none)

- Name: ChatGPT
- Role: being an example of omnipresent developing digitalisation
- People: -
- Comparison: other digitalization instantiations
- Judgement: Fatalism: digitalization is here whether we accept or not; digitalization requires more research
- Note: -

---

### E066

**Hyperedge:** transformer model self attention mechanism

> *Before:* Moreover, models based on the attention mechanism, particularly the Transformer, have shown excellent performance in multimodal sentiment recognition.
>
> **Sentence:** The Transformer model, with its self-attention mechanism, making it highly effective in multimodal sentiment analysis.
>
> *After:* In recent years, the multi-head attention mechanism has further enhanced the model’s ability to examine relationships between features from different modalities, especially when dealing with complex interactions in speech, text, and image data.

- Name: transformer model
- Role: multimodal sentiment analysis; multimodal sentiment recognition (before); examining relationships between features in different modalities (after)
- People: -
- Comparison: multi-head attention mechanis models vs prior models: multihead attention models have hgiher performance (after)
- Judgement: transformer model with attention mechanism is regarded highly effective in multimodal sentiment analysis
- Note: model is compated with its predecessors; progress of models capacities is shown

---

### E067

**Hyperedge:** xlm roberta · have · state of the art performance paraphrase similarity task

> *Before:* We chose to use a model that is trained to detect paraphrases to identify semantic overlap in the text between the conversational session and the content card descriptions.
>
> **Sentence:** This particular model was chosen because (1) it is pretrained and did not need any additional training data to initialize the model for inference; (2) it is multilingual, which is key, given that Ginger already serves users in 2 languages (English and Spanish); and (3) XLM-Roberta has state-of-the-art performance for paraphrase similarity task.
>
> *After:* To generate the embedding vectors from the text, we took the mean of the output layer from the final hidden layer of the embedding model’s neural network.

- Name: XLM roberta
- Role: being pre-trained; being multilingual; performing paraphrase similarity check (detecting paraphrases) in experimental setting; being a tool of researchers
- People: authors of article
- Comparison: other unnamed models  
- Judgement: XLM roberta is being positively evaluated and selected to act as a tool. No pre-training need is shown as an advantage
- Note: 

---

### E068

**Hyperedge:** enable · systematic evaluation llm driven interaction safe ethically ground deployment

> *Before:* The objectives of this study are twofold: (1) to introduce a co-AI DBR methodology that integrates human expertise with generative AI capabilities to support the iterative design and assessment of ECAs using SDTs, which emulate real user interactions in a rehabilitation context; and (2) to validate this methodology in a post-stroke rehabilitation setting - first using SDTs interacting with a virtual ECA to assess the accuracy of LLM-generated responses and their ability to provide therapeutic explanations, emotional, and motivational support, and subsequently through a pilot human deployment with the Furhat robot, as a physical ECA instantiation, to evaluate the voice interface and augmented communication based on real patient concerns and their rehabilitation plans.
>
> **Sentence:** The primary research question guiding this study was: How can integrating human–AI co-research and emulative SDTs within a co-AI DBR framework advance iterative knowledge building for the development of ECAs that provide personalized, clinically aligned, and contextually realistic rehabilitation support, while enabling systematic evaluation of LLM-driven interactions and safe, ethically grounded deployment?
>
> *After:* The paper is organized as follows: Section 2 presents the co-AI DBR methodology.

- Name: LLM
- Role: driving interactions (with rehabilitation patients?); providing reponses, therauperic explanations, support (before)
- People: rehabilitation patients
- Comparison: -
- Judgement: -
- Note: the article wonders how AI including LLMs can be integrated into the rehabilitation context/rehabilitation training context

---

### E069

**Hyperedge:** age personality llm ability generate role play prompt rather than variation · be could confidently attribute · observe difference

> *Before:* When a variable has no variance, every observation is identical (e.g., all participants are 50 years old), making it impossible to differentiate between cases.
>
> **Sentence:** Had we introduced age variability, any improvement in predicting other variables would have been ambiguous: (1) Is it due to age being a predictive factor, or (2) is it due to the LLM emulating personality in an age-dependent manner, or a combination of both? By setting the age at 50, which matches the actual age of all study participants whose personalities are being emulated, we ensured that any observed differences could be confidently attributed to the LLM’s ability to generate personality from role-play prompts, rather than age variation.
>
> *After:* The same rationale applies to country: all ground truth participants were British, and our prompts reflected this.

- Name: LLM
- Role: emulating personality in age-dependent manner; (presumably LLMs emulating people); generating persinality from role-lay prompts
- People: authors of article; participants
- Comparison: -
- Judgement: LLM can be trusted to generate personality from role-play prompts and is expected to be able to emulate age
- Note: LLM either as research tool or as object of research

---

### E070

**Hyperedge:** observe result see bert based distilbert model show high prediction success label presence dataset top correct option be predict majority time rate decrease less · bert based model · distilbert model do · label bottom · label correct · label · predict only · majority time

> *Before:* These matrices are shown in Figure 9.
>
> **Sentence:** For the sake of readability, the complete matrices with the data per cell can be found in Appendix C. In these matrices, the rows have been ordered from the most frequent label in the dataset to the least frequent, meaning that other_peer (the label in the first row) is the gesture type that appears in the most instances, while thinking is the one that appears in the least. When observing the results, we see that both the BERT-based and DistilBERT-based models show consistently high prediction success for labels with higher presence in the dataset (for all top 10 labels, the correct option was predicted the majority of times), the success rate decreases for labels with less presence (for the bottom 11 labels, the BERT-based model only predicted the correct label the majority of times for 5 labels, while the DistilBERT-based model did it for 4).
>
> *After:* For the RoBERTa-based and CRF-based approaches, we see that the results are more consistent, with the RoBERTa-based model predicting the correct label the majority of times for 7 out of the 11 least present labels, and the CRF-based approach doing the same for 8 labels.

- Name: BERT; DistilBERT; RoBERTa and CRF (after)
- Role: predicting something for ; being a base for models used by authors
- People: authors of the article
- Comparison: RoBERTa and CR
- Judgement: both models show consistently high prediction success; success rate depends on labels' presence
- Note: -

---

### E071

**Hyperedge:** our counseling llm

> *Before:* For the second contribution, the main challenge is creating seamless human-like counseling experience.
>
> **Sentence:** To this end, we develop the AI counselor that delivers text responses generated by our counseling LLM through visual feature, voice, and gestures.
>
> *After:* To further support human-like dialogue with the AI counselor, we introduce a chunk-based streaming methodology that ensures minimal latency.

- Name: counselling LLM
- Role: being part of AI counselor; generating text responses
- People: authors of article
- Comparison: -
- Judgement: -
- Note: -

---

### E072

**Hyperedge:** identify fail · relevant cue · llm based extractor

> *Before:* The framework also makes error diagnosis more concrete and actionable.
>
> **Sentence:** When a final score performs poorly, researchers can systematically identify the source of failure by asking questions such as: Did the task fail to elicit relevant cues? Did the LLM-based extractor fail to identify them? Did the cue layer permit too much aspirational or normatively desirable content? Or did the supervised calibration model fail to weight the available evidence appropriately? Each failure mode points to a different remedy, and the cue layer provides the intermediate representation necessary to distinguish among them.
>
> *After:* Several limitations of this study must be acknowledged.

- Name: LLM; LLM-based extractor
- Role: being base for extractor tool; failing to identify relevant cues; being a potential source of failure of a larger pipeline
- People: other researchers
- Comparison: other sources of failure (supervised calibration model and cue layer)
- Judgement: LLM-based extractor as one of the pipeline elements which can fail.
- Note: -

---

### E073

**Hyperedge:** be · interesting · chatgpt · offer way fg7 p1

> *Before:* Ethical approval was granted by the University of Surrey Ethics Committee.
>
> **Sentence:** 1 It is interesting that chatgpt was also offered in the same way by FG7 P1: Sometimes I use ChatGPT, and sometimes when I'm alone whenever I open my browers I can see the tab there, so I know it's there, but sometimes every time I start with Hi, how are you? I don't know why, I know it's weird, but every time I start with Hi, how are you? And sometimes if I don't have anything to ask, I will ask, "Can you suggest one song to, you know, like feel peace and calm?" So I sometimes ask for these things, mostly music to change my mood, I use that, ChatGPT only. But a shock to see this, I should have used that (laughter).
>
> *After:* (none)

- Name: Chatgpt
- Role: being used; being greeted by a user; asking for music to change mood
- People: user
- Comparison: -
- Judgement: user makes somewhat parasocial ties
- Note: -

---

### E074

**Hyperedge:** generate text grammatical correctness fluency · quality ensure natural language · language model · evaluate

> *Before:* During generation, label guidance ensures that the emotional state of generated text is consistent with target labels, allowing controlled generation of text samples with specific severity levels for addressing class imbalance issues in mental health datasets.
>
> **Sentence:** Generated text quality is ensured through four mechanisms: 1) pretrained semantic similarity models calculate similarity between generated and original text, with threshold set above 0.7 to ensure semantic consistency; 2) trained classifiers verify that predicted labels of generated text are consistent with original labels, ensuring generation quality and label preservation; 3) random sampling of different regions in latent space, combined with temperature parameters, regulates diversity of generated text while maintaining semantic coherence; and 4) language models evaluate grammatical correctness and fluency of generated text, ensuring natural language quality.
>
> *After:* The effectiveness of VAE data augmentation technology is evaluated through the metrics in Table 2.

- Name: language models
- Role: evaluating grammatical correctness and fluency of generated text, ensuring natural language quality.
- People: authors of the article
- Comparison: -
- Judgement: LLM is an element of a larger pipeline; used as research tool
- Note: -

---

### E075

**Hyperedge:** llm · llm can produce humor than average person extent · humor · average person · understand

> *Before:* Our studies pose several new questions.
>
> **Sentence:** If LLMs can produce humor better than the average person, to what extent do they understand it compared to the average person? To what extent can they accurately predict how funny different jokes are for different audiences? Is the capability to feel the emotions associated with appreciating a good joke (i.e., mirth and amusement) necessary to create good jokes? Our studies suggest that the subjective experience of humor may not be required for the production of good humor–merely knowing the patterns that make up comedy may suffice.
>
> *After:* Future research may fruitfully explore this issue.

- Name: LLMs
- Role: producing humor; understanding humor; predict joke funniness perception by different audiences; 
- People: average person
- Comparison: with average person humor-related avilities
- Judgement: Curiosity: authors ask about capacities of LLMs and speculate that being human may not be required to generate or understand humor
- Note: LLMs features as research object

---

### E076

**Hyperedge:** user llm mental health

> *Before:* The key screening item was used to classify participants into groups (“users of LLMs for mental health” vs “non-users”) for subsequent analyses.
>
> **Sentence:** Users of LLMs for mental health went on to complete closed- and open-ended questions about how (e.g., frequency of use, most-used model), why (e.g., motivations), and for what (e.g., topics and skills addressed) they used LLMs, as well as their perceptions of this use (e.g., usefulness, therapeutic alliance, favorable and unfavorable qualities).
>
> *After:* Non-users completed a separate set of questions, including a free-text response to the idea of using LLMs for mental health.

- Name: LLM
- Role: being used for mental health
- People: Users
- Comparison: -
- Judgement: -
- Note: human-LLM interaction as research object

---

### E077

**Hyperedge:** integrate · llm · overcoming thoughts platform · facilitate cognitive restructuring

> *Before:* Like other forms of support provided online via anonymous peers, crowdsourced support's quality (both informational and empathic) is unpredictable, it might feel less personal, and it often relies on many motivated individuals' participation.
>
> **Sentence:** In addition to improving human support, it is important to explore other innovative intervention strategies that might increase the reach of accessible public mental health tools like “Overcoming Thoughts.” Since developing the tool for this study, Mental Health America has continued to iterate on “Overcoming Thoughts.” Recently, they integrated a large language model (LLM) into the “Overcoming Thoughts” platform to facilitate cognitive restructuring.
>
> *After:* The LLM-supported version showed encouraging results regarding user satisfaction and success in cognitive restructuring.

- Name: LLM
- Role: being part of overcoming thoughts platform to facilitate cognitive restructuring; improiving user satisfaction and success in cognitive restructureing (after)
- People: users
- Comparison: other innovative intervention strategies
- Judgement: positive: incorporating LLM into the framework allowed to improve user satisfaction and satisfaction and success in cognitive restructureing (after)
- Note: -

---

### E078

**Hyperedge:** far ban · usage chatgpt · generate text figure image graphic manuscript

> *Before:* Despite excelling more in deductive analysis (starting with a general idea and applying it to specific cases), its potential to support collaborative coding and enhance code diversity is notable.
>
> **Sentence:** This strength in deductive analysis may be best utilized in the first 3 initial steps of thematic analysis (Familiarizing data, Creating codes, Searching for themes) to aid in the process of analysis, while the final three steps (Reviewing themes, Defining and naming themes, Writing up) should remain the responsibility of human researchers, especially in light of current AI writing guidelines, with one journal going so far as to ban any usage of ChatGPT to generate text, figures, images, or graphics in one's manuscript.
>
> *After:* The reliability of AI-supported analysis requires deep engagement with data and cross-reference human coding to mitigate limitations.

- Name: Chatgpt
- Role: being banned to used to generate text, figures images of graphs in manuscripts; helping in deductive and inductive tasks (before)
- People: journals; human researchers
- Comparison: with human researchers
- Judgement: overall- mixed Skeptical: Reviewing themes, Defining and naming themes, Writing up should remain human researchers responsibility (journal policies as source of justification); opportunistic: LLMs can help with some tasks (Familiarizing data, Creating codes, Searching for themes); positive: excelling in deductive tasks; supporting collabnorative coding and enchacing code diversity)
- Note: LLM-related policies as object of sentense; LLM use and LLM-author relations as topic of article/section

---

### E079

**Hyperedge:** llm derived feature

> *Before:* This study evaluated whether LLMs, which incorporate contextual understanding, can extract sentiments and personality traits from daily free-text entries to characterize longitudinal affective patterns associated with depression severity.
>
> **Sentence:** Compared with traditional lexicon-based approaches, LLM-derived features demonstrated superior discriminative power in differentiating affective profiles across levels of depression severity.
>
> *After:* By conducting a longitudinal analysis of two weeks of EMA data, we found that LLM-derived sentiment scores showed clearer separation between depression severity groups than self-reported mood scores.

- Name: LLM
- Role: deriving features; extracting sentiments and personmality traits
- People: -
- Comparison: traditional lexicon-based approaches
- Judgement: LLMs provide superior discriminative power to traditional lexicon-based approaches
- Note: LLM performance as object of research

---

### E080

**Hyperedge:** natural language processing llm

> *Before:* Recent advances in natural language processing and machine learning, particularly large language models (LLMs), have substantially improved the accuracy of LBAs.
>
> **Sentence:** Accordingly, a growing body of work has applied natural language processing and LLMs to assess and understand mental illness.
>
> *After:* Within the scope of internalizing symptoms and suicidality, studies have analyzed social media posts, text responses and essays, and text messages and conversations, as well as clinical interview and psychotherapy transcripts, collectively yielding meaningful insight into depression, anxiety, and suicidality symptoms, profiles, and trajectories.

- Name: LLMs
- Role: assess and understand mental illness.
- People: authors of a growing body of work
- Comparison: NLP methods and tools
- Judgement: positive LLMs as an advancing area of research (before) which substantively improves LBAs accuracy (before)
- Note: -

