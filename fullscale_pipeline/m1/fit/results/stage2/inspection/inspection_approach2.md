# Stage-2 inspection material — approach 2

**Purpose.** Choose K for this approach (K₁ for approach 1, K₂ for approach 2) among the candidates of the K protocol (existence flat inside the band; value and stability fall with K). Shown: K 5 (r* 0.3), K 9 (r* 0.6), K 13 (r* 1.0); binary journal matrix (J*).

**What is shown.** Hold-out group 1; of its 5 seeds the fit with the lowest final data loss. Communities in order of size. *Size* = mean article membership m_k (share of all article membership in the community). *Members* = entities with membership ≥ 0.3 (core ≥ 0.5 in brackets). *Reproducibility* = largest cosine between this community's article membership column and any community of each of the group's other 4 seeds, mean over the 4 (1 = found again exactly); *chance* = the same after shuffling the other seeds' articles (non-negative columns overlap by chance). *Origin* = where the community's article membership mass sits in the previous K's shown fit (communities with ≥ 10 %). *Leading journals* = share of the community's article membership mass per journal. Articles are ranked by the membership mass they carry in the community; *share* = their membership share in it. Child hyperedges: share ≥ 0.5 in the community, largest mass first. Authors and organisations appear as counts only.

## Overview

| K | Community | Size | Reproducibility (chance) | Member articles | Member child hyperedges | Member organisations | Origin (previous K) | Leading journal |
|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 0.301 | 0.83 (0.34) | 720 (627) | 18376 (14020) | 783 (644) | — | Scientific reports (8%) |
| 5 | 1 | 0.219 | 0.76 (0.30) | 525 (453) | 20732 (12754) | 529 (424) | — | Journal of medical Internet research (8%) |
| 5 | 4 | 0.194 | 0.68 (0.28) | 462 (402) | 16420 (10623) | 578 (459) | — | Frontiers in psychology (9%) |
| 5 | 2 | 0.165 | 0.80 (0.26) | 389 (337) | 26820 (17348) | 457 (348) | — | Frontiers in psychology (20%) |
| 5 | 0 | 0.121 | 0.69 (0.23) | 316 (262) | 35371 (21253) | 619 (436) | — | Scientific reports (12%) |
| 9 | 3 | 0.189 | 0.76 (0.23) | 462 (372) | 11968 (8727) | 481 (403) | 3 (80%) | Scientific reports (11%) |
| 9 | 4 | 0.169 | 0.68 (0.22) | 421 (354) | 3846 (2611) | 407 (345) | 4 (51%), 3 (21%), 1 (12%) | Frontiers in psychology (11%) |
| 9 | 1 | 0.156 | 0.72 (0.21) | 370 (319) | 7864 (5237) | 368 (304) | 1 (75%) | Frontiers in robotics and AI (7%) |
| 9 | 5 | 0.126 | 0.60 (0.19) | 299 (260) | 7365 (5114) | 380 (302) | 3 (44%), 4 (26%), 1 (11%) | Frontiers in psychology (10%) |
| 9 | 2 | 0.110 | 0.78 (0.19) | 259 (206) | 11335 (7280) | 254 (195) | 2 (75%) | Frontiers in psychology (17%) |
| 9 | 0 | 0.090 | 0.62 (0.17) | 238 (180) | 16051 (10027) | 348 (245) | 0 (46%), 1 (20%), 3 (18%) | Scientific reports (11%) |
| 9 | 8 | 0.065 | 0.52 (0.15) | 155 (131) | 13091 (8584) | 248 (196) | 1 (28%), 0 (26%), 2 (17%) | Journal of medical Internet research (8%) |
| 9 | 7 | 0.054 | 0.47 (0.14) | 133 (108) | 12009 (7537) | 203 (152) | 4 (30%), 2 (26%), 0 (16%) | Frontiers in psychology (21%) |
| 9 | 6 | 0.040 | 0.44 (0.13) | 96 (77) | 13151 (8566) | 148 (107) | 4 (39%), 3 (20%), 0 (20%) | Scientific reports (18%) |
| 13 | 3 | 0.151 | 0.53 (0.21) | 385 (290) | 7802 (5273) | 310 (254) | 3 (63%), 4 (15%) | Scientific reports (9%) |
| 13 | 1 | 0.144 | 0.65 (0.20) | 346 (296) | 3957 (2914) | 311 (261) | 1 (59%), 4 (11%) | Frontiers in psychology (7%) |
| 13 | 4 | 0.123 | 0.59 (0.18) | 308 (260) | 3186 (2270) | 299 (240) | 4 (60%) | Frontiers in psychology (9%) |
| 13 | 5 | 0.114 | 0.50 (0.17) | 273 (233) | 4000 (2958) | 289 (245) | 5 (53%), 3 (16%) | Scientific reports (9%) |
| 13 | 2 | 0.098 | 0.72 (0.17) | 240 (183) | 6872 (4514) | 194 (160) | 2 (60%) | Frontiers in psychology (21%) |
| 13 | 0 | 0.069 | 0.40 (0.15) | 185 (144) | 6089 (4373) | 273 (210) | 0 (32%), 1 (14%), 3 (13%) | Frontiers in robotics and AI (9%) |
| 13 | 8 | 0.052 | 0.36 (0.14) | 134 (91) | 8292 (5233) | 257 (192) | 8 (31%), 1 (15%), 4 (14%) | Journal of medical Internet research (8%) |
| 13 | 12 | 0.046 | 0.24 (0.12) | 124 (95) | 6073 (4551) | 174 (139) | 0 (24%), 3 (21%), 1 (15%) | Scientific reports (13%) |
| 13 | 7 | 0.045 | 0.33 (0.13) | 111 (93) | 6250 (4362) | 152 (117) | 7 (31%), 4 (17%), 3 (16%) | PloS one (12%) |
| 13 | 10 | 0.042 | 0.23 (0.12) | 102 (85) | 5032 (3708) | 168 (133) | 0 (24%), 3 (21%), 5 (16%) | Scientific reports (8%) |
| 13 | 11 | 0.042 | 0.41 (0.12) | 103 (86) | 7048 (5063) | 139 (114) | 2 (20%), 0 (19%), 4 (13%) | Frontiers in psychology (17%) |
| 13 | 9 | 0.040 | 0.47 (0.12) | 99 (86) | 5923 (4373) | 130 (106) | 0 (30%), 8 (14%), 5 (14%) | Scientific reports (14%) |
| 13 | 6 | 0.032 | 0.31 (0.11) | 80 (61) | 7086 (4540) | 118 (92) | 6 (40%), 8 (21%), 3 (11%) | Scientific reports (14%) |

