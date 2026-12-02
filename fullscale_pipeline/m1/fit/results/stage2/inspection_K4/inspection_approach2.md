# Stage-2 inspection material — approach 2

**Purpose.** Choose K for this approach (K₁ for approach 1, K₂ for approach 2) among the candidates of the K protocol (existence flat inside the band; value and stability fall with K). Shown: K 4 (r* 0.3), K 6 (r* 0.3), K 9 (r* 0.6); binary journal matrix (J*).

**What is shown.** Hold-out group 1; of its 5 seeds the fit with the lowest final data loss. Communities in order of size. *Size* = mean article membership m_k (share of all article membership in the community). *Members* = entities with membership ≥ 0.3 (core ≥ 0.5 in brackets). *Reproducibility* = largest cosine between this community's article membership column and any community of each of the group's other 4 seeds, mean over the 4 (1 = found again exactly); *chance* = the same after shuffling the other seeds' articles (non-negative columns overlap by chance). *Origin* = where the community's article membership mass sits in the previous K's shown fit (communities with ≥ 10 %). *Leading journals* = share of the community's article membership mass per journal. Articles are ranked by the membership mass they carry in the community; *share* = their membership share in it. Child hyperedges: share ≥ 0.5 in the community, largest mass first. Authors and organisations appear as counts only.

## Overview

| K | Community | Size | Reproducibility (chance) | Member articles | Member child hyperedges | Member organisations | Origin (previous K) | Leading journal |
|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 0.359 | 0.89 (0.41) | 859 (766) | 21051 (15731) | 929 (788) | — | Scientific reports (9%) |
| 4 | 1 | 0.255 | 0.81 (0.34) | 607 (520) | 26934 (16402) | 664 (549) | — | Frontiers in robotics and AI (8%) |
| 4 | 2 | 0.222 | 0.82 (0.32) | 520 (455) | 30582 (19262) | 598 (497) | — | Frontiers in psychology (17%) |
| 4 | 0 | 0.163 | 0.76 (0.29) | 426 (353) | 43058 (28409) | 762 (559) | — | Scientific reports (12%) |
| 6 | 3 | 0.233 | 0.80 (0.28) | 556 (469) | 16341 (12315) | 567 (474) | 3 (85%) | Scientific reports (9%) |
| 6 | 4 | 0.205 | 0.68 (0.26) | 489 (430) | 7930 (5456) | 549 (424) | 3 (35%), 1 (28%), 0 (21%) | Frontiers in psychology (8%) |
| 6 | 1 | 0.172 | 0.71 (0.24) | 406 (351) | 16239 (9767) | 443 (341) | 1 (74%), 2 (10%) | Frontiers in psychology (7%) |
| 6 | 2 | 0.153 | 0.78 (0.23) | 347 (315) | 22786 (15150) | 396 (299) | 2 (81%) | Frontiers in psychology (19%) |
| 6 | 0 | 0.122 | 0.70 (0.21) | 313 (252) | 27900 (16896) | 595 (438) | 0 (48%), 1 (24%), 3 (20%) | Scientific reports (9%) |
| 6 | 5 | 0.115 | 0.67 (0.20) | 268 (243) | 22926 (14927) | 381 (308) | 3 (35%), 0 (33%), 2 (19%) | Scientific reports (13%) |
| 9 | 3 | 0.189 | 0.76 (0.23) | 462 (372) | 11968 (8727) | 481 (403) | 3 (72%) | Scientific reports (11%) |
| 9 | 4 | 0.169 | 0.68 (0.22) | 421 (354) | 3846 (2611) | 407 (345) | 4 (63%), 3 (14%) | Frontiers in psychology (11%) |
| 9 | 1 | 0.156 | 0.72 (0.21) | 370 (319) | 7864 (5237) | 368 (304) | 1 (65%), 4 (12%) | Frontiers in robotics and AI (7%) |
| 9 | 5 | 0.126 | 0.60 (0.19) | 299 (260) | 7365 (5114) | 380 (302) | 5 (44%), 3 (21%), 4 (14%) | Frontiers in psychology (10%) |
| 9 | 2 | 0.110 | 0.78 (0.19) | 259 (206) | 11335 (7280) | 254 (195) | 2 (73%) | Frontiers in psychology (17%) |
| 9 | 0 | 0.090 | 0.62 (0.17) | 238 (180) | 16051 (10027) | 348 (245) | 0 (57%), 1 (15%), 3 (12%) | Scientific reports (11%) |
| 9 | 8 | 0.065 | 0.52 (0.15) | 155 (131) | 13091 (8584) | 248 (196) | 0 (25%), 5 (20%), 2 (19%) | Journal of medical Internet research (8%) |
| 9 | 7 | 0.054 | 0.47 (0.14) | 133 (108) | 12009 (7537) | 203 (152) | 4 (32%), 2 (25%), 1 (12%) | Frontiers in psychology (21%) |
| 9 | 6 | 0.040 | 0.44 (0.13) | 96 (77) | 13151 (8566) | 148 (107) | 5 (47%), 3 (19%), 4 (13%) | Scientific reports (18%) |

