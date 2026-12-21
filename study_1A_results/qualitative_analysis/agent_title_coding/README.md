# Title coding by Claude Sonnet 5.5 (claude-sonnet-5-5): input and prompt (RL-672–674)

Three independent runs, 2026-12-17. Runs 1–2: general-purpose agent with model sonnet; run 3: reader agent with only Read and Write tools.
Each run read only `input.md` (below) and wrote one answer file (checked in the transcripts). Majority vote: `../titles_coded_agents.md`.

## Task prompt (identical for the three runs except the output file name)

```
Task: code 80 article titles by hand. Your only tools for this task are Read (once, for the input file) and Write (once, for the answer file).

1. Read the file …/title_coding/input.md. It contains the coding guidelines, three made-up examples and a table of 80 titles (T01–T80) with empty columns.
2. Code every title by reading it yourself and following the guidelines exactly: Topic (a few words), Place (exactly one value), Framing (one or more values separated by "; "), Note (optional, short; leave empty if nothing to say).
3. Write the complete table (header row, separator row and all 80 rows, in the same order, with the titles unchanged) with the Write tool to …/title_coding/runN.md. Write nothing else into that file.

Strict rules:
- You have no permission to write, create or run code or scripts of any kind, and no permission to use Bash, a shell, Grep, Glob, search, web or any other tool. Do the coding by reading, and write the answer only with the Write tool.
- Do not open, list or search any other file or folder, and do not look anything up. Use only the words of each title.
- Work independently; do not try to find other people's codes.
When finished, reply only with "done" and the number of rows written.
```