## K 5 (r* 0.3) — seed 1 of hold-out group 1

### K 5 · community 3 — size 0.301, reproducibility 0.83 (chance 0.34)

Leading journals: Scientific reports 8%; Sensors 6%; Frontiers in psychology 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC12913122 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations | Frontiers in big data | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 0.99 |
| PMC12417593 | Enhancing TextGCN for depression detection on social media with emotion representation | Frontiers in psychology | 1.00 |
| PMC12190728 | Using transformers and Bi-LSTM with sentence embeddings for prediction of openness human personality trait | PeerJ. Computer science | 1.00 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | PloS one | 1.00 |

Characteristic child hyperedges: use/P/en (0.68); bert/C/focal (0.98); bert/C/focal model/C/en (0.89); fine_tune/P/en (0.58); transformer_model/C/focal (0.78); roberta/C/focal (0.84); propose/P/en (0.51); extract/P/en (0.58); language_model/C/focal pre_trained/M/en (0.93); distilbert/C/focal (0.83); bert/C/focal embedding/C/en (0.96); bert/C/focal model/C/en pre_trained/M/en (0.97)

### K 5 · community 1 — size 0.219, reproducibility 0.76 (chance 0.30)

Leading journals: Journal of medical Internet research 8%; Frontiers in robotics and AI 6%; Frontiers in psychology 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 0.85 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.91 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 0.80 |
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC13439252 | Scalable, context-sensitive psychiatric assessment with large language models and brief diaries | Psychological medicine | 0.93 |
| PMC12594504 | (title not in the OpenAlex cache) | JMIR mental health | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.75); guide/P/en (0.58); power/P/en (0.65); review/C/en (0.58); operate/P/en (0.57); face/P/en (0.68); evolve/P/en (0.64); based/M/en chatbot/C/en llm/C/focal (0.60); advance/P/en (0.54); based/M/en ca/C/en llm/C/focal (0.99); robot/C/en (0.52); deploy/P/en (0.53)

### K 5 · community 4 — size 0.194, reproducibility 0.68 (chance 0.28)

Leading journals: Frontiers in psychology 9%; Scientific reports 8%; Behavior research methods 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 1.00 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.92 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 1.00 |

Characteristic child hyperedges: be/P/en (0.71); gpt_4/C/focal (0.78); gpt_3/C/focal (0.85); human/C/en (0.53); gpt_3_5/C/focal (0.52); fact/C/en (0.59); estimate/P/en (0.61); possible/C/en (0.53); calculate/P/en (0.54); gpt_2/C/focal (0.59); high/C/en (0.53); correlate/P/en (0.75)

### K 5 · community 2 — size 0.165, reproducibility 0.80 (chance 0.26)

Leading journals: Frontiers in psychology 20%; Behavioral sciences 8%; JMIR mental health 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.98 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.86 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.55); participant/C/en (0.69); user/C/en (0.55); student/C/en (0.85); feel/P/en (0.93); perceive/P/en (0.71); people/C/en (0.77); individual/C/en (0.66); write/P/en (0.64); rate/P/en (0.60); interact/P/en (0.70); chatgpt/C/focal response/C/en (0.91)