## K 4 (r* 0.3) — seed 2 of hold-out group 1

### K 4 · community 3 — size 0.359, reproducibility 0.89 (chance 0.41)

Leading journals: Scientific reports 9%; Frontiers in psychology 6%; Sensors 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11911012 | Beyond rating scales: With targeted evaluation, large language models are poised for psychological assessment | Psychiatry research | 0.97 |
| PMC12145134 | Leveraging Context for Perceptual Prediction Using Word Embeddings | Cognitive science | 1.00 |
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 1.00 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC11188778 | Leveraging ChatGPT to optimize depression intervention through explainable deep learning | Frontiers in psychiatry | 0.94 |

Characteristic child hyperedges: use/P/en (0.79); bert/C/focal (1.00); bert/C/focal model/C/en (0.93); train/P/en (0.56); fine_tune/P/en (0.59); transformer_model/C/focal (0.80); employ/P/en (0.53); roberta/C/focal (0.83); propose/P/en (0.52); extract/P/en (0.65); language_model/C/focal pre_trained/M/en (0.93); distilbert/C/focal (0.88)

### K 4 · community 1 — size 0.255, reproducibility 0.81 (chance 0.34)

Leading journals: Frontiers in robotics and AI 8%; Journal of medical Internet research 6%; Frontiers in psychology 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.87 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.92 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.75 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 0.90 |

Characteristic child hyperedges: llm/C/focal (0.74); guide/P/en (0.63); power/P/en (0.71); future/M/en research/C/en (0.50); operate/P/en (0.63); robot/C/en (0.68); llm/C/focal use/C/en (0.50); based/M/en chatbot/C/en llm/C/focal (0.64); advance/P/en (0.58); deploy/P/en (0.69); gap/C/en (0.54); expand/P/en (0.51)

### K 4 · community 2 — size 0.222, reproducibility 0.82 (chance 0.32)

Leading journals: Frontiers in psychology 17%; Behavioral sciences 9%; PloS one 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 0.99 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.89 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.82 |

Characteristic child hyperedges: chatgpt/C/focal (0.56); participant/C/en (0.78); user/C/en (0.60); become/P/en (0.55); student/C/en (0.84); feel/P/en (0.92); people/C/en (0.85); perceive/P/en (0.74); individual/C/en (0.69); write/P/en (0.70); rate/P/en (0.67); chatgpt/C/focal response/C/en (0.93)

### K 4 · community 0 — size 0.163, reproducibility 0.76 (chance 0.29)

Leading journals: Scientific reports 12%; Frontiers in psychology 6%; PloS one 3%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 0.88 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 0.92 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 0.75 |