## input.md

    # Coding 80 article titles
    
    Each row is the title of one scientific article. Code each title in three columns, using only the words of the title.
    
    | Column | Question | Answers |
    |---|---|---|
    | Topic | What is the article about? | a few words |
    | Place | Where does the LLM (large language model) stand in the title? | exactly one of: `subject` (the LLM is the main subject), `means` (the LLM is a means to something else), `AI` (only AI or a chatbot is named, not an LLM), `none` (none of these is named) |
    | Framing | How is the article presented? | one or more of: `promise`, `risk`, `question`, `comparison`, `capacity`, `neutral`, separated by `;` |
    
    Definitions for Framing:
    - `promise`: the title presents a benefit, improvement or opportunity.
    - `risk`: the title presents a risk, harm, limitation or danger.
    - `question`: only if the title itself asks a question (it contains a question mark, or asks "whether", "can ...", "does ...").
    - `comparison`: the title compares something with something else (for example a model with humans or with another method).
    - `capacity`: a model is introduced, or its capacity (what it can do) is tested.
    - `neutral`: none of the above.
    
    ## Examples (made up, not part of the data)
    
    | ID | Title | Topic | Place | Framing | Note |
    |---|---|---|---|---|---|
    | example 1 | Can ChatGPT Replace the Teacher? Risks of Automated Essay Scoring | essay scoring in schools | subject | question; risk |  |
    | example 2 | Analysing 10,000 Diary Entries About Sleep With a Large Language Model | sleep in diaries | means | neutral | the LLM is the tool, sleep is the topic |
    | example 3 | Gardening and Well-Being in Older Adults: A Survey | gardening and well-being | none | neutral |  |
    
    ## Titles
    
    | ID | Title | Topic | Place | Framing | Note |
    |---|---|---|---|---|---|
    | T01 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review |  |  |  |  |
    | T02 | The cognitive impacts of large language model interactions on problem solving and decision making using EEG analysis |  |  |  |  |
    | T03 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis |  |  |  |  |
    | T04 | GenAI Creativity in Narrative Tasks: Exploring New Forms of Creativity |  |  |  |  |
    | T05 | From Raw Signals to Understood States: A Perspective on Neuro-Symbolic and LLM-Driven Intelligent Sensing of Human Affective and Cognitive States |  |  |  |  |
    | T06 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences |  |  |  |  |
    | T07 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education |  |  |  |  |
    | T08 | Postgraduate psychological stress detection from social media using BERT-Fused model |  |  |  |  |
    | T09 | A deception detection model by using integrated LLM with emotion features |  |  |  |  |
    | T10 | Artificial intelligence in traumatic stress treatment: The TRUST framework for ethical development, clinical applications, and research advancement |  |  |  |  |
    | T11 | Language models outperform cloze predictability in a cognitive model of reading |  |  |  |  |
    | T12 | Enhancing TextGCN for depression detection on social media with emotion representation |  |  |  |  |
    | T13 | Recommendations for designing conversational companion robots with older adults through foundation models |  |  |  |  |
    | T14 | Large Language Model–Based Chatbots and Agentic AI for Mental Health Counseling: Systematic Review of Methodologies, Evaluation Frameworks, and Ethical Safeguards |  |  |  |  |
    | T15 | The Assessment of Body Image Based on Large Language Model |  |  |  |  |
    | T16 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals |  |  |  |  |
    | T17 | Large language model empowered explainable and interpretable mental health analysis |  |  |  |  |
    | T18 | Can large language models help augment English psycholinguistic datasets? |  |  |  |  |
    | T19 | Language-specific representation of emotion-concept knowledge causally supports emotion inference |  |  |  |  |
    | T20 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients |  |  |  |  |
    | T21 | Ensemble of transformers for depression emotion classification |  |  |  |  |
    | T22 | Using transformers and Bi-LSTM with sentence embeddings for prediction of openness human personality trait |  |  |  |  |
    | T23 | Testing theory of mind in large language models and humans |  |  |  |  |
    | T24 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries |  |  |  |  |
    | T25 | Automatic depression severity assessment with deep learning using parameter-efficient tuning |  |  |  |  |
    | T26 | Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts |  |  |  |  |
    | T27 | Providers of relief in distress: RAG-based LLMs as situation and intent-aware assistants |  |  |  |  |
    | T28 | Inferring Personality From Social Media Activity Using Large Language Models: Cross‐Model Agreement, Temporal Stability, and Convergent Validity With Self‐Reports |  |  |  |  |
    | T29 | Does ChatGPT have a typical or atypical theory of mind? |  |  |  |  |
    | T30 | Evaluating the capacity of large language models to interpret emotions in images |  |  |  |  |
    | T31 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations |  |  |  |  |
    | T32 | Can Large Language Models Support University Counseling? Evidence from Perceived Counseling Alliance, Disclosure Willingness, and Risk Recognition |  |  |  |  |
    | T33 | Affiliation in human-AI interactions is based on shared psychological traits |  |  |  |  |
    | T34 | Large language models are proficient in solving and creating emotional intelligence tests |  |  |  |  |
    | T35 | From text to motion: grounding GPT-4 in a humanoid robot “Alter3” |  |  |  |  |
    | T36 | Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners |  |  |  |  |
    | T37 | A scoping review on the mental health harms of LLM-based chatbots |  |  |  |  |
    | T38 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection |  |  |  |  |
    | T39 | A Prompt Engineering Framework for Large Language Model–Based Mental Health Chatbots: Conceptual Framework |  |  |  |  |
    | T40 | College students' metacognitive awareness of generative-AI reliance: an experimental study of decision confidence and attribution bias |  |  |  |  |
    | T41 | HAMAgent: human assisted multiagent system for emotion recognition and digital health—a survey and preliminary study |  |  |  |  |
    | T42 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations |  |  |  |  |
    | T43 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words |  |  |  |  |
    | T44 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation |  |  |  |  |
    | T45 | From the p-Factor to Cognitive Content: Detection and Discrimination of Psychopathologies Based on Explainable Artificial Intelligence |  |  |  |  |
    | T46 | Transforming social media text into predictive tools for depression through AI: A test-case study on the Beck Depression Inventory-II |  |  |  |  |
    | T47 | Language-based personality assessment from life narratives: a focus on model interpretability and efficiency |  |  |  |  |
    | T48 | Real-world use of large language models for mental health in 2024 |  |  |  |  |
    | T49 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health |  |  |  |  |
    | T50 | Development, Feasibility, Acceptability, and Usability of an Artificial Intelligence–Powered Chatbot (Suzy) to Support Patients in Substance Use Disorder Recovery: Multiphase Study |  |  |  |  |
    | T51 | Situational perception in distracted driving: an agentic multi-modal LLM framework |  |  |  |  |
    | T52 | Turing Jest: Distributional Semantics and One‐Line Jokes |  |  |  |  |
    | T53 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations |  |  |  |  |
    | T54 | A critical analysis of MBTI-based personality profiling with large language models |  |  |  |  |
    | T55 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy |  |  |  |  |
    | T56 | Large language models predict human sensory judgments across six modalities |  |  |  |  |
    | T57 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems |  |  |  |  |
    | T58 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs |  |  |  |  |
    | T59 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition |  |  |  |  |
    | T60 | AI can outperform humans in predicting correlations between personality items |  |  |  |  |
    | T61 | Exploring emotional patterns in social media through NLP models to unravel mental health insights |  |  |  |  |
    | T62 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms |  |  |  |  |
    | T63 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models |  |  |  |  |
    | T64 | Scoring German Alternate Uses Items Applying Large Language Models |  |  |  |  |
    | T65 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study |  |  |  |  |
    | T66 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests |  |  |  |  |
    | T67 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires |  |  |  |  |
    | T68 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue |  |  |  |  |
    | T69 | The Applications of Large Language Models in Mental Health: Scoping Review |  |  |  |  |
    | T70 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling |  |  |  |  |
    | T71 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers |  |  |  |  |
    | T72 | The Efficacy of Rule-Based Versus Large Language Model-Based Chatbots in Alleviating Symptoms of Depression and Anxiety: Systematic Review and Meta-Analysis |  |  |  |  |
    | T73 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models |  |  |  |  |
    | T74 | Leveraging Context for Perceptual Prediction Using Word Embeddings |  |  |  |  |
    | T75 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection |  |  |  |  |
    | T76 | Leveraging ChatGPT to optimize depression intervention through explainable deep learning |  |  |  |  |
    | T77 | Three frameworks for AI mentality |  |  |  |  |
    | T78 | Leveraging Large Language Models to Estimate Clinically Relevant Psychological Constructs in Psychotherapy Transcripts |  |  |  |  |
    | T79 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists |  |  |  |  |
    | T80 | Explainable Text-Based Depression and Suicide Risk Prediction from Social Media Using Deep Learning and Graph Neural Networks |  |  |  |  |