### K 5 · community 0 — size 0.121, reproducibility 0.69 (chance 0.23)

Leading journals: Scientific reports 12%; Frontiers in psychology 5%; Frontiers in artificial intelligence 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 1.00 |
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 0.93 |
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 0.97 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.93 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 0.67 |
| PMC11870376 | Comparing the performance of a large language model and naive human interviewers in interviewing children about a witnessed mock-event | PloS one | 0.92 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.98 |

Characteristic child hyperedges: llm/C/focal performance/C/en (0.52); llama_3/C/focal (0.71); llama/C/focal (0.62); gemini/C/focal (0.59); perform/P/en well/M/en (0.52); fine_tuning/C/en (0.54); gpt_4o_mini/C/focal (0.74); outperform/P/en significantly/M/en (0.56); gpt_3_5_turbo/C/focal (0.66); surpass/P/en (0.50); accuracy/C/en high/M/en (0.63); gpt_5_mini/C/focal (0.88)

## K 9 (r* 0.6) — seed 3 of hold-out group 1

### K 9 · community 3 — size 0.189, reproducibility 0.76 (chance 0.23); origin K 5 community 3 (80%)

Leading journals: Scientific reports 11%; Sensors 9%; Frontiers in psychiatry 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11911012 | Beyond rating scales: With targeted evaluation, large language models are poised for psychological assessment | Psychiatry research | 0.93 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12913122 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations | Frontiers in big data | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 0.99 |
| PMC11188778 | Leveraging ChatGPT to optimize depression intervention through explainable deep learning | Frontiers in psychiatry | 0.93 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | PloS one | 0.98 |
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 0.95 |
| PMC7835447 | Text classification models for the automatic detection of nonmedical prescription medication use from social media | BMC medical informatics and decision making | 1.00 |

Characteristic child hyperedges: bert/C/focal model/C/en (0.67); roberta/C/focal (0.65); transformer_model/C/focal (0.56); bert/C/focal embedding/C/en (0.89); bert/C/focal model/C/en pre_trained/M/en (0.89); language_model/C/focal pre_trained/M/en (0.69); distilbert/C/focal (0.60); embedding/C/en (0.64); pretraine/P/en (0.63); comprise/P/en (0.62); based/M/en bert/C/focal model/C/en (0.60); pre_train/P/en (0.79)

### K 9 · community 4 — size 0.169, reproducibility 0.68 (chance 0.22); origin K 5 community 4 (51%), K 5 community 3 (21%), K 5 community 1 (12%)

Leading journals: Frontiers in psychology 11%; Journal of medical Internet research 5%; Frontiers in digital health 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13365878 | AI Chatbot Suicide Risk Detection and Response: Human Validation Study of the Open-Source VERA-MH Safety Evaluation | JMIR AI | 1.00 |
| PMC12860732 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection | iScience | 0.94 |
| PMC11093288 | A machine learning approach to detect potentially harmful and protective suicide-related content in broadcast media | PloS one | 1.00 |
| PMC9425293 | Automatic rating of therapist facilitative interpersonal skills in text: A natural language processing application | Frontiers in digital health | 1.00 |
| PMC11685529 | Deep neural networks and humans both benefit from compositional language structure | Nature communications | 1.00 |
| PMC12909584 | Editorial: The convergence of AI, LLMs, and industry 4.0: enhancing BCI, HMI, and neuroscience research | Frontiers in computational neuroscience | 1.00 |
| PMC12953620 | Increasing engagement with cognitive-behavioral therapy (CBT) using generative AI: a randomized controlled trial (RCT) | Communications medicine | 0.99 |
| PMC11329850 | Large Language Models Versus Expert Clinicians in Crisis Prediction Among Telemental Health Patients: Comparative Study | JMIR mental health | 0.85 |

Characteristic child hyperedges: be/P/en (0.76); bert/C/focal (0.55); undergo/P/en (0.51); relevant/C/en (0.67); bertagent/C/focal (1.00); stratify/P/en (0.84); strong/C/en (0.55); melbert/C/focal (0.72); proceed/P/en (0.72); imperative/C/en (0.66); group/P/en (0.50); successful/C/en (0.87)

### K 9 · community 1 — size 0.156, reproducibility 0.72 (chance 0.21); origin K 5 community 1 (75%)

Leading journals: Frontiers in robotics and AI 7%; JMIR formative research 7%; Internet interventions 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC12594504 | (title not in the OpenAlex cache) | JMIR mental health | 0.99 |
| PMC13504747 | Artificial intelligence in traumatic stress treatment: The TRUST framework for ethical development, clinical applications, and research advancement | Journal of traumatic stress | 1.00 |
| PMC12485036 | Optimizing large language models for detecting symptoms of depression/anxiety in chronic diseases patient communications | NPJ digital medicine | 0.98 |
| PMC12990127 | Providers of relief in distress: RAG-based LLMs as situation and intent-aware assistants | Frontiers in artificial intelligence | 1.00 |
| PMC12349093 | Multimodal Sensing-Enabled Large Language Models for Automated Emotional Regulation: A Review of Current Technologies, Opportunities, and Challenges | Sensors | 1.00 |
| PMC12677730 | Comparing Human and AI Therapists in Behavioral Activation for Depression: Cross-Sectional Questionnaire Study | JMIR formative research | 0.99 |