Characteristic child hyperedges: gpt_4o/C/focal (0.54); test/P/en (0.53); yield/P/en (0.61); gpt_3/C/focal (0.66); llm/C/focal performance/C/en (0.60); estimate/P/en (0.79); performance/C/en (0.62); llama_3/C/focal (0.86); gpt/C/focal model/C/en (0.63); range/P/en (0.60); high/C/en (0.68); calculate/P/en (0.59)

## K 6 (r* 0.3) — seed 3 of hold-out group 1

### K 6 · community 3 — size 0.233, reproducibility 0.80 (chance 0.28); origin K 4 community 3 (85%)

Leading journals: Scientific reports 9%; Sensors 7%; Frontiers in psychology 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11911012 | Beyond rating scales: With targeted evaluation, large language models are poised for psychological assessment | Psychiatry research | 1.00 |
| PMC12860732 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection | iScience | 1.00 |
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 1.00 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC12913122 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations | Frontiers in big data | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC12417593 | Enhancing TextGCN for depression detection on social media with emotion representation | Frontiers in psychology | 1.00 |

Characteristic child hyperedges: use/P/en (0.50); bert/C/focal (0.53); bert/C/focal model/C/en (0.84); transformer_model/C/focal (0.73); fine_tune/P/en (0.51); roberta/C/focal (0.75); extract/P/en (0.58); language_model/C/focal pre_trained/M/en (0.88); distilbert/C/focal (0.87); bert/C/focal model/C/en pre_trained/M/en (0.98); bert/C/focal embedding/C/en (0.93); embedding/C/en (0.79)

### K 6 · community 4 — size 0.205, reproducibility 0.68 (chance 0.26); origin K 4 community 3 (35%), K 4 community 1 (28%), K 4 community 0 (21%)

Leading journals: Frontiers in psychology 8%; Journal of medical Internet research 5%; Scientific reports 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 1.00 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 0.89 |
| PMC10615993 | Divergent semantic integration (DSI): Extracting creativity from narratives with distributional semantic modeling | Behavior research methods | 1.00 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.80 |
| PMC12145134 | Leveraging Context for Perceptual Prediction Using Word Embeddings | Cognitive science | 0.89 |
| PMC10932590 | (title not in the OpenAlex cache) | Open mind : discoveries in cognitive science | 1.00 |

Characteristic child hyperedges: be/P/en (0.81); gpt_2/C/focal (0.52); frequency/C/en llm/C/focal word/C/en (1.00); surprisal/C/en (0.50); cai/C/en enhanced/M/en llm/C/focal (0.96); avhubert/C/focal (1.00); bertagent/C/focal (1.00); melbert/C/focal (1.00); view/C/en (0.65); bert/C/focal context_free/M/en embedding/C/en (0.96); corpus/C/en llm/C/focal (0.55); jiang/C/en (0.78)

### K 6 · community 1 — size 0.172, reproducibility 0.71 (chance 0.24); origin K 4 community 1 (74%), K 4 community 2 (10%)

Leading journals: Frontiers in psychology 7%; JMIR formative research 6%; Journal of medical Internet research 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC13365878 | AI Chatbot Suicide Risk Detection and Response: Human Validation Study of the Open-Source VERA-MH Safety Evaluation | JMIR AI | 1.00 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC12594504 | (title not in the OpenAlex cache) | JMIR mental health | 1.00 |
| PMC12568598 | Situational perception in distracted driving: an agentic multi-modal LLM framework | Frontiers in artificial intelligence | 1.00 |
| PMC13504747 | Artificial intelligence in traumatic stress treatment: The TRUST framework for ethical development, clinical applications, and research advancement | Journal of traumatic stress | 1.00 |
| PMC13069367 | Clinical Summaries of Social Media Timelines for Mental Health Monitoring: Human Versus Large Language Model Comparative Evaluation Study | JMIR formative research | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.72); guide/P/en (0.52); power/P/en (0.53); operate/P/en (0.53); evolve/P/en (0.59); robot/C/en (0.54); face/P/en (0.52); promise/C/en (0.59); ground/P/en (0.71); revolutionize/P/en (0.70); bridge/P/en (0.68); can/M/en support/P/en (0.55)

