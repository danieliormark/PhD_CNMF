# Trait marking — your 40 excerpts and 20 titles (RL-679)

**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`
between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly
the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts
are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.

*Sample: 40 of the 160 excerpts and 20 of the 80 titles, drawn at random (seed 679, `marking_sample.json`). Name is not marked.*

---

## Role — what is the LLM, or what does it do?

| Trait | Definition |
|---|---|
| **R1** part of the authors' model | It is built into, trained, fine-tuned or used as a part of a model or pipeline (encoding, embeddings, features, classification). |
| **R2** does research work in place of a person | It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents. Not: being trained or built into a model (R1). |
| **R3** its abilities or behaviour are studied | What it can do, how it behaves or what it outputs is tested or described. Not: its output used as data (R2). |
| **R4** helps people directly | It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning. |
| **R5** a social phenomenon | Its spread, use in society, effects or regulation are discussed. |

**1. E156** · *Hyperedge:* use statistic compute happen · counting algorithm lexical frequency surprisal gpt 2 · algorithm cognitive claim underlie · not want make

> *Before:* Note that we use both computational models as normative models; tools to estimate how much information is in principle available from linguistic context (prediction) or parafoveal perception (preview) on a moment-by-moment basis.
>
> **In other words, we use these models much in the same way as we rely on the counting algorithms used to aggregate lexical frequency statistics: in both cases we are interested in the computed statistic (e.g., lexical surprisal or entropy, or lexical frequency) but we do not want to make any cognitive claim about the underlying algorithm that we happened to use to compute this statistic (e.g., GPT-2 for lexical surprisal, or a counting algorithm for lexical frequency).**
>
> *After:* For more details on the exact choice, and relation to alternative metrics (e.g., GPT-3 or cloze probabilities) see Methods and Discussion.

[x ] R1 part of the authors' model  [x] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**2. E137** · *Hyperedge:* datum support compliance relevant protection law health insurance portability accountability act hipaa · pursue · llm

> *Before:* Policies related to data security should be strict and in line with relevant mental health data protection regulations.
>
> **Solutions such as developing on-device storage that does not require transmission of personal data or systems with robust cloud-based encryption, pursuing LLMs that support compliance with relevant data protection laws (eg, Health Insurance Portability and Accountability Act [HIPAA]), and responsibly aggregating and deidentifying mental health data to fine-tune and test models all help to protect confidentiality.**
>
> *After:* Human mental health providers establish trusting relationships with those with whom they work and are obligated to ensure that the nature of the trusting provider-patient relationship does not lead to exploitation or harm.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [x ] R5 a social phenomenon  [x ] none

**3. E099** · *Hyperedge:* language model low perplexity · be necessarily · well match human behavior

> *Before:* We also note that language models may overestimate the surprisal of terms and concepts that become popularized or salient after the models were trained; for example, topics related to the COVID‐19 pandemic were attested in CANDOR but may be out‐of‐distribution for GPT‐2 (though we note that GPT‐2's training data contain a broad range of internet text).
>
> **In this work, we have decided against training or fine‐tuning a language model specifically on conversational data for two reasons: first, evidence does not support the idea that language models with lower perplexities are necessarily a better match to human behavior, and second, training a custom model introduces considerable degrees of experimenter freedom (e.g., training dataset and hyperparameters) over using an off‐the‐shelf, widely used model with an established link to psycholinguistic features like reading time.**
>
> *After:* Future work is needed to test whether our results generalize to different language models and conversation corpora, but our findings of significant fixed effects when including word‐ and participant‐level random effects suggest that the results were not driven by a small number of individual speakers or words.

[x ] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none / note: here it is difficult to establigh R1 vs R3

**4. E091** · *Hyperedge:* open chatgpt support

> *Before:* Based on metacognitive monitoring theory, automation-bias research, and attribution theory, we tested four condition-effect hypotheses.
>
> **H1 predicted that open ChatGPT support would increase final decision confidence relative to independent decision-making.**
>
> *After:* H2 predicted substantial behavioral reliance under open ChatGPT support, with the reflection condition showing lower acceptance of incorrect AI advice.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [x ] R4 helps people directly  [] R5 a social phenomenon  [ ] none

**5. E024** · *Hyperedge:* session clear framework understand motivational dynamic · provide · llm

> *Before:* To simulate a real-time interview environment, the LLM evaluated each utterance based solely on the information available up to that point in the interview.
>
> **To enhance the consistency and effectiveness of this process, we implemented the experiments utilizing the LangChain v0.0.3131 tools, including `ConversationBufferMemory`, `ChatPromptTemplate`, and message-based inputs like `HumanMessage` and `AIMessage`. `ConversationBufferMemory` was used to maintain context across the session, ensuring that prior exchanges informed the analysis of subsequent utterances. `ChatPromptTemplate` was leveraged to construct prompts that embedded the “spirit” and general principles of MI as system messages, providing the LLM with a clear framework for understanding the motivational dynamics of the session.**
>
> *After:* This structured approach allowed the LLM to analyze data consistently and reliably, converting string data into message-based formats that aligned with the nuances of MI.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**6. E136** · *Hyperedge:* system integration llm robot dialogue · follow

> *Before:* Understanding these relationships is essential for informing adaptive robot design and deployment strategies that are inclusive and responsive to diverse user needs.
>
> **Given these gaps, this study investigated the deployment of a SAR in a hospital geriatric unit, focusing on three main objectives (1) to assess changes in system performance and interaction success following the integration of an LLM into the robot’s dialogue system, comparing 2 experimental waves; (2) to examine the relationships between robot errors, interaction success, and user engagement, considering verbal, physical, and emotional dimensions; and (3) to explore how user characteristics relate to system performance and subjective evaluations of acceptability and usability.**
>
> *After:* By combining quantitative measures of performance, engagement, and user ratings with qualitative analysis of participant perceptions, this study provides a real-world grounded perspective on the opportunities and challenges of SAR deployment in aging care contexts.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none /note: llm as a part of robotic framework

**7. E027** · *Hyperedge:* final model architecture · see · comprise · input layer variable size preprocessing pre trained albert encoder variation

> *Before:* The rather small test split still resulted in a sizeable sample size and was deemed sufficient for detecting overfitting of the validation set during hyperparameter tuning.
>
> **The final model architecture (see Fig. 3) comprised an input layer with variable input size, a preprocessing layer, a pre-trained ALBERT encoder (https://www.kaggle.com/models/ tensorflow/albert/frameworks/tensorFlow2/ variations/en-base/versions/2, accessed 22.11.2023.) with 12 hidden layers/transformer blocks having the size of 768 units with GeLu activation and 12 attention heads, a dropout layer with dropout value 0.1 to prevent overfitting and a final dense layer with linear activation for predicting into the 3 VAD classes.**
>
> *After:* 10.7717/peerjcs.2104/fig-3 Figure 3 Architecture of the created ALBERT-based model for dimensional emotion recognition.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**8. E142** · *Hyperedge:* model bert · pre train general corpus · will have · predictive power

> *Before:* Beyond the issues discussed thus far, a10620349r25 point out that the isolated investigation of text data overlooks the likely interaction with non-text features such as the age of participants – a hypothesis supported by several other authors’ findings.
>
> **Hence, the main motives driving this research are (1) the open question of how to best combine automated text analysis with non-text features to optimize resource allocation in DMHIs, (2) the hypothesis that previous performances of word embeddings in DMHIs are limited by the subsequent classification models used, not the word embeddings themselves, and (3) the proposition that a BERT model pre-trained on a general corpus will have predictive power in the intervention setting as well.**
>
> *After:* Joining the rising efforts of ML applications and automatization in the health sector, we tackle the problem of machine-learning-aided decision-making in E-mental health research.

[x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**9. E094** · *Hyperedge:* llm powered chatbot

> *Before:* Most of these interventions position the chatbot as a different entity, like a digital therapist.
>
> **However, LLM-powered chatbots may have the capability to enact more convincing alternative roles, offering novel therapeutic approaches beyond traditional digital therapy paradigms.**
>
> *After:* One promising application of LLM chatbots in mental health involves enabling goal pursuit, an aspect of functioning compromised in various mental health conditions, including depression, addiction, and schizophrenia.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ x] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**10. E056** · *Hyperedge:* llm · decide · memory usage new movement creation

> *Before:* Alter3 then autonomously revises the corresponding code.
>
> **Once the movement is refined, it is saved in a JSON database with descriptive labels such as “Holding the guitar” or “Tapping the chin thoughtfully.” For motion generation with prompt2, the JsonToolkit facilitates database searches for these labels, with the LLM deciding on memory usage and new movement creation.**
>
> *After:* (b) Comparison of scores with and without feedback.

[x ] R1 part of the authors' model  [x ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none / note: difficult to decide whether this task can be realistically delegated to a human

**11. E138** · *Hyperedge:* chatgpt · chatgpt judge be not significantly correlate · be · inconsistent

> *Before:* Using some prompt engineering, we transcribed the human rules of the EPOC test regarding how it should grade different kinds of stories.
>
> **Convinced that it could do the job, “Code Interpreter” scored the different stories according to the human rules (Score 1 equals minimal story (usually a single sentence that combines elements from the title or elements provided) or off-topic to original story, well-constructed with many details, very good integration of the meaning of the title or the characters imposed in the instructions) but ChatGPT was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.**
>
> *After:* Indeed, its scores (IV1:; IV2:) did not correlate well with those of the experimenters, and the correlations were not significantly different from zero correlation (from to 0.14; NS, see Table 4).

[ ] R1 part of the authors' model  [x ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**12. E107** · *Hyperedge:* llm4cbt naive llm

> **We evaluate LLM4CBT and naïve LLM on real conversation datasets, HOPE and HighQuality.**
>
> *After:* Each data sample contains the conversation between the human patient and the human therapist.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**13. E086** · *Hyperedge:* start use · genai tool chatgpt similar application

> *Before:* The goal was to identify new organizational and individual effects of the implementation and use of GenAI.
>
> **Examples of these questions contained: Thinking about your everyday work: What has changed for you since you started using GenAI tools like ChatGPT or similar applications?,” “How do you typically deal with the outputs GenAI provides? What’s your process for deciding whether to trust or adjust them?” or “In what ways, if any, has GenAI influenced how you develop your skills or think about your own expertise?.” The full interview guidelines can be found in the Supplementary material.**
>
> *After:* Each interview lasted between 35 and 48 min.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [x ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**14. E134** · *Hyperedge:* document minilm l6 v2 sentence transformer model capable capture semantic similarity · use

> **The preprocessed posts were then passed to the BERTopic model following 6 steps: (1) transforming documents into numerical representations using all-MiniLM-L6-v2, a sentence transformer model capable of capturing semantic similarity between documents; (2) using Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensionality of input embeddings, preparing them for topic clustering; (3) applying Hierarchical Density-Based Spatial Clustering of Applications with Noise (HDBSCAN), a hierarchical clustering algorithm, to find the natural groupings or topic structure of the documents; (4) implementing sklearn’s CountVectorizer to convert the collection of documents to a matrix of token counts, namely a bag-of-words representation; (5) adding a c-TF-IDF representation to the BERTopic model, with additional BM-25 weighting to reduce frequent words in topic generation; and (6) fine-tuning the BERTopic representation by adjusting hyperparameters, including n_neighbors, n_components, min_dist, min_cluster_size, and min_samples.**

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**15. E090** · *Hyperedge:* capture · bert · contextual relationship word · word process entire sequence

> *Before:* When used with the CNN and LSTM models, these feature selection techniques improve performance.
>
> **As mentioned before, CNNs excel at capturing localized patterns in sequential data by making them well suited for text classification, LSTM networks capture long-term dependencies and are effective for modeling sequential data with complex temporal dynamics, and BERT captures contextual relationships between words by processing the entire sequence of words simultaneously.**

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**16. E003** · *Hyperedge:* embed · concrete social robot architecture rule based dialog decision module hybrid xai iai pipeline · architecture needs based self explanatory llm · decision separate explanation layer · knowledge graph intention recognition framework

> *Before:* Table 1 highlights the evolution and timeline of key milestones of XAI and IAI over a decade (2015–2025 and beyond), emphasizing key developments across four distinct eras: Foundational (early foundational robotics architectures), Transitional (user-centered UX approaches), Maturation (domain-specific applications), and Advanced/Next-Generation (long-term HRI relationships and future robotics frameworks) Eras, and indicating, for each era, how interpretable mechanisms are instantiated in social robot architectures and interaction modalities, as well as their emerging societal implications.
>
> **In synthesizing the selected studies, we explicitly traced how interpretable systems were embedded into concrete social robot architectures (e.g., rule-based dialog and decision modules, hybrid XAI–IAI pipelines that separate decision and explanation layers, needs-based self-explanatory architectures, and LLM–knowledge-graph intention recognition frameworks) and how these designs shaped user-facing behavior in healthcare, retail, education, and public service domains.**
>
> *After:* We also examined societal implications, including long-term trust, anthropomorphism and attachment, cross-cultural acceptance, and alignment with emerging regulatory frameworks such as the EU AI Act, particularly for vulnerable populations and public-sector deployments.

[ x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**17. E015** · *Hyperedge:* use · llm clinically specialized ml algorithm · assist user complete therapeutic exercise psychoeducation lesson cbt activity

> *Before:* It can be used in-between therapy sessions, while waiting to start therapy, or as a standalone tool without therapist involvement.
>
> **The intervention is centered around an AI-powered conversational chatbot that uses LLMs and clinically-specialized ML algorithms to assist users in completing therapeutic exercises (psychoeducation lessons and CBT activities), provide emotional support (through the “Let’s Chat” feature), and guide users through structured problem exploration sessions and clinically-personalized exercise suggestions (referred to as “guided sessions”).**
>
> *After:* The primary aim of the app is to facilitate self-directed engagement with therapeutic materials, enabling patients to independently apply clinically-validated techniques in their daily lives.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [x ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**18. E144** · *Hyperedge:* human participant llm

> *Before:* Analyzing LLM-derived psychological features within these categories allows us to examine whether the correspondence with human ratings varied across lexical classes.
>
> **We next assessed the degree to which the predictability of each psychological feature for AoA was similar or different between human participants and LLMs.**
>
> *After:* We calculated Spearman's correlation coefficient between the words’ AoA and psychological features and the differences in these coefficients between humans and LLMs.

[ ] R1 part of the authors' model  [x ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none / note: not clear if LLM is studies or if LLM is used 

**19. E146** · *Hyperedge:* llm vr cbt system

> *Before:* However, studies that integrate an LLM-RAG-supported virtual agent, VR-based academic stress contexts, and CBT procedures, and empirically examine this integration through a randomized controlled design, remain limited.
>
> **This study developed an LLM-VR-CBT system that integrates an LLM-RAG-supported virtual agent with VR-based academic stress contexts.**
>
> *After:* Within a CBT framework, we preliminarily examined its short-term intervention effects on academic anxiety among university students.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**20. E148** · *Hyperedge:* be ask draw would probably · chatgpt · picture polar scientist · picture · middle aged man big beard

> *Before:* A lot of the needed equipment and clothing is designed for men, and it is in general easier for men than women to be out on cruises and field work when it comes to sanitary conditions.
>
> **“(…) if you were to ask Chat GPT to draw you a picture of a polar scientist it would probably be a middle-aged man with a big beard and we're trying to get away from that you know, we're trying to make sure that maybe smaller women can understand that they can play an active role as well you know, that logistically that's always been a bit of a problem because when you start looking at survival suits and so on they tend to always be large sizes.” (Teacher 1)**
>
> *After:* Staff at UNIS told us that they are actively trying to combat these stereotypes, making the student environment more inclusive.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [x ] R5 a social phenomenon  [ ] none

**21. E087** · *Hyperedge:* embed process yield · bert based network

> *Before:* Diagram of a multimodal model for analyzing video, text, and audio data.
>
> **Video frames undergo patch embedding and attention via TimeSformer, outputting Feature A. Text is tokenized, embedded, and processed through a BERT-based network to yield Feature B. Audio is split into MFCC and eGeMAPS features, processed, producing Features C and D. All features undergo fusion via Kronecker product.**
>
> *After:* The result passes through residual blocks, culminating in a BDI-II score prediction.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**22. E111** · *Hyperedge:* german bert model

> *Before:* For the current task, the German language model bert-base-german-uncased was used.
>
> **The German BERT model is based on BERTBASE (12 encoder layers, 768 hidden units, 12-self-attention heads, 110 m parameters) and has been pre-trained on a German Wikipedia and OpenLegalData dump and news articles.**
>
> *After:* For fine-tuning, a regression head (linear layer) was added on top of the output by implementing BertForSequenceClassification.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**23. E011** · *Hyperedge:* mental health textual datum disorder label task predict subitem · llm different · adapt

> *Before:* The objective of the study is to determine the suitability of using LLM to provide a standardized scoring framework for self-reported mental health questionnaires.
>
> **This will be achieved by a methodology consisting of the following steps: (1) identify and acquire publicly available mental health datasets that contain textual data and corresponding mental health disorder labels, (2) pre-process and clean the selected dataset to make it suitable for input into LLMs, (3) employ prompt engineering techniques to adapt different LLMs for the task of predicting mental health disorder sub-item labels from textual data, and (4) evaluate the performance of out-of-box LLMs in predicting depression symptoms as marked by individual questionnaire items.**

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**24. E149** · *Hyperedge:* llm core architecture · language understanding generation task · revolve

> *Before:* Meanwhile, the PsychoGAT framework uses LLM to transform traditional scales into interactive novel formats, infer psychological characteristics through players’ behavioral data, and effectively reduce resistance to testing.
>
> **In the concept of combining LLM with projective tests, since language is the core of all psychological fields, and the core architecture of LLMs revolves around language understanding and generation tasks, SCT has greater data interpretability and potential to leverage NLP technology advantages compared to other projective methods that rely on ink blot or image interpretation.**
>
> *After:* Intelligent Agent systems, by standardizing human-machine interaction, can solve the output instability problem of LLMs caused by prompt input variations.

[ x] R1 part of the authors' model  [x ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none /note: the task solved by LLMs is not clear to me here

**25. E150** · *Hyperedge:* bias cultural gender socioeconomic · llm · train dataset lack demographic diversity · may inadvertently reinforce

> *Before:* Privacy and confidentiality are paramount, as LLMs process highly sensitive mental health data.
>
> **Ensuring data security and adherence to privacy laws is essential to protect users’ personal information from misuse or breaches​. Another significant issue is algorithmic bias; LLMs trained on datasets lacking demographic diversity may inadvertently reinforce cultural, gender, or socioeconomic biases, potentially leading to inequitable mental health assessments​. This is particularly problematic in suicide prevention, where accurate assessments are critical.**
>
> *After:* The ‘black box’ nature of LLMs presents another ethical challenge, as the opacity of AI decision-making can make it difficult for clinicians to trust these models or understand their outputs.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [x ] R5 a social phenomenon  [ ] none

**26. E075** · *Hyperedge:* llm · llm can produce humor than average person extent · humor · average person · understand

> *Before:* Our studies pose several new questions.
>
> **If LLMs can produce humor better than the average person, to what extent do they understand it compared to the average person? To what extent can they accurately predict how funny different jokes are for different audiences? Is the capability to feel the emotions associated with appreciating a good joke (i.e., mirth and amusement) necessary to create good jokes? Our studies suggest that the subjective experience of humor may not be required for the production of good humor–merely knowing the patterns that make up comedy may suffice.**
>
> *After:* Future research may fruitfully explore this issue.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**27. E012** · *Hyperedge:* two model · be evaluate · simple rnn language model multi task

> *Before:* Similar results are reported by a8984258r7, but the authors commit to a stronger binary distinction between competence and performance, ultimately stating that their model “is sensitive to linguistic processing factors and probably ultimately unable to induce a more abstract notion of grammaticality.”
>
> **A call for full abstraction, as opposed to a graded view of syntactic abilities, is also expressed in a8984258r37: English artificial sentence pairs (i.e., a grammatical sentence with its ungrammatical counterpart) are automatically built using a non recursive context free grammar, with the intent of minimizing “the semantic or collocational cues that can be used to identify the grammatical sentence.” Two models are evaluated: a simple RNN language model and a multi-task RNN that solves two tasks at the same time, language modeling and a tagging task that superimposes syntactic information, both trained on a Wikipedia subset.**
>
> *After:* Overall, results are varied both between tasks and, for a single benchmark, between different lexical items: a result that, as the authors say “would not be expected if its syntactic representations were fully abstract.” The outcome is however perfectly reasonable in a usage-based framework, if we think of abstraction as induced by the association of specific lexical items with grammatical structure and intentions.

[ x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**28. E042** · *Hyperedge:* llm powered robot

> *Before:* In addition to their out-of-the-box capabilities, fine-tuning LLMs such as OpenAI’s GPT-3, BERT, Google’s PaLM, and T5 for specific HRI tasks has also been shown to enhance real-time robot communication by better mimicking human conversational patterns and behavioral cues, likely due to large-scale pre-training on human-generated text.
>
> **However, LLM-powered robots present two major challenges: hallucination, where the robot deviates from the intended context, and high computational overheads, which may hinder offline deployment on embedded systems such as SHRs with limited processing power and system memory.**
>
> *After:* Due to the opaque and sometimes inconsistent nature of LLM outputs, caution is advised when integrating them into social robots.

[ x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**29. E046** · *Hyperedge:* students · offload · chatgpt · polish result bit get rid em dash

> *Before:* It gives the layman a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious ways.
>
> **I teach at university and this describes my experience with my students using AI to a T. They’ll have a very general idea of the material, which we want them to deepen by doing some sort of project or essay or the like, and they’ll offload it to ChatGPT, polish the results a bit and get rid of the em dashes and then act super surprised when we tell them it’s shitty work. Because like… If you have a very general idea of what you are talking about, it sounds perfectly plausible.**
>
> *After:* I’m an epidemiologist working for a local health department in a team building disease surveillance capacity.

[ ] R1 part of the authors' model  [x ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [] R4 helps people directly  [x ] R5 a social phenomenon  [ ] none

**30. E103** · *Hyperedge:* basic mentalroberta model · allocate · large proportion attention · word

> *Before:* The analysis based on AGRAD aimed to shed light on the models' preference for words falling under specific LIWC categories.
>
> **The basic MentalRoBERTa model allocated the largest proportion of attention to words related to “Cognitive Processes,” followed by “Social Processes” and “Affective Processes,” which aligns with previous research linking cognitive words to rumination, a known sign of mental health conditions and chronic psychological stress [see Turcan et al.].**
>
> *After:* The multi-task fusion models generally maintained the same rank order of these categories but exhibited variations in the percentage of attended words compared to the basic model.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**31. E088** · *Hyperedge:* tf idf svm bert

> *Before:* We assumed classification tasks at level 1 would depend on detection of a few keywords, and thus be easiest.
>
> **Indeed, Tf-idf with SVM and BERT reached classification performances above.80 for these tasks, and even above.90 for celebrity suicide.**
>
> *After:* Performance scores for level 2 tasks, which we assumed to rely on detection of a larger and more varied set of keywords, were generally around.75, with some better exceptions.

[ x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none / note: not clear whether 1 or 3

**32. E108** · *Hyperedge:* bert bv02 · be report · use dataset normalization 0%2e404

> *Before:* The different discussed performance metrics can be calculated from Table 12. They are reported in Table 13.
>
> **From Table 12, it shows that the lowest loss of the different BERT models is (1) 0.443 which is reported by “BERT-BV2” using the “Lemmatized” dataset, (2) 0.371, which is reported by “BERT-LV2” using the “Lemmatized and Filtered” dataset, (3) 0.384 which is reported by “AraElectra” using the “Before Normalization” dataset, (4) 0.330 which is reported by “BERT-BV02T” using the “Before Normalization” dataset, and (5) 0.404 which is reported by “BERT-LV02T” using the “After Normalization” dataset. From Table 13, it shows that the highest WSM value of the different BERT models is (1) 95.26% using the “Before Normalization” dataset, (2) 94.67% using the “After Normalization” dataset, (3) 92.96% using the “Stemmed” dataset, (4) 94.40%, using the “Lemmatized” dataset, (5) 92.91% using the “Stemmed and Filtered” dataset, and (6) 93.49% using the “Lemmatized and Filtered” dataset.**
>
> *After:* The best overall WSM value is 95.26%, produced by the “BERT-BV02T” model and the “Before Normalization” dataset.

[x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none / note: not clear whether 1 or 3

**33. E147** · *Hyperedge:* student user · content llm generated · trust

> *Before:* Indeed, evidence from Cohn et al. suggests that, after engaging with a pseudo-LLM, participants’ anthropomorphic beliefs predicted how trustworthy they found the LLM to be.
>
> **To be sure, students do report being aware that these systems can generate inaccurate content through hallucination; there are even instances where student users would have done better academically if they had trusted LLM-generated content more. But the problem remains: Students remain generally unaware of how often hallucination occurs, meaning that their trust in AI-generated content may be unfounded.**
>
> *After:* We expect this challenge to become even greater as LLMs become further anthropomorphic, persuasive, and potentially even deceptive.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ x] R5 a social phenomenon  [ ] none

**34. E084** · *Hyperedge:* conclusion · gpt 5 mini accuracy · gpt 5 mini accuracy rmet mrmet outperform most human participant ability distribution · accuracy collective · can not match

> *Before:* An exploratory LLM Ensemble analysis combining four architecturally diverse models (GPT-5, GPT-5 mini, Gemini-2.5-Flash, Gemini-2.5-Pro) suggests that cross-architecture diversity provides modest improvement over single-model crowds, yet aggregation benefits still fall well short of bootstrapped human crowds, consistent with evidence that models trained on similar data exhibit correlated failure modes regardless of architectural differences (see Supplementary Tables S15–S17).
>
> **In conclusion, while GPT-5 mini’s accuracy on RMET and MRMET outperforms most human participants across the ability distribution, it cannot match the collective accuracy that emerges from aggregating diverse human judgments via plurality voting, where bootstrapped human crowds reached near-ceiling accuracy while bootstrapped AI crowds generated by GPT-5 mini plateaued well below. However, the path with the greatest promise is not a choice between human intuition and machine consistency; it is combining them.**
>
> *After:* Our findings show that an augmented intelligence strategy, which combines human and AI predictions independently using plurality voting, achieves a level of accuracy that neither AI nor human crowds can reach alone.

[ ] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**35. E082** · *Hyperedge:* subject · ai llm gpt 4 · be integrate · application · improve becalm speech processing accuracy

> *Before:* Examples of the forms of communication with the BeCalm virtual human avatar: (a) voice and (b) chat.
>
> **After the 27th participant was enrolled, it became clear from participant feedback that the coding accuracy of the spoken responses of participants was inadequate, with 80% of participants noting that the VHA was unable to understand their spoken responses and six participants referring to this as “annoying” or “frustrating.” Therefore, between subjects 27 and 28, the AI large language model ChatGPT 4.0 was integrated into the application to improve its speech processing accuracy.**
>
> *After:* We found no evidence of any impact of this change on symptom validation, only on the user experience (see BeCalm usability and acceptability results section).

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its abilities or behaviour are studied  [ x] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**36. E069** · *Hyperedge:* age personality llm ability generate role play prompt rather than variation · be could confidently attribute · observe difference

> *Before:* When a variable has no variance, every observation is identical (e.g., all participants are 50 years old), making it impossible to differentiate between cases.
>
> **Had we introduced age variability, any improvement in predicting other variables would have been ambiguous: (1) Is it due to age being a predictive factor, or (2) is it due to the LLM emulating personality in an age-dependent manner, or a combination of both? By setting the age at 50, which matches the actual age of all study participants whose personalities are being emulated, we ensured that any observed differences could be confidently attributed to the LLM’s ability to generate personality from role-play prompts, rather than age variation.**
>
> *After:* The same rationale applies to country: all ground truth participants were British, and our prompts reflected this.

[ ] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**37. E129** · *Hyperedge:* distribution target class provide demonstration reflect · suggest able recognize · llm · symptom transition

> *Before:* Specifically, gender alignment is defined as the proportion of in-context examples with the same gender as the query subject; age difference denotes the mean absolute age difference between demonstrations and the query subject; and label distribution represents the proportion of demonstrations whose labels match the query label.
>
> **The results show that including in-context examples with more similar label distributions to the target participant is beneficial: recall for the worsening state increases from 0.28 to 0.49, and recall for the less depressed class increases from 0.22 to 0.59 as label alignment improves, suggesting that LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution.**
>
> *After:* Recall for the more depressed class also improves with age similarity (from 0.28 to 0.50), indicating that demographically closer examples may provide more relevant behavioral reference points, though this pattern does not hold for the less depressed class.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**38. E159** · *Hyperedge:* application llm mental health

> *Before:* LLMs would help address insufficient mental health care system capacity and provide efficient or personalized treatments.
>
> **Therefore, the application of LLMs in mental health is expanding across diverse domains.**

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its abilities or behaviour are studied  [x ] R4 helps people directly  [ x] R5 a social phenomenon  [ ] none

**39. E095** · *Hyperedge:* percent · percent be misclassifie · be correctly predict · llm model

> *Before:* The confusion matrix in Figure 4 illustrates how well the top-performing models’ predicted scores align with the raters’ scores across different categories.
>
> **For Step 1, warning signs responses with the high precision scoring system, among those scored as 0 by coders, 54% (19/35) were correctly predicted as 0 by the LLM model, while 31% (11/35) were misclassified as 1, and 14% (5/35) were misclassified as 2.**
>
> *After:* Among responses scored as 1, 88% (121/138) were correctly predicted as 1, while 12% (17/138) were misclassified as 2.

[ ] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

**40. E057** · *Hyperedge:* llm reasoning process

> *Before:* Moreover, human guidance allows for more perspective in the analysis of emotional data.
>
> **LLMs inherently expose their reasoning process and may generate multiple possible outputs, which provides opportunities for diverse interpretations.**
>
> *After:* Humans can select and refine these outputs to ensure they align with the patient’s specific situation.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ x] R3 its abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] none

---

## People — who uses, meets or studies it, or whose data does it work on?

| Trait | Definition |
|---|---|
| **P1** researchers | The article's authors or other researchers. |
| **P2** lay people | Users, participants, patients, students, clients. |
| **P3** professionals | Clinicians, therapists, experts, human coders or raters, teachers — using it, working beside it or as its yardstick. |

**1. E156** · *Hyperedge:* use statistic compute happen · counting algorithm lexical frequency surprisal gpt 2 · algorithm cognitive claim underlie · not want make

> *Before:* Note that we use both computational models as normative models; tools to estimate how much information is in principle available from linguistic context (prediction) or parafoveal perception (preview) on a moment-by-moment basis.
>
> **In other words, we use these models much in the same way as we rely on the counting algorithms used to aggregate lexical frequency statistics: in both cases we are interested in the computed statistic (e.g., lexical surprisal or entropy, or lexical frequency) but we do not want to make any cognitive claim about the underlying algorithm that we happened to use to compute this statistic (e.g., GPT-2 for lexical surprisal, or a counting algorithm for lexical frequency).**
>
> *After:* For more details on the exact choice, and relation to alternative metrics (e.g., GPT-3 or cloze probabilities) see Methods and Discussion.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**2. E137** · *Hyperedge:* datum support compliance relevant protection law health insurance portability accountability act hipaa · pursue · llm

> *Before:* Policies related to data security should be strict and in line with relevant mental health data protection regulations.
>
> **Solutions such as developing on-device storage that does not require transmission of personal data or systems with robust cloud-based encryption, pursuing LLMs that support compliance with relevant data protection laws (eg, Health Insurance Portability and Accountability Act [HIPAA]), and responsibly aggregating and deidentifying mental health data to fine-tune and test models all help to protect confidentiality.**
>
> *After:* Human mental health providers establish trusting relationships with those with whom they work and are obligated to ensure that the nature of the trusting provider-patient relationship does not lead to exploitation or harm.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**3. E099** · *Hyperedge:* language model low perplexity · be necessarily · well match human behavior

> *Before:* We also note that language models may overestimate the surprisal of terms and concepts that become popularized or salient after the models were trained; for example, topics related to the COVID‐19 pandemic were attested in CANDOR but may be out‐of‐distribution for GPT‐2 (though we note that GPT‐2's training data contain a broad range of internet text).
>
> **In this work, we have decided against training or fine‐tuning a language model specifically on conversational data for two reasons: first, evidence does not support the idea that language models with lower perplexities are necessarily a better match to human behavior, and second, training a custom model introduces considerable degrees of experimenter freedom (e.g., training dataset and hyperparameters) over using an off‐the‐shelf, widely used model with an established link to psycholinguistic features like reading time.**
>
> *After:* Future work is needed to test whether our results generalize to different language models and conversation corpora, but our findings of significant fixed effects when including word‐ and participant‐level random effects suggest that the results were not driven by a small number of individual speakers or words.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**4. E091** · *Hyperedge:* open chatgpt support

> *Before:* Based on metacognitive monitoring theory, automation-bias research, and attribution theory, we tested four condition-effect hypotheses.
>
> **H1 predicted that open ChatGPT support would increase final decision confidence relative to independent decision-making.**
>
> *After:* H2 predicted substantial behavioral reliance under open ChatGPT support, with the reflection condition showing lower acceptance of incorrect AI advice.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**5. E024** · *Hyperedge:* session clear framework understand motivational dynamic · provide · llm

> *Before:* To simulate a real-time interview environment, the LLM evaluated each utterance based solely on the information available up to that point in the interview.
>
> **To enhance the consistency and effectiveness of this process, we implemented the experiments utilizing the LangChain v0.0.3131 tools, including `ConversationBufferMemory`, `ChatPromptTemplate`, and message-based inputs like `HumanMessage` and `AIMessage`. `ConversationBufferMemory` was used to maintain context across the session, ensuring that prior exchanges informed the analysis of subsequent utterances. `ChatPromptTemplate` was leveraged to construct prompts that embedded the “spirit” and general principles of MI as system messages, providing the LLM with a clear framework for understanding the motivational dynamics of the session.**
>
> *After:* This structured approach allowed the LLM to analyze data consistently and reliably, converting string data into message-based formats that aligned with the nuances of MI.

[ x] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**6. E136** · *Hyperedge:* system integration llm robot dialogue · follow

> *Before:* Understanding these relationships is essential for informing adaptive robot design and deployment strategies that are inclusive and responsive to diverse user needs.
>
> **Given these gaps, this study investigated the deployment of a SAR in a hospital geriatric unit, focusing on three main objectives (1) to assess changes in system performance and interaction success following the integration of an LLM into the robot’s dialogue system, comparing 2 experimental waves; (2) to examine the relationships between robot errors, interaction success, and user engagement, considering verbal, physical, and emotional dimensions; and (3) to explore how user characteristics relate to system performance and subjective evaluations of acceptability and usability.**
>
> *After:* By combining quantitative measures of performance, engagement, and user ratings with qualitative analysis of participant perceptions, this study provides a real-world grounded perspective on the opportunities and challenges of SAR deployment in aging care contexts.

[x ] P1 researchers  [x ] P2 lay people  [ ] P3 professionals  [ ] none

**7. E027** · *Hyperedge:* final model architecture · see · comprise · input layer variable size preprocessing pre trained albert encoder variation

> *Before:* The rather small test split still resulted in a sizeable sample size and was deemed sufficient for detecting overfitting of the validation set during hyperparameter tuning.
>
> **The final model architecture (see Fig. 3) comprised an input layer with variable input size, a preprocessing layer, a pre-trained ALBERT encoder (https://www.kaggle.com/models/ tensorflow/albert/frameworks/tensorFlow2/ variations/en-base/versions/2, accessed 22.11.2023.) with 12 hidden layers/transformer blocks having the size of 768 units with GeLu activation and 12 attention heads, a dropout layer with dropout value 0.1 to prevent overfitting and a final dense layer with linear activation for predicting into the 3 VAD classes.**
>
> *After:* 10.7717/peerjcs.2104/fig-3 Figure 3 Architecture of the created ALBERT-based model for dimensional emotion recognition.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**8. E142** · *Hyperedge:* model bert · pre train general corpus · will have · predictive power

> *Before:* Beyond the issues discussed thus far, a10620349r25 point out that the isolated investigation of text data overlooks the likely interaction with non-text features such as the age of participants – a hypothesis supported by several other authors’ findings.
>
> **Hence, the main motives driving this research are (1) the open question of how to best combine automated text analysis with non-text features to optimize resource allocation in DMHIs, (2) the hypothesis that previous performances of word embeddings in DMHIs are limited by the subsequent classification models used, not the word embeddings themselves, and (3) the proposition that a BERT model pre-trained on a general corpus will have predictive power in the intervention setting as well.**
>
> *After:* Joining the rising efforts of ML applications and automatization in the health sector, we tackle the problem of machine-learning-aided decision-making in E-mental health research.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**9. E094** · *Hyperedge:* llm powered chatbot

> *Before:* Most of these interventions position the chatbot as a different entity, like a digital therapist.
>
> **However, LLM-powered chatbots may have the capability to enact more convincing alternative roles, offering novel therapeutic approaches beyond traditional digital therapy paradigms.**
>
> *After:* One promising application of LLM chatbots in mental health involves enabling goal pursuit, an aspect of functioning compromised in various mental health conditions, including depression, addiction, and schizophrenia.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**10. E056** · *Hyperedge:* llm · decide · memory usage new movement creation

> *Before:* Alter3 then autonomously revises the corresponding code.
>
> **Once the movement is refined, it is saved in a JSON database with descriptive labels such as “Holding the guitar” or “Tapping the chin thoughtfully.” For motion generation with prompt2, the JsonToolkit facilitates database searches for these labels, with the LLM deciding on memory usage and new movement creation.**
>
> *After:* (b) Comparison of scores with and without feedback.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**11. E138** · *Hyperedge:* chatgpt · chatgpt judge be not significantly correlate · be · inconsistent

> *Before:* Using some prompt engineering, we transcribed the human rules of the EPOC test regarding how it should grade different kinds of stories.
>
> **Convinced that it could do the job, “Code Interpreter” scored the different stories according to the human rules (Score 1 equals minimal story (usually a single sentence that combines elements from the title or elements provided) or off-topic to original story, well-constructed with many details, very good integration of the meaning of the title or the characters imposed in the instructions) but ChatGPT was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.**
>
> *After:* Indeed, its scores (IV1:; IV2:) did not correlate well with those of the experimenters, and the correlations were not significantly different from zero correlation (from to 0.14; NS, see Table 4).

[ ] P1 researchers  [ ] P2 lay people  [x ] P3 professionals  [ ] none

**12. E107** · *Hyperedge:* llm4cbt naive llm

> **We evaluate LLM4CBT and naïve LLM on real conversation datasets, HOPE and HighQuality.**
>
> *After:* Each data sample contains the conversation between the human patient and the human therapist.

[ ] P1 researchers  [x ] P2 lay people  [ x] P3 professionals  [ ] none

**13. E086** · *Hyperedge:* start use · genai tool chatgpt similar application

> *Before:* The goal was to identify new organizational and individual effects of the implementation and use of GenAI.
>
> **Examples of these questions contained: Thinking about your everyday work: What has changed for you since you started using GenAI tools like ChatGPT or similar applications?,” “How do you typically deal with the outputs GenAI provides? What’s your process for deciding whether to trust or adjust them?” or “In what ways, if any, has GenAI influenced how you develop your skills or think about your own expertise?.” The full interview guidelines can be found in the Supplementary material.**
>
> *After:* Each interview lasted between 35 and 48 min.

[ ] P1 researchers  [x ] P2 lay people  [ ] P3 professionals  [x ] none / note: lay users are assumed as being asked the question, so not sure which to choose

**14. E134** · *Hyperedge:* document minilm l6 v2 sentence transformer model capable capture semantic similarity · use

> **The preprocessed posts were then passed to the BERTopic model following 6 steps: (1) transforming documents into numerical representations using all-MiniLM-L6-v2, a sentence transformer model capable of capturing semantic similarity between documents; (2) using Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensionality of input embeddings, preparing them for topic clustering; (3) applying Hierarchical Density-Based Spatial Clustering of Applications with Noise (HDBSCAN), a hierarchical clustering algorithm, to find the natural groupings or topic structure of the documents; (4) implementing sklearn’s CountVectorizer to convert the collection of documents to a matrix of token counts, namely a bag-of-words representation; (5) adding a c-TF-IDF representation to the BERTopic model, with additional BM-25 weighting to reduce frequent words in topic generation; and (6) fine-tuning the BERTopic representation by adjusting hyperparameters, including n_neighbors, n_components, min_dist, min_cluster_size, and min_samples.**

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**15. E090** · *Hyperedge:* capture · bert · contextual relationship word · word process entire sequence

> *Before:* When used with the CNN and LSTM models, these feature selection techniques improve performance.
>
> **As mentioned before, CNNs excel at capturing localized patterns in sequential data by making them well suited for text classification, LSTM networks capture long-term dependencies and are effective for modeling sequential data with complex temporal dynamics, and BERT captures contextual relationships between words by processing the entire sequence of words simultaneously.**

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**16. E003** · *Hyperedge:* embed · concrete social robot architecture rule based dialog decision module hybrid xai iai pipeline · architecture needs based self explanatory llm · decision separate explanation layer · knowledge graph intention recognition framework

> *Before:* Table 1 highlights the evolution and timeline of key milestones of XAI and IAI over a decade (2015–2025 and beyond), emphasizing key developments across four distinct eras: Foundational (early foundational robotics architectures), Transitional (user-centered UX approaches), Maturation (domain-specific applications), and Advanced/Next-Generation (long-term HRI relationships and future robotics frameworks) Eras, and indicating, for each era, how interpretable mechanisms are instantiated in social robot architectures and interaction modalities, as well as their emerging societal implications.
>
> **In synthesizing the selected studies, we explicitly traced how interpretable systems were embedded into concrete social robot architectures (e.g., rule-based dialog and decision modules, hybrid XAI–IAI pipelines that separate decision and explanation layers, needs-based self-explanatory architectures, and LLM–knowledge-graph intention recognition frameworks) and how these designs shaped user-facing behavior in healthcare, retail, education, and public service domains.**
>
> *After:* We also examined societal implications, including long-term trust, anthropomorphism and attachment, cross-cultural acceptance, and alignment with emerging regulatory frameworks such as the EU AI Act, particularly for vulnerable populations and public-sector deployments.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**17. E015** · *Hyperedge:* use · llm clinically specialized ml algorithm · assist user complete therapeutic exercise psychoeducation lesson cbt activity

> *Before:* It can be used in-between therapy sessions, while waiting to start therapy, or as a standalone tool without therapist involvement.
>
> **The intervention is centered around an AI-powered conversational chatbot that uses LLMs and clinically-specialized ML algorithms to assist users in completing therapeutic exercises (psychoeducation lessons and CBT activities), provide emotional support (through the “Let’s Chat” feature), and guide users through structured problem exploration sessions and clinically-personalized exercise suggestions (referred to as “guided sessions”).**
>
> *After:* The primary aim of the app is to facilitate self-directed engagement with therapeutic materials, enabling patients to independently apply clinically-validated techniques in their daily lives.

[ ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**18. E144** · *Hyperedge:* human participant llm

> *Before:* Analyzing LLM-derived psychological features within these categories allows us to examine whether the correspondence with human ratings varied across lexical classes.
>
> **We next assessed the degree to which the predictability of each psychological feature for AoA was similar or different between human participants and LLMs.**
>
> *After:* We calculated Spearman's correlation coefficient between the words’ AoA and psychological features and the differences in these coefficients between humans and LLMs.

[ ] P1 researchers  [ x] P2 lay people  [] P3 professionals  [ ] none /note: however it is not clear whether human participants were experts or not

**19. E146** · *Hyperedge:* llm vr cbt system

> *Before:* However, studies that integrate an LLM-RAG-supported virtual agent, VR-based academic stress contexts, and CBT procedures, and empirically examine this integration through a randomized controlled design, remain limited.
>
> **This study developed an LLM-VR-CBT system that integrates an LLM-RAG-supported virtual agent with VR-based academic stress contexts.**
>
> *After:* Within a CBT framework, we preliminarily examined its short-term intervention effects on academic anxiety among university students.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**20. E148** · *Hyperedge:* be ask draw would probably · chatgpt · picture polar scientist · picture · middle aged man big beard

> *Before:* A lot of the needed equipment and clothing is designed for men, and it is in general easier for men than women to be out on cruises and field work when it comes to sanitary conditions.
>
> **“(…) if you were to ask Chat GPT to draw you a picture of a polar scientist it would probably be a middle-aged man with a big beard and we're trying to get away from that you know, we're trying to make sure that maybe smaller women can understand that they can play an active role as well you know, that logistically that's always been a bit of a problem because when you start looking at survival suits and so on they tend to always be large sizes.” (Teacher 1)**
>
> *After:* Staff at UNIS told us that they are actively trying to combat these stereotypes, making the student environment more inclusive.

[ x] P1 researchers  [ ] P2 lay people  [ x] P3 professionals  [ ] none

**21. E087** · *Hyperedge:* embed process yield · bert based network

> *Before:* Diagram of a multimodal model for analyzing video, text, and audio data.
>
> **Video frames undergo patch embedding and attention via TimeSformer, outputting Feature A. Text is tokenized, embedded, and processed through a BERT-based network to yield Feature B. Audio is split into MFCC and eGeMAPS features, processed, producing Features C and D. All features undergo fusion via Kronecker product.**
>
> *After:* The result passes through residual blocks, culminating in a BDI-II score prediction.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**22. E111** · *Hyperedge:* german bert model

> *Before:* For the current task, the German language model bert-base-german-uncased was used.
>
> **The German BERT model is based on BERTBASE (12 encoder layers, 768 hidden units, 12-self-attention heads, 110 m parameters) and has been pre-trained on a German Wikipedia and OpenLegalData dump and news articles.**
>
> *After:* For fine-tuning, a regression head (linear layer) was added on top of the output by implementing BertForSequenceClassification.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**23. E011** · *Hyperedge:* mental health textual datum disorder label task predict subitem · llm different · adapt

> *Before:* The objective of the study is to determine the suitability of using LLM to provide a standardized scoring framework for self-reported mental health questionnaires.
>
> **This will be achieved by a methodology consisting of the following steps: (1) identify and acquire publicly available mental health datasets that contain textual data and corresponding mental health disorder labels, (2) pre-process and clean the selected dataset to make it suitable for input into LLMs, (3) employ prompt engineering techniques to adapt different LLMs for the task of predicting mental health disorder sub-item labels from textual data, and (4) evaluate the performance of out-of-box LLMs in predicting depression symptoms as marked by individual questionnaire items.**

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**24. E149** · *Hyperedge:* llm core architecture · language understanding generation task · revolve

> *Before:* Meanwhile, the PsychoGAT framework uses LLM to transform traditional scales into interactive novel formats, infer psychological characteristics through players’ behavioral data, and effectively reduce resistance to testing.
>
> **In the concept of combining LLM with projective tests, since language is the core of all psychological fields, and the core architecture of LLMs revolves around language understanding and generation tasks, SCT has greater data interpretability and potential to leverage NLP technology advantages compared to other projective methods that rely on ink blot or image interpretation.**
>
> *After:* Intelligent Agent systems, by standardizing human-machine interaction, can solve the output instability problem of LLMs caused by prompt input variations.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**25. E150** · *Hyperedge:* bias cultural gender socioeconomic · llm · train dataset lack demographic diversity · may inadvertently reinforce

> *Before:* Privacy and confidentiality are paramount, as LLMs process highly sensitive mental health data.
>
> **Ensuring data security and adherence to privacy laws is essential to protect users’ personal information from misuse or breaches​. Another significant issue is algorithmic bias; LLMs trained on datasets lacking demographic diversity may inadvertently reinforce cultural, gender, or socioeconomic biases, potentially leading to inequitable mental health assessments​. This is particularly problematic in suicide prevention, where accurate assessments are critical.**
>
> *After:* The ‘black box’ nature of LLMs presents another ethical challenge, as the opacity of AI decision-making can make it difficult for clinicians to trust these models or understand their outputs.

[ ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**26. E075** · *Hyperedge:* llm · llm can produce humor than average person extent · humor · average person · understand

> *Before:* Our studies pose several new questions.
>
> **If LLMs can produce humor better than the average person, to what extent do they understand it compared to the average person? To what extent can they accurately predict how funny different jokes are for different audiences? Is the capability to feel the emotions associated with appreciating a good joke (i.e., mirth and amusement) necessary to create good jokes? Our studies suggest that the subjective experience of humor may not be required for the production of good humor–merely knowing the patterns that make up comedy may suffice.**
>
> *After:* Future research may fruitfully explore this issue.

[ x] P1 researchers  [x ] P2 lay people  [ ] P3 professionals  [ ] none

**27. E012** · *Hyperedge:* two model · be evaluate · simple rnn language model multi task

> *Before:* Similar results are reported by a8984258r7, but the authors commit to a stronger binary distinction between competence and performance, ultimately stating that their model “is sensitive to linguistic processing factors and probably ultimately unable to induce a more abstract notion of grammaticality.”
>
> **A call for full abstraction, as opposed to a graded view of syntactic abilities, is also expressed in a8984258r37: English artificial sentence pairs (i.e., a grammatical sentence with its ungrammatical counterpart) are automatically built using a non recursive context free grammar, with the intent of minimizing “the semantic or collocational cues that can be used to identify the grammatical sentence.” Two models are evaluated: a simple RNN language model and a multi-task RNN that solves two tasks at the same time, language modeling and a tagging task that superimposes syntactic information, both trained on a Wikipedia subset.**
>
> *After:* Overall, results are varied both between tasks and, for a single benchmark, between different lexical items: a result that, as the authors say “would not be expected if its syntactic representations were fully abstract.” The outcome is however perfectly reasonable in a usage-based framework, if we think of abstraction as induced by the association of specific lexical items with grammatical structure and intentions.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**28. E042** · *Hyperedge:* llm powered robot

> *Before:* In addition to their out-of-the-box capabilities, fine-tuning LLMs such as OpenAI’s GPT-3, BERT, Google’s PaLM, and T5 for specific HRI tasks has also been shown to enhance real-time robot communication by better mimicking human conversational patterns and behavioral cues, likely due to large-scale pre-training on human-generated text.
>
> **However, LLM-powered robots present two major challenges: hallucination, where the robot deviates from the intended context, and high computational overheads, which may hinder offline deployment on embedded systems such as SHRs with limited processing power and system memory.**
>
> *After:* Due to the opaque and sometimes inconsistent nature of LLM outputs, caution is advised when integrating them into social robots.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**29. E046** · *Hyperedge:* students · offload · chatgpt · polish result bit get rid em dash

> *Before:* It gives the layman a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious ways.
>
> **I teach at university and this describes my experience with my students using AI to a T. They’ll have a very general idea of the material, which we want them to deepen by doing some sort of project or essay or the like, and they’ll offload it to ChatGPT, polish the results a bit and get rid of the em dashes and then act super surprised when we tell them it’s shitty work. Because like… If you have a very general idea of what you are talking about, it sounds perfectly plausible.**
>
> *After:* I’m an epidemiologist working for a local health department in a team building disease surveillance capacity.

[ ] P1 researchers  [x ] P2 lay people  [ x] P3 professionals  [ ] none

**30. E103** · *Hyperedge:* basic mentalroberta model · allocate · large proportion attention · word

> *Before:* The analysis based on AGRAD aimed to shed light on the models' preference for words falling under specific LIWC categories.
>
> **The basic MentalRoBERTa model allocated the largest proportion of attention to words related to “Cognitive Processes,” followed by “Social Processes” and “Affective Processes,” which aligns with previous research linking cognitive words to rumination, a known sign of mental health conditions and chronic psychological stress [see Turcan et al.].**
>
> *After:* The multi-task fusion models generally maintained the same rank order of these categories but exhibited variations in the percentage of attended words compared to the basic model.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**31. E088** · *Hyperedge:* tf idf svm bert

> *Before:* We assumed classification tasks at level 1 would depend on detection of a few keywords, and thus be easiest.
>
> **Indeed, Tf-idf with SVM and BERT reached classification performances above.80 for these tasks, and even above.90 for celebrity suicide.**
>
> *After:* Performance scores for level 2 tasks, which we assumed to rely on detection of a larger and more varied set of keywords, were generally around.75, with some better exceptions.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**32. E108** · *Hyperedge:* bert bv02 · be report · use dataset normalization 0%2e404

> *Before:* The different discussed performance metrics can be calculated from Table 12. They are reported in Table 13.
>
> **From Table 12, it shows that the lowest loss of the different BERT models is (1) 0.443 which is reported by “BERT-BV2” using the “Lemmatized” dataset, (2) 0.371, which is reported by “BERT-LV2” using the “Lemmatized and Filtered” dataset, (3) 0.384 which is reported by “AraElectra” using the “Before Normalization” dataset, (4) 0.330 which is reported by “BERT-BV02T” using the “Before Normalization” dataset, and (5) 0.404 which is reported by “BERT-LV02T” using the “After Normalization” dataset. From Table 13, it shows that the highest WSM value of the different BERT models is (1) 95.26% using the “Before Normalization” dataset, (2) 94.67% using the “After Normalization” dataset, (3) 92.96% using the “Stemmed” dataset, (4) 94.40%, using the “Lemmatized” dataset, (5) 92.91% using the “Stemmed and Filtered” dataset, and (6) 93.49% using the “Lemmatized and Filtered” dataset.**
>
> *After:* The best overall WSM value is 95.26%, produced by the “BERT-BV02T” model and the “Before Normalization” dataset.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**33. E147** · *Hyperedge:* student user · content llm generated · trust

> *Before:* Indeed, evidence from Cohn et al. suggests that, after engaging with a pseudo-LLM, participants’ anthropomorphic beliefs predicted how trustworthy they found the LLM to be.
>
> **To be sure, students do report being aware that these systems can generate inaccurate content through hallucination; there are even instances where student users would have done better academically if they had trusted LLM-generated content more. But the problem remains: Students remain generally unaware of how often hallucination occurs, meaning that their trust in AI-generated content may be unfounded.**
>
> *After:* We expect this challenge to become even greater as LLMs become further anthropomorphic, persuasive, and potentially even deceptive.

[ ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**34. E084** · *Hyperedge:* conclusion · gpt 5 mini accuracy · gpt 5 mini accuracy rmet mrmet outperform most human participant ability distribution · accuracy collective · can not match

> *Before:* An exploratory LLM Ensemble analysis combining four architecturally diverse models (GPT-5, GPT-5 mini, Gemini-2.5-Flash, Gemini-2.5-Pro) suggests that cross-architecture diversity provides modest improvement over single-model crowds, yet aggregation benefits still fall well short of bootstrapped human crowds, consistent with evidence that models trained on similar data exhibit correlated failure modes regardless of architectural differences (see Supplementary Tables S15–S17).
>
> **In conclusion, while GPT-5 mini’s accuracy on RMET and MRMET outperforms most human participants across the ability distribution, it cannot match the collective accuracy that emerges from aggregating diverse human judgments via plurality voting, where bootstrapped human crowds reached near-ceiling accuracy while bootstrapped AI crowds generated by GPT-5 mini plateaued well below. However, the path with the greatest promise is not a choice between human intuition and machine consistency; it is combining them.**
>
> *After:* Our findings show that an augmented intelligence strategy, which combines human and AI predictions independently using plurality voting, achieves a level of accuracy that neither AI nor human crowds can reach alone.

[ ] P1 researchers  [x ] P2 lay people  [x ] P3 professionals  [ ] none /note: it is not clear whether human participants are laymen or experts

**35. E082** · *Hyperedge:* subject · ai llm gpt 4 · be integrate · application · improve becalm speech processing accuracy

> *Before:* Examples of the forms of communication with the BeCalm virtual human avatar: (a) voice and (b) chat.
>
> **After the 27th participant was enrolled, it became clear from participant feedback that the coding accuracy of the spoken responses of participants was inadequate, with 80% of participants noting that the VHA was unable to understand their spoken responses and six participants referring to this as “annoying” or “frustrating.” Therefore, between subjects 27 and 28, the AI large language model ChatGPT 4.0 was integrated into the application to improve its speech processing accuracy.**
>
> *After:* We found no evidence of any impact of this change on symptom validation, only on the user experience (see BeCalm usability and acceptability results section).

[ ] P1 researchers  [x ] P2 lay people  [x ] P3 professionals  [ ] none /note: it is not clear whether human participants are laymen or experts

**36. E069** · *Hyperedge:* age personality llm ability generate role play prompt rather than variation · be could confidently attribute · observe difference

> *Before:* When a variable has no variance, every observation is identical (e.g., all participants are 50 years old), making it impossible to differentiate between cases.
>
> **Had we introduced age variability, any improvement in predicting other variables would have been ambiguous: (1) Is it due to age being a predictive factor, or (2) is it due to the LLM emulating personality in an age-dependent manner, or a combination of both? By setting the age at 50, which matches the actual age of all study participants whose personalities are being emulated, we ensured that any observed differences could be confidently attributed to the LLM’s ability to generate personality from role-play prompts, rather than age variation.**
>
> *After:* The same rationale applies to country: all ground truth participants were British, and our prompts reflected this.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**37. E129** · *Hyperedge:* distribution target class provide demonstration reflect · suggest able recognize · llm · symptom transition

> *Before:* Specifically, gender alignment is defined as the proportion of in-context examples with the same gender as the query subject; age difference denotes the mean absolute age difference between demonstrations and the query subject; and label distribution represents the proportion of demonstrations whose labels match the query label.
>
> **The results show that including in-context examples with more similar label distributions to the target participant is beneficial: recall for the worsening state increases from 0.28 to 0.49, and recall for the less depressed class increases from 0.22 to 0.59 as label alignment improves, suggesting that LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution.**
>
> *After:* Recall for the more depressed class also improves with age similarity (from 0.28 to 0.50), indicating that demographically closer examples may provide more relevant behavioral reference points, though this pattern does not hold for the less depressed class.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**38. E159** · *Hyperedge:* application llm mental health

> *Before:* LLMs would help address insufficient mental health care system capacity and provide efficient or personalized treatments.
>
> **Therefore, the application of LLMs in mental health is expanding across diverse domains.**

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none / note: researchers are not directly mentioned but they are those who apply LLMs

**39. E095** · *Hyperedge:* percent · percent be misclassifie · be correctly predict · llm model

> *Before:* The confusion matrix in Figure 4 illustrates how well the top-performing models’ predicted scores align with the raters’ scores across different categories.
>
> **For Step 1, warning signs responses with the high precision scoring system, among those scored as 0 by coders, 54% (19/35) were correctly predicted as 0 by the LLM model, while 31% (11/35) were misclassified as 1, and 14% (5/35) were misclassified as 2.**
>
> *After:* Among responses scored as 1, 88% (121/138) were correctly predicted as 1, while 12% (17/138) were misclassified as 2.

[ ] P1 researchers  [ ] P2 lay people  [x ] P3 professionals  [ ] none

**40. E057** · *Hyperedge:* llm reasoning process

> *Before:* Moreover, human guidance allows for more perspective in the analysis of emotional data.
>
> **LLMs inherently expose their reasoning process and may generate multiple possible outputs, which provides opportunities for diverse interpretations.**
>
> *After:* Humans can select and refine these outputs to ensure they align with the patient’s specific situation.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

---

## Comparison — what is it compared with?

| Trait | Definition |
|---|---|
| **C1** humans | Its output or performance is set against people's. |
| **C2** other models or benchmarks | Other computational models, earlier versions, benchmark scores. |
| **C3** established practice | Existing non-LLM practice or services: rating scales, rule-based scripts, usual therapy, a search engine. |

**1. E156** · *Hyperedge:* use statistic compute happen · counting algorithm lexical frequency surprisal gpt 2 · algorithm cognitive claim underlie · not want make

> *Before:* Note that we use both computational models as normative models; tools to estimate how much information is in principle available from linguistic context (prediction) or parafoveal perception (preview) on a moment-by-moment basis.
>
> **In other words, we use these models much in the same way as we rely on the counting algorithms used to aggregate lexical frequency statistics: in both cases we are interested in the computed statistic (e.g., lexical surprisal or entropy, or lexical frequency) but we do not want to make any cognitive claim about the underlying algorithm that we happened to use to compute this statistic (e.g., GPT-2 for lexical surprisal, or a counting algorithm for lexical frequency).**
>
> *After:* For more details on the exact choice, and relation to alternative metrics (e.g., GPT-3 or cloze probabilities) see Methods and Discussion.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none / note: not sure if there is any comparison here

**2. E137** · *Hyperedge:* datum support compliance relevant protection law health insurance portability accountability act hipaa · pursue · llm

> *Before:* Policies related to data security should be strict and in line with relevant mental health data protection regulations.
>
> **Solutions such as developing on-device storage that does not require transmission of personal data or systems with robust cloud-based encryption, pursuing LLMs that support compliance with relevant data protection laws (eg, Health Insurance Portability and Accountability Act [HIPAA]), and responsibly aggregating and deidentifying mental health data to fine-tune and test models all help to protect confidentiality.**
>
> *After:* Human mental health providers establish trusting relationships with those with whom they work and are obligated to ensure that the nature of the trusting provider-patient relationship does not lead to exploitation or harm.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**3. E099** · *Hyperedge:* language model low perplexity · be necessarily · well match human behavior

> *Before:* We also note that language models may overestimate the surprisal of terms and concepts that become popularized or salient after the models were trained; for example, topics related to the COVID‐19 pandemic were attested in CANDOR but may be out‐of‐distribution for GPT‐2 (though we note that GPT‐2's training data contain a broad range of internet text).
>
> **In this work, we have decided against training or fine‐tuning a language model specifically on conversational data for two reasons: first, evidence does not support the idea that language models with lower perplexities are necessarily a better match to human behavior, and second, training a custom model introduces considerable degrees of experimenter freedom (e.g., training dataset and hyperparameters) over using an off‐the‐shelf, widely used model with an established link to psycholinguistic features like reading time.**
>
> *After:* Future work is needed to test whether our results generalize to different language models and conversation corpora, but our findings of significant fixed effects when including word‐ and participant‐level random effects suggest that the results were not driven by a small number of individual speakers or words.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**4. E091** · *Hyperedge:* open chatgpt support

> *Before:* Based on metacognitive monitoring theory, automation-bias research, and attribution theory, we tested four condition-effect hypotheses.
>
> **H1 predicted that open ChatGPT support would increase final decision confidence relative to independent decision-making.**
>
> *After:* H2 predicted substantial behavioral reliance under open ChatGPT support, with the reflection condition showing lower acceptance of incorrect AI advice.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**5. E024** · *Hyperedge:* session clear framework understand motivational dynamic · provide · llm

> *Before:* To simulate a real-time interview environment, the LLM evaluated each utterance based solely on the information available up to that point in the interview.
>
> **To enhance the consistency and effectiveness of this process, we implemented the experiments utilizing the LangChain v0.0.3131 tools, including `ConversationBufferMemory`, `ChatPromptTemplate`, and message-based inputs like `HumanMessage` and `AIMessage`. `ConversationBufferMemory` was used to maintain context across the session, ensuring that prior exchanges informed the analysis of subsequent utterances. `ChatPromptTemplate` was leveraged to construct prompts that embedded the “spirit” and general principles of MI as system messages, providing the LLM with a clear framework for understanding the motivational dynamics of the session.**
>
> *After:* This structured approach allowed the LLM to analyze data consistently and reliably, converting string data into message-based formats that aligned with the nuances of MI.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**6. E136** · *Hyperedge:* system integration llm robot dialogue · follow

> *Before:* Understanding these relationships is essential for informing adaptive robot design and deployment strategies that are inclusive and responsive to diverse user needs.
>
> **Given these gaps, this study investigated the deployment of a SAR in a hospital geriatric unit, focusing on three main objectives (1) to assess changes in system performance and interaction success following the integration of an LLM into the robot’s dialogue system, comparing 2 experimental waves; (2) to examine the relationships between robot errors, interaction success, and user engagement, considering verbal, physical, and emotional dimensions; and (3) to explore how user characteristics relate to system performance and subjective evaluations of acceptability and usability.**
>
> *After:* By combining quantitative measures of performance, engagement, and user ratings with qualitative analysis of participant perceptions, this study provides a real-world grounded perspective on the opportunities and challenges of SAR deployment in aging care contexts.

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**7. E027** · *Hyperedge:* final model architecture · see · comprise · input layer variable size preprocessing pre trained albert encoder variation

> *Before:* The rather small test split still resulted in a sizeable sample size and was deemed sufficient for detecting overfitting of the validation set during hyperparameter tuning.
>
> **The final model architecture (see Fig. 3) comprised an input layer with variable input size, a preprocessing layer, a pre-trained ALBERT encoder (https://www.kaggle.com/models/ tensorflow/albert/frameworks/tensorFlow2/ variations/en-base/versions/2, accessed 22.11.2023.) with 12 hidden layers/transformer blocks having the size of 768 units with GeLu activation and 12 attention heads, a dropout layer with dropout value 0.1 to prevent overfitting and a final dense layer with linear activation for predicting into the 3 VAD classes.**
>
> *After:* 10.7717/peerjcs.2104/fig-3 Figure 3 Architecture of the created ALBERT-based model for dimensional emotion recognition.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**8. E142** · *Hyperedge:* model bert · pre train general corpus · will have · predictive power

> *Before:* Beyond the issues discussed thus far, a10620349r25 point out that the isolated investigation of text data overlooks the likely interaction with non-text features such as the age of participants – a hypothesis supported by several other authors’ findings.
>
> **Hence, the main motives driving this research are (1) the open question of how to best combine automated text analysis with non-text features to optimize resource allocation in DMHIs, (2) the hypothesis that previous performances of word embeddings in DMHIs are limited by the subsequent classification models used, not the word embeddings themselves, and (3) the proposition that a BERT model pre-trained on a general corpus will have predictive power in the intervention setting as well.**
>
> *After:* Joining the rising efforts of ML applications and automatization in the health sector, we tackle the problem of machine-learning-aided decision-making in E-mental health research.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**9. E094** · *Hyperedge:* llm powered chatbot

> *Before:* Most of these interventions position the chatbot as a different entity, like a digital therapist.
>
> **However, LLM-powered chatbots may have the capability to enact more convincing alternative roles, offering novel therapeutic approaches beyond traditional digital therapy paradigms.**
>
> *After:* One promising application of LLM chatbots in mental health involves enabling goal pursuit, an aspect of functioning compromised in various mental health conditions, including depression, addiction, and schizophrenia.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**10. E056** · *Hyperedge:* llm · decide · memory usage new movement creation

> *Before:* Alter3 then autonomously revises the corresponding code.
>
> **Once the movement is refined, it is saved in a JSON database with descriptive labels such as “Holding the guitar” or “Tapping the chin thoughtfully.” For motion generation with prompt2, the JsonToolkit facilitates database searches for these labels, with the LLM deciding on memory usage and new movement creation.**
>
> *After:* (b) Comparison of scores with and without feedback.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**11. E138** · *Hyperedge:* chatgpt · chatgpt judge be not significantly correlate · be · inconsistent

> *Before:* Using some prompt engineering, we transcribed the human rules of the EPOC test regarding how it should grade different kinds of stories.
>
> **Convinced that it could do the job, “Code Interpreter” scored the different stories according to the human rules (Score 1 equals minimal story (usually a single sentence that combines elements from the title or elements provided) or off-topic to original story, well-constructed with many details, very good integration of the meaning of the title or the characters imposed in the instructions) but ChatGPT was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.**
>
> *After:* Indeed, its scores (IV1:; IV2:) did not correlate well with those of the experimenters, and the correlations were not significantly different from zero correlation (from to 0.14; NS, see Table 4).

[ x] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**12. E107** · *Hyperedge:* llm4cbt naive llm

> **We evaluate LLM4CBT and naïve LLM on real conversation datasets, HOPE and HighQuality.**
>
> *After:* Each data sample contains the conversation between the human patient and the human therapist.

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**13. E086** · *Hyperedge:* start use · genai tool chatgpt similar application

> *Before:* The goal was to identify new organizational and individual effects of the implementation and use of GenAI.
>
> **Examples of these questions contained: Thinking about your everyday work: What has changed for you since you started using GenAI tools like ChatGPT or similar applications?,” “How do you typically deal with the outputs GenAI provides? What’s your process for deciding whether to trust or adjust them?” or “In what ways, if any, has GenAI influenced how you develop your skills or think about your own expertise?.” The full interview guidelines can be found in the Supplementary material.**
>
> *After:* Each interview lasted between 35 and 48 min.

[ ] C1 humans  [ ] C2 other models or benchmarks  [x ] C3 established practice  [x ] none /note: llm use is compared with no llm use so not sure whether to classify it as c3 or none

**14. E134** · *Hyperedge:* document minilm l6 v2 sentence transformer model capable capture semantic similarity · use

> **The preprocessed posts were then passed to the BERTopic model following 6 steps: (1) transforming documents into numerical representations using all-MiniLM-L6-v2, a sentence transformer model capable of capturing semantic similarity between documents; (2) using Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensionality of input embeddings, preparing them for topic clustering; (3) applying Hierarchical Density-Based Spatial Clustering of Applications with Noise (HDBSCAN), a hierarchical clustering algorithm, to find the natural groupings or topic structure of the documents; (4) implementing sklearn’s CountVectorizer to convert the collection of documents to a matrix of token counts, namely a bag-of-words representation; (5) adding a c-TF-IDF representation to the BERTopic model, with additional BM-25 weighting to reduce frequent words in topic generation; and (6) fine-tuning the BERTopic representation by adjusting hyperparameters, including n_neighbors, n_components, min_dist, min_cluster_size, and min_samples.**

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**15. E090** · *Hyperedge:* capture · bert · contextual relationship word · word process entire sequence

> *Before:* When used with the CNN and LSTM models, these feature selection techniques improve performance.
>
> **As mentioned before, CNNs excel at capturing localized patterns in sequential data by making them well suited for text classification, LSTM networks capture long-term dependencies and are effective for modeling sequential data with complex temporal dynamics, and BERT captures contextual relationships between words by processing the entire sequence of words simultaneously.**

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**16. E003** · *Hyperedge:* embed · concrete social robot architecture rule based dialog decision module hybrid xai iai pipeline · architecture needs based self explanatory llm · decision separate explanation layer · knowledge graph intention recognition framework

> *Before:* Table 1 highlights the evolution and timeline of key milestones of XAI and IAI over a decade (2015–2025 and beyond), emphasizing key developments across four distinct eras: Foundational (early foundational robotics architectures), Transitional (user-centered UX approaches), Maturation (domain-specific applications), and Advanced/Next-Generation (long-term HRI relationships and future robotics frameworks) Eras, and indicating, for each era, how interpretable mechanisms are instantiated in social robot architectures and interaction modalities, as well as their emerging societal implications.
>
> **In synthesizing the selected studies, we explicitly traced how interpretable systems were embedded into concrete social robot architectures (e.g., rule-based dialog and decision modules, hybrid XAI–IAI pipelines that separate decision and explanation layers, needs-based self-explanatory architectures, and LLM–knowledge-graph intention recognition frameworks) and how these designs shaped user-facing behavior in healthcare, retail, education, and public service domains.**
>
> *After:* We also examined societal implications, including long-term trust, anthropomorphism and attachment, cross-cultural acceptance, and alignment with emerging regulatory frameworks such as the EU AI Act, particularly for vulnerable populations and public-sector deployments.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**17. E015** · *Hyperedge:* use · llm clinically specialized ml algorithm · assist user complete therapeutic exercise psychoeducation lesson cbt activity

> *Before:* It can be used in-between therapy sessions, while waiting to start therapy, or as a standalone tool without therapist involvement.
>
> **The intervention is centered around an AI-powered conversational chatbot that uses LLMs and clinically-specialized ML algorithms to assist users in completing therapeutic exercises (psychoeducation lessons and CBT activities), provide emotional support (through the “Let’s Chat” feature), and guide users through structured problem exploration sessions and clinically-personalized exercise suggestions (referred to as “guided sessions”).**
>
> *After:* The primary aim of the app is to facilitate self-directed engagement with therapeutic materials, enabling patients to independently apply clinically-validated techniques in their daily lives.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ x] C3 established practice  [ ] none

**18. E144** · *Hyperedge:* human participant llm

> *Before:* Analyzing LLM-derived psychological features within these categories allows us to examine whether the correspondence with human ratings varied across lexical classes.
>
> **We next assessed the degree to which the predictability of each psychological feature for AoA was similar or different between human participants and LLMs.**
>
> *After:* We calculated Spearman's correlation coefficient between the words’ AoA and psychological features and the differences in these coefficients between humans and LLMs.

[x ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**19. E146** · *Hyperedge:* llm vr cbt system

> *Before:* However, studies that integrate an LLM-RAG-supported virtual agent, VR-based academic stress contexts, and CBT procedures, and empirically examine this integration through a randomized controlled design, remain limited.
>
> **This study developed an LLM-VR-CBT system that integrates an LLM-RAG-supported virtual agent with VR-based academic stress contexts.**
>
> *After:* Within a CBT framework, we preliminarily examined its short-term intervention effects on academic anxiety among university students.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**20. E148** · *Hyperedge:* be ask draw would probably · chatgpt · picture polar scientist · picture · middle aged man big beard

> *Before:* A lot of the needed equipment and clothing is designed for men, and it is in general easier for men than women to be out on cruises and field work when it comes to sanitary conditions.
>
> **“(…) if you were to ask Chat GPT to draw you a picture of a polar scientist it would probably be a middle-aged man with a big beard and we're trying to get away from that you know, we're trying to make sure that maybe smaller women can understand that they can play an active role as well you know, that logistically that's always been a bit of a problem because when you start looking at survival suits and so on they tend to always be large sizes.” (Teacher 1)**
>
> *After:* Staff at UNIS told us that they are actively trying to combat these stereotypes, making the student environment more inclusive.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**21. E087** · *Hyperedge:* embed process yield · bert based network

> *Before:* Diagram of a multimodal model for analyzing video, text, and audio data.
>
> **Video frames undergo patch embedding and attention via TimeSformer, outputting Feature A. Text is tokenized, embedded, and processed through a BERT-based network to yield Feature B. Audio is split into MFCC and eGeMAPS features, processed, producing Features C and D. All features undergo fusion via Kronecker product.**
>
> *After:* The result passes through residual blocks, culminating in a BDI-II score prediction.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**22. E111** · *Hyperedge:* german bert model

> *Before:* For the current task, the German language model bert-base-german-uncased was used.
>
> **The German BERT model is based on BERTBASE (12 encoder layers, 768 hidden units, 12-self-attention heads, 110 m parameters) and has been pre-trained on a German Wikipedia and OpenLegalData dump and news articles.**
>
> *After:* For fine-tuning, a regression head (linear layer) was added on top of the output by implementing BertForSequenceClassification.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**23. E011** · *Hyperedge:* mental health textual datum disorder label task predict subitem · llm different · adapt

> *Before:* The objective of the study is to determine the suitability of using LLM to provide a standardized scoring framework for self-reported mental health questionnaires.
>
> **This will be achieved by a methodology consisting of the following steps: (1) identify and acquire publicly available mental health datasets that contain textual data and corresponding mental health disorder labels, (2) pre-process and clean the selected dataset to make it suitable for input into LLMs, (3) employ prompt engineering techniques to adapt different LLMs for the task of predicting mental health disorder sub-item labels from textual data, and (4) evaluate the performance of out-of-box LLMs in predicting depression symptoms as marked by individual questionnaire items.**

[ ] C1 humans  [ ] C2 other models or benchmarks  [x ] C3 established practice  [ ] none

**24. E149** · *Hyperedge:* llm core architecture · language understanding generation task · revolve

> *Before:* Meanwhile, the PsychoGAT framework uses LLM to transform traditional scales into interactive novel formats, infer psychological characteristics through players’ behavioral data, and effectively reduce resistance to testing.
>
> **In the concept of combining LLM with projective tests, since language is the core of all psychological fields, and the core architecture of LLMs revolves around language understanding and generation tasks, SCT has greater data interpretability and potential to leverage NLP technology advantages compared to other projective methods that rely on ink blot or image interpretation.**
>
> *After:* Intelligent Agent systems, by standardizing human-machine interaction, can solve the output instability problem of LLMs caused by prompt input variations.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ x] C3 established practice  [ ] none

**25. E150** · *Hyperedge:* bias cultural gender socioeconomic · llm · train dataset lack demographic diversity · may inadvertently reinforce

> *Before:* Privacy and confidentiality are paramount, as LLMs process highly sensitive mental health data.
>
> **Ensuring data security and adherence to privacy laws is essential to protect users’ personal information from misuse or breaches​. Another significant issue is algorithmic bias; LLMs trained on datasets lacking demographic diversity may inadvertently reinforce cultural, gender, or socioeconomic biases, potentially leading to inequitable mental health assessments​. This is particularly problematic in suicide prevention, where accurate assessments are critical.**
>
> *After:* The ‘black box’ nature of LLMs presents another ethical challenge, as the opacity of AI decision-making can make it difficult for clinicians to trust these models or understand their outputs.

[ ] C1 humans  [ ] C2 other models or benchmarks  [x ] C3 established practice  [ x] none / note: there is some implicit comparison with meb
ntal health assessment practices

**26. E075** · *Hyperedge:* llm · llm can produce humor than average person extent · humor · average person · understand

> *Before:* Our studies pose several new questions.
>
> **If LLMs can produce humor better than the average person, to what extent do they understand it compared to the average person? To what extent can they accurately predict how funny different jokes are for different audiences? Is the capability to feel the emotions associated with appreciating a good joke (i.e., mirth and amusement) necessary to create good jokes? Our studies suggest that the subjective experience of humor may not be required for the production of good humor–merely knowing the patterns that make up comedy may suffice.**
>
> *After:* Future research may fruitfully explore this issue.

[x ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**27. E012** · *Hyperedge:* two model · be evaluate · simple rnn language model multi task

> *Before:* Similar results are reported by a8984258r7, but the authors commit to a stronger binary distinction between competence and performance, ultimately stating that their model “is sensitive to linguistic processing factors and probably ultimately unable to induce a more abstract notion of grammaticality.”
>
> **A call for full abstraction, as opposed to a graded view of syntactic abilities, is also expressed in a8984258r37: English artificial sentence pairs (i.e., a grammatical sentence with its ungrammatical counterpart) are automatically built using a non recursive context free grammar, with the intent of minimizing “the semantic or collocational cues that can be used to identify the grammatical sentence.” Two models are evaluated: a simple RNN language model and a multi-task RNN that solves two tasks at the same time, language modeling and a tagging task that superimposes syntactic information, both trained on a Wikipedia subset.**
>
> *After:* Overall, results are varied both between tasks and, for a single benchmark, between different lexical items: a result that, as the authors say “would not be expected if its syntactic representations were fully abstract.” The outcome is however perfectly reasonable in a usage-based framework, if we think of abstraction as induced by the association of specific lexical items with grammatical structure and intentions.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**28. E042** · *Hyperedge:* llm powered robot

> *Before:* In addition to their out-of-the-box capabilities, fine-tuning LLMs such as OpenAI’s GPT-3, BERT, Google’s PaLM, and T5 for specific HRI tasks has also been shown to enhance real-time robot communication by better mimicking human conversational patterns and behavioral cues, likely due to large-scale pre-training on human-generated text.
>
> **However, LLM-powered robots present two major challenges: hallucination, where the robot deviates from the intended context, and high computational overheads, which may hinder offline deployment on embedded systems such as SHRs with limited processing power and system memory.**
>
> *After:* Due to the opaque and sometimes inconsistent nature of LLM outputs, caution is advised when integrating them into social robots.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**29. E046** · *Hyperedge:* students · offload · chatgpt · polish result bit get rid em dash

> *Before:* It gives the layman a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious ways.
>
> **I teach at university and this describes my experience with my students using AI to a T. They’ll have a very general idea of the material, which we want them to deepen by doing some sort of project or essay or the like, and they’ll offload it to ChatGPT, polish the results a bit and get rid of the em dashes and then act super surprised when we tell them it’s shitty work. Because like… If you have a very general idea of what you are talking about, it sounds perfectly plausible.**
>
> *After:* I’m an epidemiologist working for a local health department in a team building disease surveillance capacity.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ x] C3 established practice  [ x] none / note: practices of studens with ai vs practices students without ai: not sure how to classify

**30. E103** · *Hyperedge:* basic mentalroberta model · allocate · large proportion attention · word

> *Before:* The analysis based on AGRAD aimed to shed light on the models' preference for words falling under specific LIWC categories.
>
> **The basic MentalRoBERTa model allocated the largest proportion of attention to words related to “Cognitive Processes,” followed by “Social Processes” and “Affective Processes,” which aligns with previous research linking cognitive words to rumination, a known sign of mental health conditions and chronic psychological stress [see Turcan et al.].**
>
> *After:* The multi-task fusion models generally maintained the same rank order of these categories but exhibited variations in the percentage of attended words compared to the basic model.

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**31. E088** · *Hyperedge:* tf idf svm bert

> *Before:* We assumed classification tasks at level 1 would depend on detection of a few keywords, and thus be easiest.
>
> **Indeed, Tf-idf with SVM and BERT reached classification performances above.80 for these tasks, and even above.90 for celebrity suicide.**
>
> *After:* Performance scores for level 2 tasks, which we assumed to rely on detection of a larger and more varied set of keywords, were generally around.75, with some better exceptions.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**32. E108** · *Hyperedge:* bert bv02 · be report · use dataset normalization 0%2e404

> *Before:* The different discussed performance metrics can be calculated from Table 12. They are reported in Table 13.
>
> **From Table 12, it shows that the lowest loss of the different BERT models is (1) 0.443 which is reported by “BERT-BV2” using the “Lemmatized” dataset, (2) 0.371, which is reported by “BERT-LV2” using the “Lemmatized and Filtered” dataset, (3) 0.384 which is reported by “AraElectra” using the “Before Normalization” dataset, (4) 0.330 which is reported by “BERT-BV02T” using the “Before Normalization” dataset, and (5) 0.404 which is reported by “BERT-LV02T” using the “After Normalization” dataset. From Table 13, it shows that the highest WSM value of the different BERT models is (1) 95.26% using the “Before Normalization” dataset, (2) 94.67% using the “After Normalization” dataset, (3) 92.96% using the “Stemmed” dataset, (4) 94.40%, using the “Lemmatized” dataset, (5) 92.91% using the “Stemmed and Filtered” dataset, and (6) 93.49% using the “Lemmatized and Filtered” dataset.**
>
> *After:* The best overall WSM value is 95.26%, produced by the “BERT-BV02T” model and the “Before Normalization” dataset.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none

**33. E147** · *Hyperedge:* student user · content llm generated · trust

> *Before:* Indeed, evidence from Cohn et al. suggests that, after engaging with a pseudo-LLM, participants’ anthropomorphic beliefs predicted how trustworthy they found the LLM to be.
>
> **To be sure, students do report being aware that these systems can generate inaccurate content through hallucination; there are even instances where student users would have done better academically if they had trusted LLM-generated content more. But the problem remains: Students remain generally unaware of how often hallucination occurs, meaning that their trust in AI-generated content may be unfounded.**
>
> *After:* We expect this challenge to become even greater as LLMs become further anthropomorphic, persuasive, and potentially even deceptive.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ x] C3 established practice  [x ] none / again practices of students with vs without LLMs

**34. E084** · *Hyperedge:* conclusion · gpt 5 mini accuracy · gpt 5 mini accuracy rmet mrmet outperform most human participant ability distribution · accuracy collective · can not match

> *Before:* An exploratory LLM Ensemble analysis combining four architecturally diverse models (GPT-5, GPT-5 mini, Gemini-2.5-Flash, Gemini-2.5-Pro) suggests that cross-architecture diversity provides modest improvement over single-model crowds, yet aggregation benefits still fall well short of bootstrapped human crowds, consistent with evidence that models trained on similar data exhibit correlated failure modes regardless of architectural differences (see Supplementary Tables S15–S17).
>
> **In conclusion, while GPT-5 mini’s accuracy on RMET and MRMET outperforms most human participants across the ability distribution, it cannot match the collective accuracy that emerges from aggregating diverse human judgments via plurality voting, where bootstrapped human crowds reached near-ceiling accuracy while bootstrapped AI crowds generated by GPT-5 mini plateaued well below. However, the path with the greatest promise is not a choice between human intuition and machine consistency; it is combining them.**
>
> *After:* Our findings show that an augmented intelligence strategy, which combines human and AI predictions independently using plurality voting, achieves a level of accuracy that neither AI nor human crowds can reach alone.

[x ] C1 humans  [ ] C2 other models or benchmarks  [ x] C3 established practice  [ ] none

**35. E082** · *Hyperedge:* subject · ai llm gpt 4 · be integrate · application · improve becalm speech processing accuracy

> *Before:* Examples of the forms of communication with the BeCalm virtual human avatar: (a) voice and (b) chat.
>
> **After the 27th participant was enrolled, it became clear from participant feedback that the coding accuracy of the spoken responses of participants was inadequate, with 80% of participants noting that the VHA was unable to understand their spoken responses and six participants referring to this as “annoying” or “frustrating.” Therefore, between subjects 27 and 28, the AI large language model ChatGPT 4.0 was integrated into the application to improve its speech processing accuracy.**
>
> *After:* We found no evidence of any impact of this change on symptom validation, only on the user experience (see BeCalm usability and acceptability results section).

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**36. E069** · *Hyperedge:* age personality llm ability generate role play prompt rather than variation · be could confidently attribute · observe difference

> *Before:* When a variable has no variance, every observation is identical (e.g., all participants are 50 years old), making it impossible to differentiate between cases.
>
> **Had we introduced age variability, any improvement in predicting other variables would have been ambiguous: (1) Is it due to age being a predictive factor, or (2) is it due to the LLM emulating personality in an age-dependent manner, or a combination of both? By setting the age at 50, which matches the actual age of all study participants whose personalities are being emulated, we ensured that any observed differences could be confidently attributed to the LLM’s ability to generate personality from role-play prompts, rather than age variation.**
>
> *After:* The same rationale applies to country: all ground truth participants were British, and our prompts reflected this.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

**37. E129** · *Hyperedge:* distribution target class provide demonstration reflect · suggest able recognize · llm · symptom transition

> *Before:* Specifically, gender alignment is defined as the proportion of in-context examples with the same gender as the query subject; age difference denotes the mean absolute age difference between demonstrations and the query subject; and label distribution represents the proportion of demonstrations whose labels match the query label.
>
> **The results show that including in-context examples with more similar label distributions to the target participant is beneficial: recall for the worsening state increases from 0.28 to 0.49, and recall for the less depressed class increases from 0.22 to 0.59 as label alignment improves, suggesting that LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution.**
>
> *After:* Recall for the more depressed class also improves with age similarity (from 0.28 to 0.50), indicating that demographically closer examples may provide more relevant behavioral reference points, though this pattern does not hold for the less depressed class.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] none / note: I have just realised that for me whan model performance indicators are involved, I code it as a model/benchmark comparison but now I am not sure whether this is a ligitimate interpretation.

**38. E159** · *Hyperedge:* application llm mental health

> *Before:* LLMs would help address insufficient mental health care system capacity and provide efficient or personalized treatments.
>
> **Therefore, the application of LLMs in mental health is expanding across diverse domains.**

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ x] none

**39. E095** · *Hyperedge:* percent · percent be misclassifie · be correctly predict · llm model

> *Before:* The confusion matrix in Figure 4 illustrates how well the top-performing models’ predicted scores align with the raters’ scores across different categories.
>
> **For Step 1, warning signs responses with the high precision scoring system, among those scored as 0 by coders, 54% (19/35) were correctly predicted as 0 by the LLM model, while 31% (11/35) were misclassified as 1, and 14% (5/35) were misclassified as 2.**
>
> *After:* Among responses scored as 1, 88% (121/138) were correctly predicted as 1, while 12% (17/138) were misclassified as 2.

[ ] C1 humans  [ ] C2 other models or benchmarks  [x ] C3 established practice  [ ] none

**40. E057** · *Hyperedge:* llm reasoning process

> *Before:* Moreover, human guidance allows for more perspective in the analysis of emotional data.
>
> **LLMs inherently expose their reasoning process and may generate multiple possible outputs, which provides opportunities for diverse interpretations.**
>
> *After:* Humans can select and refine these outputs to ensure they align with the patient’s specific situation.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] none

---

## Judgement — what is said about it, and how?

| Trait | Definition |
|---|---|
| **J1** shown to perform well | Performance or helpfulness stated as found: accurate, effective, outperforming, helpful. |
| **J2** promising | A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1). |
| **J3** errs, is limited or does harm | A failure, limitation, bias or risk of the LLM is stated. |
| **J4** needs human control | It works only when people set it up, check it or regulate it: prompting, fine-tuning, human checks, regulation. |
| **J5** mixed or open | The text itself calls the verdict uncertain, conditional, or in need of research. If a success and a failure are both stated, tick J1 and J3, not J5. |

**1. E156** · *Hyperedge:* use statistic compute happen · counting algorithm lexical frequency surprisal gpt 2 · algorithm cognitive claim underlie · not want make

> *Before:* Note that we use both computational models as normative models; tools to estimate how much information is in principle available from linguistic context (prediction) or parafoveal perception (preview) on a moment-by-moment basis.
>
> **In other words, we use these models much in the same way as we rely on the counting algorithms used to aggregate lexical frequency statistics: in both cases we are interested in the computed statistic (e.g., lexical surprisal or entropy, or lexical frequency) but we do not want to make any cognitive claim about the underlying algorithm that we happened to use to compute this statistic (e.g., GPT-2 for lexical surprisal, or a counting algorithm for lexical frequency).**
>
> *After:* For more details on the exact choice, and relation to alternative metrics (e.g., GPT-3 or cloze probabilities) see Methods and Discussion.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**2. E137** · *Hyperedge:* datum support compliance relevant protection law health insurance portability accountability act hipaa · pursue · llm

> *Before:* Policies related to data security should be strict and in line with relevant mental health data protection regulations.
>
> **Solutions such as developing on-device storage that does not require transmission of personal data or systems with robust cloud-based encryption, pursuing LLMs that support compliance with relevant data protection laws (eg, Health Insurance Portability and Accountability Act [HIPAA]), and responsibly aggregating and deidentifying mental health data to fine-tune and test models all help to protect confidentiality.**
>
> *After:* Human mental health providers establish trusting relationships with those with whom they work and are obligated to ensure that the nature of the trusting provider-patient relationship does not lead to exploitation or harm.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [x ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**3. E099** · *Hyperedge:* language model low perplexity · be necessarily · well match human behavior

> *Before:* We also note that language models may overestimate the surprisal of terms and concepts that become popularized or salient after the models were trained; for example, topics related to the COVID‐19 pandemic were attested in CANDOR but may be out‐of‐distribution for GPT‐2 (though we note that GPT‐2's training data contain a broad range of internet text).
>
> **In this work, we have decided against training or fine‐tuning a language model specifically on conversational data for two reasons: first, evidence does not support the idea that language models with lower perplexities are necessarily a better match to human behavior, and second, training a custom model introduces considerable degrees of experimenter freedom (e.g., training dataset and hyperparameters) over using an off‐the‐shelf, widely used model with an established link to psycholinguistic features like reading time.**
>
> *After:* Future work is needed to test whether our results generalize to different language models and conversation corpora, but our findings of significant fixed effects when including word‐ and participant‐level random effects suggest that the results were not driven by a small number of individual speakers or words.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ x] J5 mixed or open  [ ] none

**4. E091** · *Hyperedge:* open chatgpt support

> *Before:* Based on metacognitive monitoring theory, automation-bias research, and attribution theory, we tested four condition-effect hypotheses.
>
> **H1 predicted that open ChatGPT support would increase final decision confidence relative to independent decision-making.**
>
> *After:* H2 predicted substantial behavioral reliance under open ChatGPT support, with the reflection condition showing lower acceptance of incorrect AI advice.

[x ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**5. E024** · *Hyperedge:* session clear framework understand motivational dynamic · provide · llm

> *Before:* To simulate a real-time interview environment, the LLM evaluated each utterance based solely on the information available up to that point in the interview.
>
> **To enhance the consistency and effectiveness of this process, we implemented the experiments utilizing the LangChain v0.0.3131 tools, including `ConversationBufferMemory`, `ChatPromptTemplate`, and message-based inputs like `HumanMessage` and `AIMessage`. `ConversationBufferMemory` was used to maintain context across the session, ensuring that prior exchanges informed the analysis of subsequent utterances. `ChatPromptTemplate` was leveraged to construct prompts that embedded the “spirit” and general principles of MI as system messages, providing the LLM with a clear framework for understanding the motivational dynamics of the session.**
>
> *After:* This structured approach allowed the LLM to analyze data consistently and reliably, converting string data into message-based formats that aligned with the nuances of MI.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**6. E136** · *Hyperedge:* system integration llm robot dialogue · follow

> *Before:* Understanding these relationships is essential for informing adaptive robot design and deployment strategies that are inclusive and responsive to diverse user needs.
>
> **Given these gaps, this study investigated the deployment of a SAR in a hospital geriatric unit, focusing on three main objectives (1) to assess changes in system performance and interaction success following the integration of an LLM into the robot’s dialogue system, comparing 2 experimental waves; (2) to examine the relationships between robot errors, interaction success, and user engagement, considering verbal, physical, and emotional dimensions; and (3) to explore how user characteristics relate to system performance and subjective evaluations of acceptability and usability.**
>
> *After:* By combining quantitative measures of performance, engagement, and user ratings with qualitative analysis of participant perceptions, this study provides a real-world grounded perspective on the opportunities and challenges of SAR deployment in aging care contexts.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ x] J5 mixed or open  [ ] none

**7. E027** · *Hyperedge:* final model architecture · see · comprise · input layer variable size preprocessing pre trained albert encoder variation

> *Before:* The rather small test split still resulted in a sizeable sample size and was deemed sufficient for detecting overfitting of the validation set during hyperparameter tuning.
>
> **The final model architecture (see Fig. 3) comprised an input layer with variable input size, a preprocessing layer, a pre-trained ALBERT encoder (https://www.kaggle.com/models/ tensorflow/albert/frameworks/tensorFlow2/ variations/en-base/versions/2, accessed 22.11.2023.) with 12 hidden layers/transformer blocks having the size of 768 units with GeLu activation and 12 attention heads, a dropout layer with dropout value 0.1 to prevent overfitting and a final dense layer with linear activation for predicting into the 3 VAD classes.**
>
> *After:* 10.7717/peerjcs.2104/fig-3 Figure 3 Architecture of the created ALBERT-based model for dimensional emotion recognition.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**8. E142** · *Hyperedge:* model bert · pre train general corpus · will have · predictive power

> *Before:* Beyond the issues discussed thus far, a10620349r25 point out that the isolated investigation of text data overlooks the likely interaction with non-text features such as the age of participants – a hypothesis supported by several other authors’ findings.
>
> **Hence, the main motives driving this research are (1) the open question of how to best combine automated text analysis with non-text features to optimize resource allocation in DMHIs, (2) the hypothesis that previous performances of word embeddings in DMHIs are limited by the subsequent classification models used, not the word embeddings themselves, and (3) the proposition that a BERT model pre-trained on a general corpus will have predictive power in the intervention setting as well.**
>
> *After:* Joining the rising efforts of ML applications and automatization in the health sector, we tackle the problem of machine-learning-aided decision-making in E-mental health research.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [x ] J5 mixed or open  [ ] none

**9. E094** · *Hyperedge:* llm powered chatbot

> *Before:* Most of these interventions position the chatbot as a different entity, like a digital therapist.
>
> **However, LLM-powered chatbots may have the capability to enact more convincing alternative roles, offering novel therapeutic approaches beyond traditional digital therapy paradigms.**
>
> *After:* One promising application of LLM chatbots in mental health involves enabling goal pursuit, an aspect of functioning compromised in various mental health conditions, including depression, addiction, and schizophrenia.

[ ] J1 shown to perform well  [x ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**10. E056** · *Hyperedge:* llm · decide · memory usage new movement creation

> *Before:* Alter3 then autonomously revises the corresponding code.
>
> **Once the movement is refined, it is saved in a JSON database with descriptive labels such as “Holding the guitar” or “Tapping the chin thoughtfully.” For motion generation with prompt2, the JsonToolkit facilitates database searches for these labels, with the LLM deciding on memory usage and new movement creation.**
>
> *After:* (b) Comparison of scores with and without feedback.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**11. E138** · *Hyperedge:* chatgpt · chatgpt judge be not significantly correlate · be · inconsistent

> *Before:* Using some prompt engineering, we transcribed the human rules of the EPOC test regarding how it should grade different kinds of stories.
>
> **Convinced that it could do the job, “Code Interpreter” scored the different stories according to the human rules (Score 1 equals minimal story (usually a single sentence that combines elements from the title or elements provided) or off-topic to original story, well-constructed with many details, very good integration of the meaning of the title or the characters imposed in the instructions) but ChatGPT was inconsistent, with each judge being not significantly correlated with the other ChatGPT judges.**
>
> *After:* Indeed, its scores (IV1:; IV2:) did not correlate well with those of the experimenters, and the correlations were not significantly different from zero correlation (from to 0.14; NS, see Table 4).

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**12. E107** · *Hyperedge:* llm4cbt naive llm

> **We evaluate LLM4CBT and naïve LLM on real conversation datasets, HOPE and HighQuality.**
>
> *After:* Each data sample contains the conversation between the human patient and the human therapist.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**13. E086** · *Hyperedge:* start use · genai tool chatgpt similar application

> *Before:* The goal was to identify new organizational and individual effects of the implementation and use of GenAI.
>
> **Examples of these questions contained: Thinking about your everyday work: What has changed for you since you started using GenAI tools like ChatGPT or similar applications?,” “How do you typically deal with the outputs GenAI provides? What’s your process for deciding whether to trust or adjust them?” or “In what ways, if any, has GenAI influenced how you develop your skills or think about your own expertise?.” The full interview guidelines can be found in the Supplementary material.**
>
> *After:* Each interview lasted between 35 and 48 min.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**14. E134** · *Hyperedge:* document minilm l6 v2 sentence transformer model capable capture semantic similarity · use

> **The preprocessed posts were then passed to the BERTopic model following 6 steps: (1) transforming documents into numerical representations using all-MiniLM-L6-v2, a sentence transformer model capable of capturing semantic similarity between documents; (2) using Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensionality of input embeddings, preparing them for topic clustering; (3) applying Hierarchical Density-Based Spatial Clustering of Applications with Noise (HDBSCAN), a hierarchical clustering algorithm, to find the natural groupings or topic structure of the documents; (4) implementing sklearn’s CountVectorizer to convert the collection of documents to a matrix of token counts, namely a bag-of-words representation; (5) adding a c-TF-IDF representation to the BERTopic model, with additional BM-25 weighting to reduce frequent words in topic generation; and (6) fine-tuning the BERTopic representation by adjusting hyperparameters, including n_neighbors, n_components, min_dist, min_cluster_size, and min_samples.**

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**15. E090** · *Hyperedge:* capture · bert · contextual relationship word · word process entire sequence

> *Before:* When used with the CNN and LSTM models, these feature selection techniques improve performance.
>
> **As mentioned before, CNNs excel at capturing localized patterns in sequential data by making them well suited for text classification, LSTM networks capture long-term dependencies and are effective for modeling sequential data with complex temporal dynamics, and BERT captures contextual relationships between words by processing the entire sequence of words simultaneously.**

[x ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**16. E003** · *Hyperedge:* embed · concrete social robot architecture rule based dialog decision module hybrid xai iai pipeline · architecture needs based self explanatory llm · decision separate explanation layer · knowledge graph intention recognition framework

> *Before:* Table 1 highlights the evolution and timeline of key milestones of XAI and IAI over a decade (2015–2025 and beyond), emphasizing key developments across four distinct eras: Foundational (early foundational robotics architectures), Transitional (user-centered UX approaches), Maturation (domain-specific applications), and Advanced/Next-Generation (long-term HRI relationships and future robotics frameworks) Eras, and indicating, for each era, how interpretable mechanisms are instantiated in social robot architectures and interaction modalities, as well as their emerging societal implications.
>
> **In synthesizing the selected studies, we explicitly traced how interpretable systems were embedded into concrete social robot architectures (e.g., rule-based dialog and decision modules, hybrid XAI–IAI pipelines that separate decision and explanation layers, needs-based self-explanatory architectures, and LLM–knowledge-graph intention recognition frameworks) and how these designs shaped user-facing behavior in healthcare, retail, education, and public service domains.**
>
> *After:* We also examined societal implications, including long-term trust, anthropomorphism and attachment, cross-cultural acceptance, and alignment with emerging regulatory frameworks such as the EU AI Act, particularly for vulnerable populations and public-sector deployments.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**17. E015** · *Hyperedge:* use · llm clinically specialized ml algorithm · assist user complete therapeutic exercise psychoeducation lesson cbt activity

> *Before:* It can be used in-between therapy sessions, while waiting to start therapy, or as a standalone tool without therapist involvement.
>
> **The intervention is centered around an AI-powered conversational chatbot that uses LLMs and clinically-specialized ML algorithms to assist users in completing therapeutic exercises (psychoeducation lessons and CBT activities), provide emotional support (through the “Let’s Chat” feature), and guide users through structured problem exploration sessions and clinically-personalized exercise suggestions (referred to as “guided sessions”).**
>
> *After:* The primary aim of the app is to facilitate self-directed engagement with therapeutic materials, enabling patients to independently apply clinically-validated techniques in their daily lives.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**18. E144** · *Hyperedge:* human participant llm

> *Before:* Analyzing LLM-derived psychological features within these categories allows us to examine whether the correspondence with human ratings varied across lexical classes.
>
> **We next assessed the degree to which the predictability of each psychological feature for AoA was similar or different between human participants and LLMs.**
>
> *After:* We calculated Spearman's correlation coefficient between the words’ AoA and psychological features and the differences in these coefficients between humans and LLMs.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**19. E146** · *Hyperedge:* llm vr cbt system

> *Before:* However, studies that integrate an LLM-RAG-supported virtual agent, VR-based academic stress contexts, and CBT procedures, and empirically examine this integration through a randomized controlled design, remain limited.
>
> **This study developed an LLM-VR-CBT system that integrates an LLM-RAG-supported virtual agent with VR-based academic stress contexts.**
>
> *After:* Within a CBT framework, we preliminarily examined its short-term intervention effects on academic anxiety among university students.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**20. E148** · *Hyperedge:* be ask draw would probably · chatgpt · picture polar scientist · picture · middle aged man big beard

> *Before:* A lot of the needed equipment and clothing is designed for men, and it is in general easier for men than women to be out on cruises and field work when it comes to sanitary conditions.
>
> **“(…) if you were to ask Chat GPT to draw you a picture of a polar scientist it would probably be a middle-aged man with a big beard and we're trying to get away from that you know, we're trying to make sure that maybe smaller women can understand that they can play an active role as well you know, that logistically that's always been a bit of a problem because when you start looking at survival suits and so on they tend to always be large sizes.” (Teacher 1)**
>
> *After:* Staff at UNIS told us that they are actively trying to combat these stereotypes, making the student environment more inclusive.

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [ x] J4 needs human control  [ ] J5 mixed or open  [ ] none

**21. E087** · *Hyperedge:* embed process yield · bert based network

> *Before:* Diagram of a multimodal model for analyzing video, text, and audio data.
>
> **Video frames undergo patch embedding and attention via TimeSformer, outputting Feature A. Text is tokenized, embedded, and processed through a BERT-based network to yield Feature B. Audio is split into MFCC and eGeMAPS features, processed, producing Features C and D. All features undergo fusion via Kronecker product.**
>
> *After:* The result passes through residual blocks, culminating in a BDI-II score prediction.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**22. E111** · *Hyperedge:* german bert model

> *Before:* For the current task, the German language model bert-base-german-uncased was used.
>
> **The German BERT model is based on BERTBASE (12 encoder layers, 768 hidden units, 12-self-attention heads, 110 m parameters) and has been pre-trained on a German Wikipedia and OpenLegalData dump and news articles.**
>
> *After:* For fine-tuning, a regression head (linear layer) was added on top of the output by implementing BertForSequenceClassification.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [x ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**23. E011** · *Hyperedge:* mental health textual datum disorder label task predict subitem · llm different · adapt

> *Before:* The objective of the study is to determine the suitability of using LLM to provide a standardized scoring framework for self-reported mental health questionnaires.
>
> **This will be achieved by a methodology consisting of the following steps: (1) identify and acquire publicly available mental health datasets that contain textual data and corresponding mental health disorder labels, (2) pre-process and clean the selected dataset to make it suitable for input into LLMs, (3) employ prompt engineering techniques to adapt different LLMs for the task of predicting mental health disorder sub-item labels from textual data, and (4) evaluate the performance of out-of-box LLMs in predicting depression symptoms as marked by individual questionnaire items.**

[ ] J1 shown to perform well  [x ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none / note: promising in the sense of intended use

**24. E149** · *Hyperedge:* llm core architecture · language understanding generation task · revolve

> *Before:* Meanwhile, the PsychoGAT framework uses LLM to transform traditional scales into interactive novel formats, infer psychological characteristics through players’ behavioral data, and effectively reduce resistance to testing.
>
> **In the concept of combining LLM with projective tests, since language is the core of all psychological fields, and the core architecture of LLMs revolves around language understanding and generation tasks, SCT has greater data interpretability and potential to leverage NLP technology advantages compared to other projective methods that rely on ink blot or image interpretation.**
>
> *After:* Intelligent Agent systems, by standardizing human-machine interaction, can solve the output instability problem of LLMs caused by prompt input variations.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**25. E150** · *Hyperedge:* bias cultural gender socioeconomic · llm · train dataset lack demographic diversity · may inadvertently reinforce

> *Before:* Privacy and confidentiality are paramount, as LLMs process highly sensitive mental health data.
>
> **Ensuring data security and adherence to privacy laws is essential to protect users’ personal information from misuse or breaches​. Another significant issue is algorithmic bias; LLMs trained on datasets lacking demographic diversity may inadvertently reinforce cultural, gender, or socioeconomic biases, potentially leading to inequitable mental health assessments​. This is particularly problematic in suicide prevention, where accurate assessments are critical.**
>
> *After:* The ‘black box’ nature of LLMs presents another ethical challenge, as the opacity of AI decision-making can make it difficult for clinicians to trust these models or understand their outputs.

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [x ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**26. E075** · *Hyperedge:* llm · llm can produce humor than average person extent · humor · average person · understand

> *Before:* Our studies pose several new questions.
>
> **If LLMs can produce humor better than the average person, to what extent do they understand it compared to the average person? To what extent can they accurately predict how funny different jokes are for different audiences? Is the capability to feel the emotions associated with appreciating a good joke (i.e., mirth and amusement) necessary to create good jokes? Our studies suggest that the subjective experience of humor may not be required for the production of good humor–merely knowing the patterns that make up comedy may suffice.**
>
> *After:* Future research may fruitfully explore this issue.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**27. E012** · *Hyperedge:* two model · be evaluate · simple rnn language model multi task

> *Before:* Similar results are reported by a8984258r7, but the authors commit to a stronger binary distinction between competence and performance, ultimately stating that their model “is sensitive to linguistic processing factors and probably ultimately unable to induce a more abstract notion of grammaticality.”
>
> **A call for full abstraction, as opposed to a graded view of syntactic abilities, is also expressed in a8984258r37: English artificial sentence pairs (i.e., a grammatical sentence with its ungrammatical counterpart) are automatically built using a non recursive context free grammar, with the intent of minimizing “the semantic or collocational cues that can be used to identify the grammatical sentence.” Two models are evaluated: a simple RNN language model and a multi-task RNN that solves two tasks at the same time, language modeling and a tagging task that superimposes syntactic information, both trained on a Wikipedia subset.**
>
> *After:* Overall, results are varied both between tasks and, for a single benchmark, between different lexical items: a result that, as the authors say “would not be expected if its syntactic representations were fully abstract.” The outcome is however perfectly reasonable in a usage-based framework, if we think of abstraction as induced by the association of specific lexical items with grammatical structure and intentions.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**28. E042** · *Hyperedge:* llm powered robot

> *Before:* In addition to their out-of-the-box capabilities, fine-tuning LLMs such as OpenAI’s GPT-3, BERT, Google’s PaLM, and T5 for specific HRI tasks has also been shown to enhance real-time robot communication by better mimicking human conversational patterns and behavioral cues, likely due to large-scale pre-training on human-generated text.
>
> **However, LLM-powered robots present two major challenges: hallucination, where the robot deviates from the intended context, and high computational overheads, which may hinder offline deployment on embedded systems such as SHRs with limited processing power and system memory.**
>
> *After:* Due to the opaque and sometimes inconsistent nature of LLM outputs, caution is advised when integrating them into social robots.

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**29. E046** · *Hyperedge:* students · offload · chatgpt · polish result bit get rid em dash

> *Before:* It gives the layman a very convincing delusion of competency while actually being confidently and objectively wrong in both nuanced and obvious ways.
>
> **I teach at university and this describes my experience with my students using AI to a T. They’ll have a very general idea of the material, which we want them to deepen by doing some sort of project or essay or the like, and they’ll offload it to ChatGPT, polish the results a bit and get rid of the em dashes and then act super surprised when we tell them it’s shitty work. Because like… If you have a very general idea of what you are talking about, it sounds perfectly plausible.**
>
> *After:* I’m an epidemiologist working for a local health department in a team building disease surveillance capacity.

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**30. E103** · *Hyperedge:* basic mentalroberta model · allocate · large proportion attention · word

> *Before:* The analysis based on AGRAD aimed to shed light on the models' preference for words falling under specific LIWC categories.
>
> **The basic MentalRoBERTa model allocated the largest proportion of attention to words related to “Cognitive Processes,” followed by “Social Processes” and “Affective Processes,” which aligns with previous research linking cognitive words to rumination, a known sign of mental health conditions and chronic psychological stress [see Turcan et al.].**
>
> *After:* The multi-task fusion models generally maintained the same rank order of these categories but exhibited variations in the percentage of attended words compared to the basic model.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**31. E088** · *Hyperedge:* tf idf svm bert

> *Before:* We assumed classification tasks at level 1 would depend on detection of a few keywords, and thus be easiest.
>
> **Indeed, Tf-idf with SVM and BERT reached classification performances above.80 for these tasks, and even above.90 for celebrity suicide.**
>
> *After:* Performance scores for level 2 tasks, which we assumed to rely on detection of a larger and more varied set of keywords, were generally around.75, with some better exceptions.

[x ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**32. E108** · *Hyperedge:* bert bv02 · be report · use dataset normalization 0%2e404

> *Before:* The different discussed performance metrics can be calculated from Table 12. They are reported in Table 13.
>
> **From Table 12, it shows that the lowest loss of the different BERT models is (1) 0.443 which is reported by “BERT-BV2” using the “Lemmatized” dataset, (2) 0.371, which is reported by “BERT-LV2” using the “Lemmatized and Filtered” dataset, (3) 0.384 which is reported by “AraElectra” using the “Before Normalization” dataset, (4) 0.330 which is reported by “BERT-BV02T” using the “Before Normalization” dataset, and (5) 0.404 which is reported by “BERT-LV02T” using the “After Normalization” dataset. From Table 13, it shows that the highest WSM value of the different BERT models is (1) 95.26% using the “Before Normalization” dataset, (2) 94.67% using the “After Normalization” dataset, (3) 92.96% using the “Stemmed” dataset, (4) 94.40%, using the “Lemmatized” dataset, (5) 92.91% using the “Stemmed and Filtered” dataset, and (6) 93.49% using the “Lemmatized and Filtered” dataset.**
>
> *After:* The best overall WSM value is 95.26%, produced by the “BERT-BV02T” model and the “Before Normalization” dataset.

[ 1] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**33. E147** · *Hyperedge:* student user · content llm generated · trust

> *Before:* Indeed, evidence from Cohn et al. suggests that, after engaging with a pseudo-LLM, participants’ anthropomorphic beliefs predicted how trustworthy they found the LLM to be.
>
> **To be sure, students do report being aware that these systems can generate inaccurate content through hallucination; there are even instances where student users would have done better academically if they had trusted LLM-generated content more. But the problem remains: Students remain generally unaware of how often hallucination occurs, meaning that their trust in AI-generated content may be unfounded.**
>
> *After:* We expect this challenge to become even greater as LLMs become further anthropomorphic, persuasive, and potentially even deceptive.

[ ] J1 shown to perform well  [ ] J2 promising  [ 1] J3 errs, is limited or does harm  [ ] J4 needs human control  [x ] J5 mixed or open  [ ] none

**34. E084** · *Hyperedge:* conclusion · gpt 5 mini accuracy · gpt 5 mini accuracy rmet mrmet outperform most human participant ability distribution · accuracy collective · can not match

> *Before:* An exploratory LLM Ensemble analysis combining four architecturally diverse models (GPT-5, GPT-5 mini, Gemini-2.5-Flash, Gemini-2.5-Pro) suggests that cross-architecture diversity provides modest improvement over single-model crowds, yet aggregation benefits still fall well short of bootstrapped human crowds, consistent with evidence that models trained on similar data exhibit correlated failure modes regardless of architectural differences (see Supplementary Tables S15–S17).
>
> **In conclusion, while GPT-5 mini’s accuracy on RMET and MRMET outperforms most human participants across the ability distribution, it cannot match the collective accuracy that emerges from aggregating diverse human judgments via plurality voting, where bootstrapped human crowds reached near-ceiling accuracy while bootstrapped AI crowds generated by GPT-5 mini plateaued well below. However, the path with the greatest promise is not a choice between human intuition and machine consistency; it is combining them.**
>
> *After:* Our findings show that an augmented intelligence strategy, which combines human and AI predictions independently using plurality voting, achieves a level of accuracy that neither AI nor human crowds can reach alone.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [x ] J5 mixed or open  [ ] none

**35. E082** · *Hyperedge:* subject · ai llm gpt 4 · be integrate · application · improve becalm speech processing accuracy

> *Before:* Examples of the forms of communication with the BeCalm virtual human avatar: (a) voice and (b) chat.
>
> **After the 27th participant was enrolled, it became clear from participant feedback that the coding accuracy of the spoken responses of participants was inadequate, with 80% of participants noting that the VHA was unable to understand their spoken responses and six participants referring to this as “annoying” or “frustrating.” Therefore, between subjects 27 and 28, the AI large language model ChatGPT 4.0 was integrated into the application to improve its speech processing accuracy.**
>
> *After:* We found no evidence of any impact of this change on symptom validation, only on the user experience (see BeCalm usability and acceptability results section).

[ ] J1 shown to perform well  [ ] J2 promising  [ x] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**36. E069** · *Hyperedge:* age personality llm ability generate role play prompt rather than variation · be could confidently attribute · observe difference

> *Before:* When a variable has no variance, every observation is identical (e.g., all participants are 50 years old), making it impossible to differentiate between cases.
>
> **Had we introduced age variability, any improvement in predicting other variables would have been ambiguous: (1) Is it due to age being a predictive factor, or (2) is it due to the LLM emulating personality in an age-dependent manner, or a combination of both? By setting the age at 50, which matches the actual age of all study participants whose personalities are being emulated, we ensured that any observed differences could be confidently attributed to the LLM’s ability to generate personality from role-play prompts, rather than age variation.**
>
> *After:* The same rationale applies to country: all ground truth participants were British, and our prompts reflected this.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [x ] none

**37. E129** · *Hyperedge:* distribution target class provide demonstration reflect · suggest able recognize · llm · symptom transition

> *Before:* Specifically, gender alignment is defined as the proportion of in-context examples with the same gender as the query subject; age difference denotes the mean absolute age difference between demonstrations and the query subject; and label distribution represents the proportion of demonstrations whose labels match the query label.
>
> **The results show that including in-context examples with more similar label distributions to the target participant is beneficial: recall for the worsening state increases from 0.28 to 0.49, and recall for the less depressed class increases from 0.22 to 0.59 as label alignment improves, suggesting that LLMs are better able to recognize symptom transitions when provided with demonstrations that reflect the target class distribution.**
>
> *After:* Recall for the more depressed class also improves with age similarity (from 0.28 to 0.50), indicating that demographically closer examples may provide more relevant behavioral reference points, though this pattern does not hold for the less depressed class.

[x ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**38. E159** · *Hyperedge:* application llm mental health

> *Before:* LLMs would help address insufficient mental health care system capacity and provide efficient or personalized treatments.
>
> **Therefore, the application of LLMs in mental health is expanding across diverse domains.**

[ ] J1 shown to perform well  [ x] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

**39. E095** · *Hyperedge:* percent · percent be misclassifie · be correctly predict · llm model

> *Before:* The confusion matrix in Figure 4 illustrates how well the top-performing models’ predicted scores align with the raters’ scores across different categories.
>
> **For Step 1, warning signs responses with the high precision scoring system, among those scored as 0 by coders, 54% (19/35) were correctly predicted as 0 by the LLM model, while 31% (11/35) were misclassified as 1, and 14% (5/35) were misclassified as 2.**
>
> *After:* Among responses scored as 1, 88% (121/138) were correctly predicted as 1, while 12% (17/138) were misclassified as 2.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ x] none

**40. E057** · *Hyperedge:* llm reasoning process

> *Before:* Moreover, human guidance allows for more perspective in the analysis of emotional data.
>
> **LLMs inherently expose their reasoning process and may generate multiple possible outputs, which provides opportunities for diverse interpretations.**
>
> *After:* Humans can select and refine these outputs to ensure they align with the patient’s specific situation.

[ ] J1 shown to perform well  [x] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human control  [ ] J5 mixed or open  [ ] none

---

## Titles — what is the article about?

| Trait | Definition |
|---|---|
| **TT1** mental health care and support | treating, counselling or supporting people (therapy chatbots, crisis handling, interventions). |
| **TT2** detecting states and traits | recognising mental states, disorders, emotions or personality from text or speech. |
| **TT3** human cognition and language, or the LLM's own mind | how people (or LLMs) think, perceive, feel or use language. |
| **TT4** interaction with AI in everyday life, learning, robots | people using AI in education, work, exercise, driving, or with robots. |

**1. T30** — Evaluating the capacity of large language models to interpret emotions in images

[ ] TT1 mental health care and support  [x ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**2. T46** — Transforming social media text into predictive tools for depression through AI: A test-case study on the Beck Depression Inventory-II

[ ] TT1 mental health care and support  [x ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**3. T68** — An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue

[x ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ x] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**4. T03** — Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [x] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**5. T12** — Enhancing TextGCN for depression detection on social media with emotion representation

[ ] TT1 mental health care and support  [x ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**6. T08** — Postgraduate psychological stress detection from social media using BERT-Fused model

[ ] TT1 mental health care and support  [x] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**7. T23** — Testing theory of mind in large language models and humans

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ x] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**8. T75** — Ensemble transformer with post-hoc explanations for depression emotion and severity detection

[ ] TT1 mental health care and support  [x ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**9. T51** — Situational perception in distracted driving: an agentic multi-modal LLM framework

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [x ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**10. T37** — A scoping review on the mental health harms of LLM-based chatbots

[x ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**11. T24** — Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries

[ ] TT1 mental health care and support  [ x] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**12. T62** — Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ x] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**13. T22** — Using transformers and Bi-LSTM with sentence embeddings for prediction of openness human personality trait

[ ] TT1 mental health care and support  [ x] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**14. T36** — Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ x] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**15. T44** — The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [x ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**16. T64** — Scoring German Alternate Uses Items Applying Large Language Models

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [x] none

**17. T40** — College students' metacognitive awareness of generative-AI reliance: an experimental study of decision confidence and attribution bias

[ ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [x ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**18. T79** — The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists

[x ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**19. T66** — Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests

[ ] TT1 mental health care and support  [ x] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

**20. T16** — ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals

[x ] TT1 mental health care and support  [ ] TT2 detecting states and traits  [ ] TT3 human cognition and language, or the LLM's own mind  [ ] TT4 interaction with AI in everyday life, learning, robots  [ ] none