Characteristic child hyperedges: llm/C/focal (0.78); power/P/en (0.53); face/P/en (0.52); bridge/P/en (0.55); protect/P/en (0.67); script/P/en (0.74); promising/C/en (0.81); app/C/en (0.72); center/P/en (0.78); be/M/en store/P/en (0.85); supply/P/en (0.82); store/P/en (0.77)

### K 9 · community 5 — size 0.126, reproducibility 0.60 (chance 0.19); origin K 5 community 3 (44%), K 5 community 4 (26%), K 5 community 1 (11%)

Leading journals: Frontiers in psychology 10%; Scientific reports 9%; Frontiers in robotics and AI 3%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 1.00 |
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC13439252 | Scalable, context-sensitive psychiatric assessment with large language models and brief diaries | Psychological medicine | 1.00 |
| PMC10898781 | Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners | Open mind : discoveries in cognitive science | 1.00 |
| PMC11870376 | Comparing the performance of a large language model and naive human interviewers in interviewing children about a witnessed mock-event | PloS one | 0.85 |

Characteristic child hyperedges: gpt_4/C/focal (0.58); gpt/C/focal (0.62); english/C/en (0.50); quantify/P/en (0.50); chunk/C/en (0.91); submit/P/en (0.62); formulate/P/en (0.51); index/P/en (0.87); randomly/M/en sample/P/en (0.88); cluster/C/en (0.55); cluster/P/en (0.81); be/M/en submit/P/en (0.68)

### K 9 · community 2 — size 0.110, reproducibility 0.78 (chance 0.19); origin K 5 community 2 (75%)

Leading journals: Frontiers in psychology 17%; Behavioral sciences 10%; Digital health 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 0.97 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.92 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 1.00 |
| PMC13509560 | Can Large Language Models Support University Counseling? Evidence from Perceived Counseling Alliance, Disclosure Willingness, and Risk Recognition | Behavioral sciences | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | Frontiers in psychology | 1.00 |
| PMC10837442 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires | Scientific reports | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.64); participant/C/en (0.51); feel/P/en (0.84); people/C/en (0.69); student/C/en (0.63); receive/P/en (0.59); chatgpt/C/focal response/C/en (0.74); experience/P/en (0.57); talk/P/en (0.69); say/P/en (0.59); get/P/en (0.53); think/P/en (0.66)

### K 9 · community 0 — size 0.090, reproducibility 0.62 (chance 0.17); origin K 5 community 0 (46%), K 5 community 1 (20%), K 5 community 3 (18%)

Leading journals: Scientific reports 11%; Frontiers in robotics and AI 7%; Frontiers in psychology 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 0.94 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 1.00 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 1.00 |
| PMC12303271 | Leveraging large language models for automated depression screening | PLOS digital health | 1.00 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 1.00 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 0.91 |

Characteristic child hyperedges: cockpit_llama/C/focal (0.98); palm_2/C/focal (0.77); mentallama/C/focal (0.80); urdubert/C/focal (0.95); framework/C/en our/M/en (0.58); deepseek_r1/C/focal (0.58); note/C/en (0.59); qwen/C/focal (0.74); approach/C/en based/M/en llm/C/focal (0.55); wang/C/en (0.76); llm/C/focal naive/M/en (0.84); benchmark/P/en (0.58)

### K 9 · community 8 — size 0.065, reproducibility 0.52 (chance 0.15); origin K 5 community 1 (28%), K 5 community 0 (26%), K 5 community 2 (17%)

Leading journals: Journal of medical Internet research 8%; PloS one 6%; Scientific reports 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.73 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.94 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.91 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 0.93 |
| PMC10551796 | Suicide Risk Assessments Through the Eyes of ChatGPT-3.5 Versus ChatGPT-4: Vignette Study | JMIR mental health | 1.00 |
| PMC12686698 | A Scoping Review of Large Language Models in Personal Sleep Wellness | Mayo Clinic proceedings. Digital health | 0.84 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 0.73 |
| PMC11654116 | Comparative analysis of BERT-based and generative large language models for detecting suicidal ideation: a performance evaluation study | Cadernos de saúde pública | 0.87 |

Characteristic child hyperedges: review/C/en (0.53); health/C/en mental/M/en (0.58); based/M/en chatbot/C/en llm/C/focal (0.51); cbs/C/en llm/C/focal (1.00); health/C/en mental/M/en support/C/en (0.70); based/M/en ca/C/en llm/C/focal (0.70); cb/C/en llm/C/focal (0.84); health/C/en mental/M/en professional/C/en (0.89); ideation/C/en suicidal/M/en (0.89); scope/P/en (0.93); risk/C/en suicide/C/en (0.81); agent/C/en based/M/en conversational/M/en llm/C/focal (0.56)