### K 6 · community 2 — size 0.153, reproducibility 0.78 (chance 0.23); origin K 4 community 2 (81%)

Leading journals: Frontiers in psychology 19%; Behavioral sciences 9%; PloS one 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.97 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 1.00 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.82 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.56); participant/C/en (0.57); student/C/en (0.85); feel/P/en (0.89); individual/C/en (0.67); people/C/en (0.76); perceive/P/en (0.63); seek/P/en (0.60); interact/P/en (0.61); chatgpt/C/focal response/C/en (0.83); engage/P/en (0.59); receive/P/en (0.54)

### K 6 · community 0 — size 0.122, reproducibility 0.70 (chance 0.21); origin K 4 community 0 (48%), K 4 community 1 (24%), K 4 community 3 (20%)

Leading journals: Scientific reports 9%; Frontiers in digital health 5%; Sensors 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.87 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 0.96 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.98 |
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 0.66 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 1.00 |

Characteristic child hyperedges: llama_3/C/focal (0.73); fine_tuning/C/en (0.60); based/M/en ca/C/en llm/C/focal (0.91); fine_tuned/M/en llm/C/focal (0.62); gpt_3_5_turbo/C/focal (0.51); accuracy/C/en high/M/en (0.50); engineering/C/en prompt/M/en (0.76); showcase/P/en (0.62); performance/C/en superior/M/en (0.53); approach/C/en based/M/en llm/C/focal (0.76); deepseek_r1/C/focal (0.76); cockpit_llama/C/focal (1.00)

### K 6 · community 5 — size 0.115, reproducibility 0.67 (chance 0.20); origin K 4 community 3 (35%), K 4 community 0 (33%), K 4 community 2 (19%)

Leading journals: Scientific reports 13%; Frontiers in psychology 9%; Frontiers in robotics and AI 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 1.00 |

Characteristic child hyperedges: gpt_4/C/focal (0.79); gpt/C/focal (0.50); gpt_3/C/focal (0.65); score/P/en (0.55); calculate/P/en (0.52); estimate/P/en (0.53); correlate/P/en (0.86); display/P/en (0.58); gemini/C/focal (0.69); be/M/en find/P/en (0.50); high/C/en (0.51); claude/C/focal (0.67)

## K 9 (r* 0.6) — seed 3 of hold-out group 1

### K 9 · community 3 — size 0.189, reproducibility 0.76 (chance 0.23); origin K 6 community 3 (72%)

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

### K 9 · community 4 — size 0.169, reproducibility 0.68 (chance 0.22); origin K 6 community 4 (63%), K 6 community 3 (14%)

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

### K 9 · community 1 — size 0.156, reproducibility 0.72 (chance 0.21); origin K 6 community 1 (65%), K 6 community 4 (12%)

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

### K 9 · community 5 — size 0.126, reproducibility 0.60 (chance 0.19); origin K 6 community 5 (44%), K 6 community 3 (21%), K 6 community 4 (14%)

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

### K 9 · community 2 — size 0.110, reproducibility 0.78 (chance 0.19); origin K 6 community 2 (73%)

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

### K 9 · community 0 — size 0.090, reproducibility 0.62 (chance 0.17); origin K 6 community 0 (57%), K 6 community 1 (15%), K 6 community 3 (12%)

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

### K 9 · community 8 — size 0.065, reproducibility 0.52 (chance 0.15); origin K 6 community 0 (25%), K 6 community 5 (20%), K 6 community 2 (19%)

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

### K 9 · community 7 — size 0.054, reproducibility 0.47 (chance 0.14); origin K 6 community 4 (32%), K 6 community 2 (25%), K 6 community 1 (12%)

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

### K 9 · community 6 — size 0.040, reproducibility 0.44 (chance 0.13); origin K 6 community 5 (47%), K 6 community 3 (19%), K 6 community 4 (13%)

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