### K 9 · community 7 — size 0.054, reproducibility 0.47 (chance 0.14); origin K 5 community 4 (30%), K 5 community 2 (26%), K 5 community 0 (16%)

Leading journals: Frontiers in psychology 21%; JMIR mental health 6%; PloS one 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.27 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.89 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 0.85 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.86 |
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 0.93 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 0.98 |

Characteristic child hyperedges: surprisal/C/en (0.60); assume/P/en (0.54); cai/C/en enhanced/M/en llm/C/focal (0.96); frequency/C/en llm/C/focal word/C/en (0.98); avhubert/C/focal (1.00); claim/P/en (0.56); tom/C/en (0.66); view/C/en (0.86); convey/P/en (0.66); rise/P/en (0.88); supplement/P/en (0.53); unlikely/C/en (0.58)

### K 9 · community 6 — size 0.040, reproducibility 0.44 (chance 0.13); origin K 5 community 4 (39%), K 5 community 3 (20%), K 5 community 0 (20%)

Leading journals: Scientific reports 18%; Journal of Intelligence 7%; Behavior research methods 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.67 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 1.00 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 0.74 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 1.00 |
| PMC12454144 | Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts | Nature human behaviour | 1.00 |
| PMC12383806 | Supervised Learning and Large Language Model Benchmarks on Mental Health Datasets: Cognitive Distortions and Suicidal Risks in Chinese Social Media | Bioengineering | 1.00 |
| PMC11399123 | Large language models predict human sensory judgments across six modalities | Scientific reports | 1.00 |

Characteristic child hyperedges: generated/M/en llm/C/focal norm/C/en (0.99); correlation/C/en (0.59); accuracy/C/en percent/C/en (0.70); gpt_3_5/C/focal gpt_4/C/focal (0.53); overlap/P/en (0.75); f1/C/en score/C/en (0.77); gpt_4/C/focal response/C/en (0.68); gpt_4/C/focal performance/C/en (0.60); conclude/P/en (0.59); significant/C/en statistically/M/en (0.68); color/C/en (0.68); human/M/en rating/C/en (0.56)

## K 13 (r* 1.0) — seed 1 of hold-out group 1

### K 13 · community 3 — size 0.151, reproducibility 0.53 (chance 0.21); origin K 9 community 3 (63%), K 9 community 4 (15%)

Leading journals: Scientific reports 9%; Sensors 8%; Frontiers in psychiatry 8%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 0.98 |
| PMC11911012 | Beyond rating scales: With targeted evaluation, large language models are poised for psychological assessment | Psychiatry research | 0.88 |
| PMC11607554 | AI for Analyzing Mental Health Disorders Among Social Media Users: Quarter-Century Narrative Review of Progress and Challenges | Journal of medical Internet research | 1.00 |
| PMC7835447 | Text classification models for the automatic detection of nonmedical prescription medication use from social media | BMC medical informatics and decision making | 1.00 |
| PMC11527284 | Postgraduate psychological stress detection from social media using BERT-Fused model | PloS one | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 0.86 |
| PMC10308283 | Automatic depression severity assessment with deep learning using parameter-efficient tuning | Frontiers in psychiatry | 0.94 |
| PMC13576147 | HMDF-Net: a transfer learning-based heterogeneous multimodal dynamic fusion network for depression detection among inmates in correctional facilities | Frontiers in psychiatry | 1.00 |

Characteristic child hyperedges: bert/C/focal (0.60); bert/C/focal model/C/en (0.51); roberta/C/focal (0.50); language_model/C/focal pre_trained/M/en (0.54); bert/C/focal embedding/C/en (0.68); distilbert/C/focal (0.52); bert/C/focal model/C/en pre_trained/M/en (0.66); comprise/P/en (0.66); pretraine/P/en (0.51); fuse/P/en (0.93); model/C/en roberta/C/focal (0.53); pre_train/P/en (0.58)

### K 13 · community 1 — size 0.144, reproducibility 0.65 (chance 0.20); origin K 9 community 1 (59%), K 9 community 4 (11%)

Leading journals: Frontiers in psychology 7%; Frontiers in robotics and AI 5%; Scientific reports 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC13504747 | Artificial intelligence in traumatic stress treatment: The TRUST framework for ethical development, clinical applications, and research advancement | Journal of traumatic stress | 1.00 |
| PMC13597320 | (title not in the OpenAlex cache) | Frontiers in robotics and AI | 0.98 |
| PMC12568598 | Situational perception in distracted driving: an agentic multi-modal LLM framework | Frontiers in artificial intelligence | 0.89 |
| PMC12615300 | Internet-delivered cognitive behavioral therapy for insomnia: The future of insomnia treatment with large language models | Sleep medicine: X | 1.00 |
| PMC12838294 | A Selective RAG-Enhanced Hybrid ML-LLM Framework for Efficient and Explainable Fatigue Prediction Using Wearable Sensor Data | Bioengineering | 1.00 |
| PMC12551617 | Generative artificial intelligence in posttraumatic stress disorder treatment: Exploring five different use cases | Journal of traumatic stress | 1.00 |
| PMC12379475 | An intelligent agent for sentence completion test: creation and application in depression assessment | Frontiers in psychology | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.80); power/P/en (0.53); be/M/en power/P/en (0.53); diagnostic/C/en routine/M/en (0.53); script/P/en (0.53); chunk/C/en (0.67); supply/P/en (0.87); chunk/C/en non_overlapping/M/en (0.65); promising/C/en (0.53); 2%2e0/M/en socrates/C/en (0.96); unexplored/C/en (0.67); redefine/P/en (0.96)

### K 13 · community 4 — size 0.123, reproducibility 0.59 (chance 0.18); origin K 9 community 4 (60%)

Leading journals: Frontiers in psychology 9%; Frontiers in digital health 5%; Open mind : discoveries in cognitive science 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 0.98 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 0.83 |
| PMC10898781 | Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners | Open mind : discoveries in cognitive science | 0.90 |
| PMC12067846 | Reasoning language models for more transparent prediction of suicide risk | BMJ mental health | 1.00 |
| PMC12239686 | Evaluating the Quality of Psychotherapy Conversational Agents: Framework Development and Cross-Sectional Study | JMIR formative research | 1.00 |
| PMC12886016 | Transforming dementia caregiver support with AI-powered social robotics | Frontiers in robotics and AI | 0.95 |
| PMC10932590 | (title not in the OpenAlex cache) | Open mind : discoveries in cognitive science | 0.96 |
| PMC9425293 | Automatic rating of therapist facilitative interpersonal skills in text: A natural language processing application | Frontiers in digital health | 1.00 |

Characteristic child hyperedges: be/P/en (0.63); important/C/en (0.52); point_out/P/en (0.87); bertagent/C/focal (0.93); feasible/C/en (0.55); respect/C/en (0.55); sit/P/en (0.52); successful/C/en (0.93); acceptable/C/en (0.79); ought/P/en (0.57); less/M/en likely/C/en (0.76); well_suited/C/en (0.76)

### K 13 · community 5 — size 0.114, reproducibility 0.50 (chance 0.17); origin K 9 community 5 (53%), K 9 community 3 (16%)

Leading journals: Scientific reports 9%; Frontiers in psychology 6%; Behavior research methods 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 0.97 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |
| PMC11237038 | Gromov–Wasserstein unsupervised alignment reveals structural correspondences between the color similarity structures of humans and large language models | Scientific reports | 1.00 |
| PMC12402258 | Correspondence of high dimensional emotion structures elicited from video clips between humans and multimodal LLMs | Scientific reports | 1.00 |
| PMC13051022 | Assessing novelty, feasibility and value of creative ideas with an unsupervised approach using GPT‐4 | British journal of psychology | 1.00 |
| PMC13668686 | (title not in the OpenAlex cache) | Nature medicine | 1.00 |
| PMC12500800 | Crowdsourced and AI-generated age-of-acquisition (AoA) norms for vocabulary in print: Extending the Kuperman et al. (2012) norms | Behavior research methods | 0.97 |
| PMC12727754 | Introducing the fusion innovation test as a new paradigm for studying realworld creative problem solving | Scientific reports | 1.00 |

Characteristic child hyperedges: use/P/en (0.52); gpt_4/C/focal (0.73); be/M/en sample/P/en (0.61); api/C/en openai/C/en (0.56); states/C/en united/C/en (0.94); randomly/M/en sample/P/en (0.70); index/P/en (0.64); affiliate/P/en (1.00); appendix/C/en (0.61); material/C/en supplementary/C/en (0.84); july/C/en (0.54); appendix/C/en si/C/en (0.67)

### K 13 · community 2 — size 0.098, reproducibility 0.72 (chance 0.17); origin K 9 community 2 (60%)

Leading journals: Frontiers in psychology 21%; Behavioral sciences 12%; Digital health 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 0.97 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC10837442 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires | Scientific reports | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.58); feel/P/en (0.80); people/C/en (0.56); chatgpt/C/focal response/C/en (0.51); express/P/en (0.52); experience/P/en (0.51); get/P/en (0.51); say/P/en (0.53); play/P/en (0.60); talk/P/en (0.60); think/P/en (0.57); necessary/C/en (0.51)

### K 13 · community 0 — size 0.069, reproducibility 0.40 (chance 0.15); origin K 9 community 0 (32%), K 9 community 1 (14%), K 9 community 3 (13%)

Leading journals: Frontiers in robotics and AI 9%; Scientific reports 8%; Frontiers in psychology 8%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 1.00 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.95 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 0.97 |
| PMC13062796 | Human–AI co-research on design and evaluation of Embodied Conversational Agent in rehabilitation contexts | Frontiers in robotics and AI | 1.00 |
| PMC12998858 | Development, system design, safety, and performance metrics of a conversational agent for reducing depressive and anxious symptoms based on a large language model: The MHAI study | PloS one | 1.00 |
| PMC12343941 | Development and validation of large language model rating scales for automatically transcribed psychological therapy sessions | Scientific reports | 1.00 |

Characteristic child hyperedges: engineering/C/en prompt/M/en (0.64); lay/P/en (0.82); urdubert/C/focal (0.79); bing/C/en gpt_4/C/focal (0.83); llm/C/focal naive/M/en (0.52); situate/P/en (0.79); unify/P/en (0.87); llama_4/C/focal scout/C/en (0.94); uncover/P/en (0.91); incur/P/en (0.52); cbt/C/en llm/C/focal system/C/en vr/C/en (1.00); group/P/en (0.71)

### K 13 · community 8 — size 0.052, reproducibility 0.36 (chance 0.14); origin K 9 community 8 (31%), K 9 community 1 (15%), K 9 community 4 (14%)

Leading journals: Journal of medical Internet research 8%; PloS one 5%; JMIR formative research 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.55 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.85 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 0.95 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.80 |
| PMC13388895 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs | Frontiers in digital health | 0.72 |
| PMC12677872 | (title not in the OpenAlex cache) | Journal of medical Internet research | 0.96 |
| PMC13236030 | Opportunities and risks of large language models in digital interventions for substance use disorders | Current opinion in psychiatry | 0.93 |
| PMC13373273 | Are artificial intelligence chatbots safe for suicide risk assessment? A narratively synthesized review of current evidence | Global mental health | 0.93 |

Characteristic child hyperedges: health/C/en mental/M/en (0.58); cbs/C/en llm/C/focal (0.99); health/C/en mental/M/en support/C/en (0.72); cb/C/en llm/C/focal (0.70); scope/P/en (0.78); cai/C/en enhanced/M/en llm/C/focal (0.92); risk/P/en (0.85); health/C/en mental/M/en professional/C/en (0.55); concern/C/en ethical/M/en (0.56); health/C/en llm/C/focal mental/M/en user/C/en (0.67); recent/M/en review/C/en (0.64); language/C/en natural/M/en processing/C/en (0.71)

### K 13 · community 12 — size 0.046, reproducibility 0.24 (chance 0.12); origin K 9 community 0 (24%), K 9 community 3 (21%), K 9 community 1 (15%)

Leading journals: Scientific reports 13%; Frontiers in robotics and AI 7%; Frontiers in artificial intelligence 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 0.72 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.74 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 0.69 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 0.89 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 0.76 |
| PMC12307350 | The cognitive impacts of large language model interactions on problem solving and decision making using EEG analysis | Frontiers in computational neuroscience | 0.99 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.41 |

Characteristic child hyperedges: wang/C/en (0.82); hubert/C/focal (0.50); funny/C/en (0.90); mixtral/C/focal (0.83); progress/P/en (0.91); compromise/P/en (0.81); boost/P/en (0.69); dp_care/C/en (1.00); llm/C/focal so_called/M/en (0.93); devise/P/en (0.92); li/C/en (0.80); nonjoke/C/en (1.00)

### K 13 · community 7 — size 0.045, reproducibility 0.33 (chance 0.13); origin K 9 community 7 (31%), K 9 community 4 (17%), K 9 community 3 (16%)

Leading journals: PloS one 12%; Frontiers in psychology 9%; Scientific reports 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.28 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.98 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC11399123 | Large language models predict human sensory judgments across six modalities | Scientific reports | 0.85 |
| PMC13439252 | Scalable, context-sensitive psychiatric assessment with large language models and brief diaries | Psychological medicine | 1.00 |

Characteristic child hyperedges: generated/M/en llm/C/focal norm/C/en (0.79); frequency/C/en llm/C/focal word/C/en (0.93); fit/P/en (0.56); clear/C/en (0.64); conscious/C/en (0.82); exploit/P/en (0.51); impose/P/en (0.56); self_reports/C/en (0.88); our/M/en sample/C/en (0.94); apparent/C/en (0.94); unlikely/C/en (0.57); human/M/en norm/C/en (0.66)

### K 13 · community 10 — size 0.042, reproducibility 0.23 (chance 0.12); origin K 9 community 0 (24%), K 9 community 3 (21%), K 9 community 5 (16%)

Leading journals: Scientific reports 8%; Frontiers in psychology 7%; Entropy 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.23 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.50 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 0.99 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 0.91 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 0.79 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | Frontiers in psychology | 1.00 |
| PMC13229841 | Detection of Self-Harm in Electronic Mental Health Records Using Privacy-Preserving Local Language Models: Methodological Study | JMIR mental health | 0.95 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 0.79 |

Characteristic child hyperedges: discover/P/en (0.81); ranking/C/en (0.81); source/P/en (0.80); push/P/en (0.69); rank/P/en (0.75); private/M/en speech/C/en (0.99); axis/C/en (0.89); teacher/C/en (0.65); plausible/C/en (0.88); equation/C/en (0.88); be/M/en task/P/en (0.61); pfd/C/en toolkit/C/en (1.00)

### K 13 · community 11 — size 0.042, reproducibility 0.41 (chance 0.12); origin K 9 community 2 (20%), K 9 community 0 (19%), K 9 community 4 (13%)

Leading journals: Frontiers in psychology 17%; Scientific reports 7%; BMC psychology 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 0.75 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.22 |
| PMC12686698 | A Scoping Review of Large Language Models in Personal Sleep Wellness | Mayo Clinic proceedings. Digital health | 0.97 |
| PMC13559149 | Large Language Models as a New Tool for Therapists in Internet-Based Cognitive Behavioral Therapy: Blinded Clinician Rating Pilot Experiment | JMIR mental health | 0.90 |
| PMC13365878 | AI Chatbot Suicide Risk Detection and Response: Human Validation Study of the Open-Source VERA-MH Safety Evaluation | JMIR AI | 1.00 |
| PMC13359307 | Inferring Personality From Social Media Activity Using Large Language Models: Cross‐Model Agreement, Temporal Stability, and Convergent Validity With Self‐Reports | Journal of personality | 1.00 |

Characteristic child hyperedges: based/M/en ca/C/en llm/C/focal (0.59); discrepancy/C/en (0.62); note/C/en (0.51); ci/C/en percent/C/en (0.69); stratify/P/en (0.87); complicate/P/en (0.88); diverge/P/en (0.59); claude_sonnet_3_5/C/focal (0.61); anthropic/C/en (0.79); gemini_1_5_pro/C/focal (0.55); bound/P/en (0.92); pool/P/en (0.87)

### K 13 · community 9 — size 0.040, reproducibility 0.47 (chance 0.12); origin K 9 community 0 (30%), K 9 community 8 (14%), K 9 community 5 (14%)

Leading journals: Scientific reports 14%; Sensors 9%; NPJ digital medicine 8%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.20 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC12427617 | Leveraging Large Language Models to Estimate Clinically Relevant Psychological Constructs in Psychotherapy Transcripts | Computational psychiatry | 0.80 |
| PMC13631235 | (title not in the OpenAlex cache) | NPJ digital medicine | 0.99 |
| PMC11379836 | Explainable depression symptom detection in social media | Health information science and systems | 1.00 |
| PMC12589491 | Enhanced large language models for effective screening of depression and anxiety | Communications medicine | 0.96 |
| PMC11722838 | Cockpit-Llama: Driver Intent Prediction in Intelligent Cockpit via Large Language Model | Sensors | 1.00 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 1.00 |

Characteristic child hyperedges: cockpit_llama/C/focal (0.92); palm_2/C/focal (0.66); avhubert/C/focal (0.99); qwen/C/focal (0.56); drop/P/en (0.89); automl/C/en palm_2/C/focal (0.80); llm/C/focal self_distance/C/en (0.91); fuel/P/en (0.91); bar/C/en chart/C/en (0.69); mistral/C/focal (0.61); modulate/P/en (0.78); internalize/P/en (0.82)

### K 13 · community 6 — size 0.032, reproducibility 0.31 (chance 0.11); origin K 9 community 6 (40%), K 9 community 8 (21%), K 9 community 3 (11%)

Leading journals: Scientific reports 14%; JMIR mental health 6%; Frontiers in psychiatry 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 0.91 |
| PMC12194149 | Scoring German Alternate Uses Items Applying Large Language Models | Journal of Intelligence | 1.00 |
| PMC12454144 | Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts | Nature human behaviour | 1.00 |
| PMC12383806 | Supervised Learning and Large Language Model Benchmarks on Mental Health Datasets: Cognitive Distortions and Suicidal Risks in Chinese Social Media | Bioengineering | 1.00 |
| PMC12712314 | DepGLM: Depression degree recognition on social media based on large language models | Digital health | 1.00 |
| PMC12133009 | Evaluating the capacity of large language models to interpret emotions in images | PloS one | 1.00 |

Characteristic child hyperedges: equal/P/en (0.59); accuracy/C/en percent/C/en (0.65); f1/C/en score/C/en (0.85); gpt_4/C/focal performance/C/en (0.51); tom/C/en (0.69); difference/C/en significant/M/en (0.74); positive/C/en (0.85); difference/C/en no/M/en (0.86); personality/C/en trait/C/en (0.65); higher/M/en (0.71); moderate/C/en (0.76); weight/P/en (0.73)
