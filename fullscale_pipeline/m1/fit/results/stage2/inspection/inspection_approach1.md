# Stage-2 inspection material — approach 1

**Purpose.** Choose K for this approach (K₁ for approach 1, K₂ for approach 2) among the candidates of the K protocol (existence flat inside the band; value and stability fall with K). Shown: K 5 (r* 0.3), K 8 (r* 0.45), K 13 (r* 0.3); binary journal matrix (J*).

**What is shown.** Hold-out group 1; of its 5 seeds the fit with the lowest final data loss. Communities in order of size. *Size* = mean article membership m_k (share of all article membership in the community). *Members* = entities with membership ≥ 0.3 (core ≥ 0.5 in brackets). *Reproducibility* = largest cosine between this community's article membership column and any community of each of the group's other 4 seeds, mean over the 4 (1 = found again exactly); *chance* = the same after shuffling the other seeds' articles (non-negative columns overlap by chance). *Origin* = where the community's article membership mass sits in the previous K's shown fit (communities with ≥ 10 %). *Leading journals* = share of the community's article membership mass per journal. Articles are ranked by the membership mass they carry in the community; *share* = their membership share in it. Child hyperedges: share ≥ 0.5 in the community, largest mass first. Authors and organisations appear as counts only.

## Overview

| K | Community | Size | Reproducibility (chance) | Member articles | Member child hyperedges | Member authors | Member organisations | Origin (previous K) | Leading journal |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 0.293 | 0.82 (0.33) | 695 (611) | 17109 (12850) | 2970 (2088) | 655 (575) | — | Scientific reports (8%) |
| 5 | 2 | 0.206 | 0.76 (0.27) | 468 (426) | 26940 (17137) | 1813 (1492) | 461 (378) | — | Frontiers in psychology (16%) |
| 5 | 1 | 0.188 | 0.75 (0.26) | 424 (382) | 22740 (13915) | 2158 (1684) | 425 (368) | — | Frontiers in robotics and AI (8%) |
| 5 | 4 | 0.169 | 0.69 (0.25) | 420 (363) | 16583 (10663) | 2151 (1810) | 470 (418) | — | Frontiers in psychology (7%) |
| 5 | 0 | 0.144 | 0.69 (0.24) | 376 (324) | 33953 (20714) | 3236 (2379) | 728 (579) | — | Scientific reports (14%) |
| 8 | 3 | 0.187 | 0.65 (0.24) | 457 (366) | 13731 (10231) | 1846 (1234) | 403 (354) | 3 (79%) | Scientific reports (11%) |
| 8 | 1 | 0.151 | 0.67 (0.21) | 356 (313) | 10166 (6569) | 1852 (1398) | 352 (315) | 1 (67%), 2 (10%) | Frontiers in robotics and AI (9%) |
| 8 | 4 | 0.145 | 0.56 (0.20) | 348 (316) | 5475 (4218) | 1775 (1366) | 355 (307) | 4 (51%), 3 (18%), 2 (12%) | Frontiers in psychology (7%) |
| 8 | 0 | 0.139 | 0.58 (0.20) | 337 (299) | 17058 (10055) | 2265 (1691) | 519 (434) | 0 (44%), 1 (22%), 2 (14%) | Scientific reports (8%) |
| 8 | 2 | 0.122 | 0.73 (0.19) | 266 (234) | 16730 (10770) | 1063 (824) | 243 (208) | 2 (76%) | Frontiers in psychology (16%) |
| 8 | 5 | 0.114 | 0.55 (0.18) | 270 (237) | 12071 (7375) | 1688 (1305) | 365 (326) | 3 (38%), 4 (25%), 2 (14%) | Scientific reports (8%) |
| 8 | 7 | 0.078 | 0.51 (0.16) | 192 (168) | 14805 (9005) | 1054 (855) | 262 (218) | 2 (31%), 4 (22%), 3 (20%) | Frontiers in psychology (18%) |
| 8 | 6 | 0.064 | 0.49 (0.15) | 151 (127) | 11765 (7971) | 883 (728) | 221 (194) | 0 (32%), 3 (26%), 2 (19%) | Scientific reports (14%) |
| 13 | 3 | 0.147 | 0.59 (0.18) | 344 (299) | 3744 (2273) | 1642 (1241) | 327 (296) | 3 (51%), 5 (11%), 1 (10%) | Scientific reports (9%) |
| 13 | 4 | 0.145 | 0.66 (0.18) | 353 (315) | 2848 (1630) | 1512 (1105) | 280 (252) | 4 (52%), 3 (12%) | Frontiers in psychology (17%) |
| 13 | 1 | 0.118 | 0.68 (0.16) | 262 (248) | 4773 (3128) | 1530 (1178) | 294 (276) | 1 (64%) | Frontiers in robotics and AI (6%) |
| 13 | 5 | 0.083 | 0.55 (0.14) | 197 (182) | 8441 (5487) | 1031 (791) | 241 (218) | 5 (59%), 3 (11%) | Scientific reports (11%) |
| 13 | 2 | 0.075 | 0.74 (0.14) | 166 (147) | 8693 (5987) | 617 (484) | 164 (145) | 2 (76%) | Frontiers in psychology (18%) |
| 13 | 10 | 0.065 | 0.30 (0.13) | 154 (137) | 9481 (6318) | 1025 (767) | 165 (154) | 3 (39%), 0 (19%), 4 (10%) | Scientific reports (11%) |
| 13 | 0 | 0.062 | 0.28 (0.13) | 144 (131) | 9097 (5577) | 958 (712) | 220 (197) | 0 (51%), 1 (13%) | Journal of medical Internet research (7%) |
| 13 | 7 | 0.059 | 0.30 (0.12) | 129 (116) | 8828 (5855) | 864 (622) | 185 (166) | 7 (35%), 2 (23%), 0 (16%) | Frontiers in psychology (11%) |
| 13 | 11 | 0.056 | 0.25 (0.12) | 130 (115) | 9293 (6120) | 714 (511) | 185 (163) | 3 (31%), 0 (25%), 7 (12%) | Scientific reports (12%) |
| 13 | 8 | 0.055 | 0.35 (0.13) | 127 (115) | 9354 (6667) | 941 (731) | 267 (240) | 0 (27%), 6 (20%), 1 (14%) | Journal of medical Internet research (9%) |
| 13 | 12 | 0.048 | 0.36 (0.11) | 117 (106) | 9438 (6503) | 707 (534) | 127 (110) | 0 (29%), 2 (16%), 1 (15%) | Scientific reports (6%) |
| 13 | 9 | 0.046 | 0.47 (0.11) | 107 (102) | 9197 (6576) | 686 (557) | 150 (134) | 0 (21%), 6 (20%), 5 (17%) | Frontiers in psychology (12%) |
| 13 | 6 | 0.042 | 0.36 (0.11) | 96 (88) | 7569 (4944) | 595 (452) | 124 (102) | 3 (47%), 6 (20%), 7 (14%) | Scientific reports (14%) |

## K 5 (r* 0.3) — seed 4 of hold-out group 1

### K 5 · community 3 — size 0.293, reproducibility 0.82 (chance 0.33)

Leading journals: Scientific reports 8%; Frontiers in psychology 6%; Sensors 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC13257188 | Explainable Text-Based Depression and Suicide Risk Prediction from Social Media Using Deep Learning and Graph Neural Networks | Healthcare | 1.00 |
| PMC13155441 | Advancing minority stress detection with transformers: insights from the social media datasets | Social network analysis and mining | 1.00 |
| PMC12417593 | Enhancing TextGCN for depression detection on social media with emotion representation | Frontiers in psychology | 1.00 |
| PMC12190728 | Using transformers and Bi-LSTM with sentence embeddings for prediction of openness human personality trait | PeerJ. Computer science | 1.00 |
| PMC11527284 | Postgraduate psychological stress detection from social media using BERT-Fused model | PloS one | 1.00 |

Characteristic child hyperedges: use/P/en (0.70); bert/C/focal (0.98); bert/C/focal model/C/en (0.87); fine_tune/P/en (0.56); employ/P/en (0.52); transformer_model/C/focal (0.75); roberta/C/focal (0.82); extract/P/en (0.56); language_model/C/focal pre_trained/M/en (0.89); distilbert/C/focal (0.80); bert/C/focal model/C/en pre_trained/M/en (0.99); bert/C/focal embedding/C/en (0.91)

### K 5 · community 2 — size 0.206, reproducibility 0.76 (chance 0.27)

Leading journals: Frontiers in psychology 16%; Behavioral sciences 7%; PloS one 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.81 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.52); participant/C/en (0.66); user/C/en (0.54); feel/P/en (0.90); student/C/en (0.78); perceive/P/en (0.66); people/C/en (0.73); individual/C/en (0.60); rate/P/en (0.57); chatgpt/C/focal response/C/en (0.88); write/P/en (0.57); interact/P/en (0.62)

### K 5 · community 1 — size 0.188, reproducibility 0.75 (chance 0.26)

Leading journals: Frontiers in robotics and AI 8%; Frontiers in psychology 7%; Journal of medical Internet research 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.95 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 1.00 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 1.00 |
| PMC13365878 | AI Chatbot Suicide Risk Detection and Response: Human Validation Study of the Open-Source VERA-MH Safety Evaluation | JMIR AI | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.67); guide/P/en (0.63); power/P/en (0.69); review/C/en (0.50); operate/P/en (0.58); robot/C/en (0.67); advance/P/en (0.62); evolve/P/en (0.66); based/M/en chatbot/C/en llm/C/focal (0.62); face/P/en (0.62); deploy/P/en (0.64); essential/C/en (0.58)

### K 5 · community 4 — size 0.169, reproducibility 0.69 (chance 0.25)

Leading journals: Frontiers in psychology 7%; Scientific reports 6%; Open mind : discoveries in cognitive science 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.99 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 1.00 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |

Characteristic child hyperedges: be/P/en (0.70); gpt_4/C/focal (0.52); gpt_3/C/focal (0.87); human/C/en (0.51); fact/C/en (0.62); possible/C/en (0.57); gpt_2/C/focal (0.64); estimate/P/en (0.57); high/C/en (0.51); surprisal/C/en (1.00); correlate/P/en (0.73); quantify/P/en (0.55)

### K 5 · community 0 — size 0.144, reproducibility 0.69 (chance 0.24)

Leading journals: Scientific reports 14%; Frontiers in psychology 7%; Frontiers in psychiatry 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 1.00 |
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 0.94 |
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 0.76 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.90 |
| PMC12194149 | Scoring German Alternate Uses Items Applying Large Language Models | Journal of Intelligence | 0.95 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.88 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |

Characteristic child hyperedges: llama_3/C/focal (0.67); gpt_4o_mini/C/focal (0.80); accuracy/C/en high/M/en (0.70); fine_tuning/C/en (0.54); outperform/P/en significantly/M/en (0.55); surpass/P/en (0.52); gpt_3_5_turbo/C/focal (0.59); gpt_5_mini/C/focal (0.85); gpt_5/C/focal (0.52); depression/C/en (0.51); deepseek_r1/C/focal (0.84); span/P/en (0.51)

## K 8 (r* 0.45) — seed 3 of hold-out group 1

### K 8 · community 3 — size 0.187, reproducibility 0.65 (chance 0.24); origin K 5 community 3 (79%)

Leading journals: Scientific reports 11%; Sensors 9%; Frontiers in psychiatry 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC11188778 | Leveraging ChatGPT to optimize depression intervention through explainable deep learning | Frontiers in psychiatry | 0.96 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 0.99 |
| PMC13257188 | Explainable Text-Based Depression and Suicide Risk Prediction from Social Media Using Deep Learning and Graph Neural Networks | Healthcare | 1.00 |
| PMC12417593 | Enhancing TextGCN for depression detection on social media with emotion representation | Frontiers in psychology | 1.00 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | PloS one | 1.00 |

Characteristic child hyperedges: bert/C/focal (0.59); bert/C/focal model/C/en (0.72); transformer_model/C/focal (0.64); roberta/C/focal (0.70); language_model/C/focal pre_trained/M/en (0.87); bert/C/focal embedding/C/en (0.93); distilbert/C/focal (0.74); bert/C/focal model/C/en pre_trained/M/en (0.95); pretraine/P/en (0.73); embedding/C/en (0.70); comprise/P/en (0.64); pre_train/P/en (0.89)

### K 8 · community 1 — size 0.151, reproducibility 0.67 (chance 0.21); origin K 5 community 1 (67%), K 5 community 2 (10%)

Leading journals: Frontiers in robotics and AI 9%; Frontiers in psychology 8%; Frontiers in digital health 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC12568598 | Situational perception in distracted driving: an agentic multi-modal LLM framework | Frontiers in artificial intelligence | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 0.90 |
| PMC12149125 | From text to motion: grounding GPT-4 in a humanoid robot “Alter3” | Frontiers in robotics and AI | 1.00 |
| PMC13069367 | Clinical Summaries of Social Media Timelines for Mental Health Monitoring: Human Versus Large Language Model Comparative Evaluation Study | JMIR formative research | 1.00 |
| PMC13504747 | Artificial intelligence in traumatic stress treatment: The TRUST framework for ethical development, clinical applications, and research advancement | Journal of traumatic stress | 1.00 |
| PMC12990127 | Providers of relief in distress: RAG-based LLMs as situation and intent-aware assistants | Frontiers in artificial intelligence | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.80); power/P/en (0.62); face/P/en (0.63); robot/C/en (0.51); bridge/P/en (0.61); script/P/en (0.82); be/M/en power/P/en (0.73); promising/C/en (0.81); app/C/en (0.77); chunk/C/en (0.82); advancement/C/en llm/C/focal recent/M/en (0.51); pave/P/en (0.60)

### K 8 · community 4 — size 0.145, reproducibility 0.56 (chance 0.20); origin K 5 community 4 (51%), K 5 community 3 (18%), K 5 community 2 (12%)

Leading journals: Frontiers in psychology 7%; Journal of medical Internet research 7%; Scientific reports 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 0.97 |
| PMC12677872 | (title not in the OpenAlex cache) | Journal of medical Internet research | 1.00 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 1.00 |
| PMC12122315 | Simultaneous text and gesture generation for social robots with small language models | Frontiers in robotics and AI | 1.00 |
| PMC13009361 | Enhancing explainability and performance of the depression detection model on social media utilizing feature engineering and LLMs | Health information science and systems | 0.94 |
| PMC11826943 | Using Large Language Models to Detect and Understand Drug Discontinuation Events in Web-Based Forums: Development and Validation Study | Journal of medical Internet research | 0.93 |
| PMC12917083 | (title not in the OpenAlex cache) | Psychonomic bulletin & review | 1.00 |

Characteristic child hyperedges: be/P/en (0.78); relevant/C/en (0.68); gpt_5_mini/C/focal (0.54); avhubert/C/focal (1.00); bertagent/C/focal (1.00); palm_2/C/focal (0.52); automl/C/en palm_2/C/focal (0.93); degrade/P/en substantially/M/en (0.94); crowd/C/en gpt_5_mini/C/focal (0.98); sit/P/en (0.56); broaden/P/en (0.68); suffer/P/en (0.51)

### K 8 · community 0 — size 0.139, reproducibility 0.58 (chance 0.20); origin K 5 community 0 (44%), K 5 community 1 (22%), K 5 community 2 (14%)

Leading journals: Scientific reports 8%; Frontiers in psychology 6%; JMIR formative research 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC12686698 | A Scoping Review of Large Language Models in Personal Sleep Wellness | Mayo Clinic proceedings. Digital health | 1.00 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.99 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 1.00 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 1.00 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 1.00 |

Characteristic child hyperedges: based/M/en ca/C/en llm/C/focal (0.96); approach/C/en based/M/en llm/C/focal (0.55); deepseek_r1/C/focal (0.54); wang/C/en (0.75); gemma_3/C/focal (0.89); qwen/C/focal (0.65); inspire/P/en (0.69); benchmarke/P/en (0.50); gemma/C/focal (0.77); urdubert/C/focal (0.75); llm/C/focal naive/M/en (0.74); mistral/C/focal (0.79)

### K 8 · community 2 — size 0.122, reproducibility 0.73 (chance 0.19); origin K 5 community 2 (76%)

Leading journals: Frontiers in psychology 16%; Behavioral sciences 12%; JMIR mental health 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.94 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.93 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13559149 | Large Language Models as a New Tool for Therapists in Internet-Based Cognitive Behavioral Therapy: Blinded Clinician Rating Pilot Experiment | JMIR mental health | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.58); feel/P/en (0.84); people/C/en (0.62); individual/C/en (0.52); perceive/P/en (0.50); student/C/en (0.56); chatgpt/C/focal response/C/en (0.73); chatgpt/C/focal llm/C/focal (0.54); experience/P/en (0.56); health/C/en mental/M/en (0.60); talk/P/en (0.76); health/C/en mental/M/en support/C/en (0.92)

### K 8 · community 5 — size 0.114, reproducibility 0.55 (chance 0.18); origin K 5 community 3 (38%), K 5 community 4 (25%), K 5 community 2 (14%)

Leading journals: Scientific reports 8%; Frontiers in psychology 8%; Communications psychology 3%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 1.00 |
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 1.00 |
| PMC12194149 | Scoring German Alternate Uses Items Applying Large Language Models | Journal of Intelligence | 1.00 |
| PMC11399123 | Large language models predict human sensory judgments across six modalities | Scientific reports | 1.00 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 0.82 |

Characteristic child hyperedges: correlate/P/en (0.52); multimedia/C/en (0.54); human/M/en rater/C/en (0.65); overlap/P/en (0.76); gpt_4/C/focal response/C/en (0.63); judge/C/en llm/C/focal (0.63); human/M/en rating/C/en (0.55); color/C/en (0.67); gpt_4v/C/focal (0.62); rater/C/en (0.57); request/P/en (0.53); ci/C/en percent/C/en (0.82)

### K 8 · community 7 — size 0.078, reproducibility 0.51 (chance 0.16); origin K 5 community 2 (31%), K 5 community 4 (22%), K 5 community 3 (20%)

Leading journals: Frontiers in psychology 18%; PloS one 6%; Open mind : discoveries in cognitive science 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.99 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.69 |

Characteristic child hyperedges: generated/M/en llm/C/focal norm/C/en (1.00); cbs/C/en llm/C/focal (1.00); arise/P/en (0.67); surprisal/C/en (0.70); argue/P/en (0.51); frequency/C/en llm/C/focal word/C/en (1.00); fit/P/en (0.75); conclusion/C/en (0.51); cb/C/en llm/C/focal (0.95); cai/C/en enhanced/M/en llm/C/focal (0.95); assume/P/en (0.53); claim/P/en (0.65)

### K 8 · community 6 — size 0.064, reproducibility 0.49 (chance 0.15); origin K 5 community 0 (32%), K 5 community 3 (26%), K 5 community 2 (19%)

Leading journals: Scientific reports 14%; Frontiers in psychology 6%; Sensors 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 0.96 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |
| PMC12454144 | Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts | Nature human behaviour | 1.00 |
| PMC12383806 | Supervised Learning and Large Language Model Benchmarks on Mental Health Datasets: Cognitive Distortions and Suicidal Risks in Chinese Social Media | Bioengineering | 1.00 |
| PMC12133009 | Evaluating the capacity of large language models to interpret emotions in images | PloS one | 1.00 |
| PMC12712314 | DepGLM: Depression degree recognition on social media based on large language models | Digital health | 0.96 |

Characteristic child hyperedges: gpt_4/C/focal (0.57); gpt_3_5/C/focal (0.53); outperform/P/en significantly/M/en (0.54); accuracy/C/en percent/C/en (0.84); accuracy/C/en high/M/en (0.58); llama_2/C/focal (0.65); gpt_3_5/C/focal gpt_4/C/focal (0.60); gpt_4/C/focal performance/C/en (0.74); f1/C/en score/C/en (0.84); equal/P/en (0.52); high/M/en performance/C/en (0.65); cockpit_llama/C/focal (1.00)

## K 13 (r* 0.3) — seed 2 of hold-out group 1

### K 13 · community 3 — size 0.147, reproducibility 0.59 (chance 0.18); origin K 8 community 3 (51%), K 8 community 5 (11%), K 8 community 1 (10%)

Leading journals: Scientific reports 9%; Frontiers in psychiatry 7%; Journal of medical Internet research 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913122 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations | Frontiers in big data | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC13576147 | HMDF-Net: a transfer learning-based heterogeneous multimodal dynamic fusion network for depression detection among inmates in correctional facilities | Frontiers in psychiatry | 1.00 |
| PMC13263661 | Early Depression Detection in Social Media: Monitoring of Individual Nighttime Dynamics and Large Language Model Analysis | JMIR infodemiology | 1.00 |
| PMC12183517 | Identifying Yalom’s group therapeutic factors in anonymous mental health discussions on Reddit: a mixed-methods analysis using large language models, topic modeling and human supervision | Frontiers in psychiatry | 1.00 |
| PMC9836807 | (title not in the OpenAlex cache) | Computational intelligence and neuroscience | 1.00 |
| PMC12824020 | High-accuracy prediction of mental health scores from English BERT embeddings trained on LLM-generated synthetic self-reports: a synthetic-only method development study | Frontiers in digital health | 1.00 |
| PMC12310568 | Relationship between personality and sleep: a dual validation study combining empirical and big data-driven approaches | Frontiers in psychiatry | 1.00 |

Characteristic child hyperedges: use/P/en (0.60); bert/C/focal (0.65); bert/C/focal model/C/en (0.51); bertopic/C/en (0.87); sbert/C/focal (0.54); preprocesse/P/en (0.80); be/M/en tokenize/P/en (0.57); feature/C/en text/C/en (0.54); segment/P/en (0.53); 2%2e0/M/en socrates/C/en (1.00); modernbert/C/focal (1.00); bertweet/C/focal (0.55)

### K 13 · community 4 — size 0.145, reproducibility 0.66 (chance 0.18); origin K 8 community 4 (52%), K 8 community 3 (12%)

Leading journals: Frontiers in psychology 17%; Frontiers in digital health 5%; Journal of medical Internet research 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12917083 | (title not in the OpenAlex cache) | Psychonomic bulletin & review | 1.00 |
| PMC13381238 | A multimodal multi-agent LLM framework for identifying key drivers of sleep disorders | Frontiers in neurology | 0.99 |
| PMC11607554 | AI for Analyzing Mental Health Disorders Among Social Media Users: Quarter-Century Narrative Review of Progress and Challenges | Journal of medical Internet research | 0.97 |
| PMC10575561 | (title not in the OpenAlex cache) | Open mind : discoveries in cognitive science | 1.00 |
| PMC13183351 | (title not in the OpenAlex cache) | Open mind : discoveries in cognitive science | 1.00 |
| PMC11612388 | Approximating the semantic space: word embedding techniques in psychiatric speech analysis | Schizophrenia | 0.98 |
| PMC13410334 | Conversational AI in Cognitive and Social Training for People with Dementia: A Systematic Review | Healthcare | 1.00 |
| PMC13542163 | Generative AI emotion recognition from bodily gestures and vocal tone reveals modality-specific performance and positivity bias | Scientific reports | 1.00 |

Characteristic child hyperedges: be/P/en (0.74); point_out/P/en (0.59); avhubert/C/focal (1.00); bertagent/C/focal (1.00); strong/C/en (0.52); enact/P/en user/C/en (0.93); air/C/en glm_4/C/en (0.54); well_suited/C/en (0.80); absent/C/en (0.80); babyberta/C/focal (0.86); popular/C/en (0.75); artificial/M/en case/C/en chatgpt/C/focal emerge/P/en genai/C/en generative/M/en health/C/en intelligence/C/en mental/M/en programme/C/en psychological/M/en source/C/en support/C/en use/C/en (1.00)

### K 13 · community 1 — size 0.118, reproducibility 0.68 (chance 0.16); origin K 8 community 1 (64%)

Leading journals: Frontiers in robotics and AI 6%; Frontiers in psychology 6%; Internet interventions 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC12568598 | Situational perception in distracted driving: an agentic multi-modal LLM framework | Frontiers in artificial intelligence | 1.00 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 1.00 |
| PMC12349093 | Multimodal Sensing-Enabled Large Language Models for Automated Emotional Regulation: A Review of Current Technologies, Opportunities, and Challenges | Sensors | 1.00 |
| PMC13236030 | Opportunities and risks of large language models in digital interventions for substance use disorders | Current opinion in psychiatry | 1.00 |
| PMC12615300 | Internet-delivered cognitive behavioral therapy for insomnia: The future of insomnia treatment with large language models | Sleep medicine: X | 1.00 |
| PMC12541253 | Exploring multimodal collaborative storytelling with Pepper: a preliminary study with zero-shot LLMs | Frontiers in robotics and AI | 1.00 |
| PMC12838294 | A Selective RAG-Enhanced Hybrid ML-LLM Framework for Efficient and Explainable Fatigue Prediction Using Wearable Sensor Data | Bioengineering | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.81); bridge/P/en (0.54); nascent/M/en study/C/en (0.86); app/C/en (0.57); conversation/C/en diagnosis/C/en evidence_based/M/en potential/C/en psychiatric/M/en (0.87); capable/M/en foundation/C/en language_model/C/focal (0.74); latency/C/en (0.85); activate/P/en (0.93); safeguard/C/en (0.73); invoke/P/en (0.71); promise/P/en (0.78); premature/C/en (0.50)

### K 13 · community 5 — size 0.083, reproducibility 0.55 (chance 0.14); origin K 8 community 5 (59%), K 8 community 3 (11%)

Leading journals: Scientific reports 11%; Frontiers in psychology 9%; Behavior research methods 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 0.99 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.67 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |
| PMC13286014 | Large Language Models Estimate Fine‐Grained Human Color–Concept Associations | Cognitive science | 1.00 |
| PMC11399123 | Large language models predict human sensory judgments across six modalities | Scientific reports | 1.00 |
| PMC11870376 | Comparing the performance of a large language model and naive human interviewers in interviewing children about a witnessed mock-event | PloS one | 0.84 |

Characteristic child hyperedges: gpt_4/C/focal (0.51); gpt_3/C/focal (0.52); gpt/C/focal model/C/en (0.53); score/P/en (0.52); correlate/P/en (0.70); generated/M/en llm/C/focal norm/C/en (1.00); elicit/P/en (0.56); color/C/en (0.92); llama_2/C/focal (0.54); human/M/en rating/C/en (0.63); gpt_4v/C/focal (0.76); formulate/P/en (0.70)

### K 13 · community 2 — size 0.075, reproducibility 0.74 (chance 0.14); origin K 8 community 2 (76%)

Leading journals: Frontiers in psychology 18%; Behavioral sciences 9%; JMIR mental health 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 0.85 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | Frontiers in psychology | 1.00 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC10837442 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires | Scientific reports | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.52); participant/C/en (0.63); feel/P/en (0.88); people/C/en (0.74); chatgpt/C/focal response/C/en (0.87); write/P/en (0.56); perceive/P/en (0.53); individual/C/en (0.52); receive/P/en (0.54); say/P/en (0.76); ability/C/en chatgpt/C/focal (0.76); experience/P/en (0.54)

### K 13 · community 10 — size 0.065, reproducibility 0.30 (chance 0.13); origin K 8 community 3 (39%), K 8 community 0 (19%), K 8 community 4 (10%)

Leading journals: Scientific reports 11%; Sensors 6%; Frontiers in psychiatry 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.24 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |
| PMC12712314 | DepGLM: Depression degree recognition on social media based on large language models | Digital health | 0.99 |
| PMC12998858 | Development, system design, safety, and performance metrics of a conversational agent for reducing depressive and anxious symptoms based on a large language model: The MHAI study | PloS one | 0.99 |
| PMC13229841 | Detection of Self-Harm in Electronic Mental Health Records Using Privacy-Preserving Local Language Models: Methodological Study | JMIR mental health | 1.00 |
| PMC13194370 | Language-based personality assessment from life narratives: a focus on model interpretability and efficiency | Frontiers in artificial intelligence | 1.00 |
| PMC12672715 | Identifying psychiatric manifestations in outpatients with depression and anxiety: a large language model-based approach | Npj mental health research | 0.91 |
| PMC12953147 | PsychAdapter: adapting LLMs to reflect traits, personality, and mental health | NPJ artificial intelligence | 1.00 |

Characteristic child hyperedges: hide/P/en (0.60); cockpit_llama/C/focal (1.00); urdubert/C/focal (1.00); optimize/P/en robustly/M/en (0.85); set/C/en test/C/en (0.56); inspire/P/en (0.57); twhin_bert/C/focal (1.00); underperform/P/en (0.54); melbert/C/focal (1.00); enrich/P/en (0.59); gemma_3/C/focal (0.71); incur/P/en (0.69)

### K 13 · community 0 — size 0.062, reproducibility 0.28 (chance 0.13); origin K 8 community 0 (51%), K 8 community 1 (13%)

Leading journals: Journal of medical Internet research 7%; PloS one 7%; Scientific reports 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 1.00 |
| PMC11086867 | An appraisal-based chain-of-emotion architecture for affective language model game agents | PloS one | 1.00 |
| PMC12533096 | Exploring biases related to the use of large language models in a multilingual depression corpus | Scientific reports | 0.98 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 1.00 |
| PMC11544339 | Aligning Large Language Models for Enhancing Psychiatric Interviews Through Symptom Delineation and Summarization: Pilot Study | JMIR formative research | 1.00 |
| PMC12317552 | Evaluating Generative Pretrained Transformer (GPT) models for suicide risk assessment in synthetic patient journal entries | BMC psychiatry | 1.00 |

Characteristic child hyperedges: based/M/en ca/C/en llm/C/focal (1.00); mentallama/C/focal (0.79); chatbots/C/en llm/C/focal (0.99); host/P/en (0.70); deploy/P/en locally/M/en (0.88); explore/P/en should/M/en (0.51); proof_of_concept/C/en (0.81); screen/P/en (0.51); push/P/en (0.74); llama_2/C/focal mentallama/C/focal (0.96); mistral/C/focal (0.67); rq1/C/en (0.51)

### K 13 · community 7 — size 0.059, reproducibility 0.30 (chance 0.12); origin K 8 community 7 (35%), K 8 community 2 (23%), K 8 community 0 (16%)

Leading journals: Frontiers in psychology 11%; Behavioral sciences 8%; Journal of medical Internet research 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.37 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.98 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 0.99 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.93 |
| PMC13559149 | Large Language Models as a New Tool for Therapists in Internet-Based Cognitive Behavioral Therapy: Blinded Clinician Rating Pilot Experiment | JMIR mental health | 1.00 |

Characteristic child hyperedges: claim/P/en (0.62); shift/P/en (0.57); chatgpt/C/focal release/C/en (0.62); risk/P/en (0.69); view/C/en (0.61); conscious/C/en (0.65); health/C/en llm/C/focal mental/M/en user/C/en (0.58); underpin/P/en (0.58); communicate/P/en (0.63); self_reports/C/en (0.74); consideration/C/en ethical/M/en (0.74); chatgpt/C/focal prediction/C/en (0.69)

### K 13 · community 11 — size 0.056, reproducibility 0.25 (chance 0.12); origin K 8 community 3 (31%), K 8 community 0 (25%), K 8 community 7 (12%)

Leading journals: Scientific reports 12%; Sensors 8%; Frontiers in artificial intelligence 8%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 1.00 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.75 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 1.00 |
| PMC11680777 | Finding deceivers in social context with large language models and how to find them: the case of the Mafia game | Scientific reports | 1.00 |

Characteristic child hyperedges: accuracy/C/en percent/C/en (0.69); albert/C/focal (0.53); cai/C/en enhanced/M/en llm/C/focal (1.00); depression/C/en detection/C/en (0.74); interaction/C/en llm/C/focal (0.53); challenge/P/en (0.64); mechanism/C/en self_attention/C/en (0.76); tom/C/en (0.67); ensembert/C/focal (1.00); discover/P/en (0.65); execute/P/en (0.65); evidence/P/en (0.62)

### K 13 · community 8 — size 0.055, reproducibility 0.35 (chance 0.13); origin K 8 community 0 (27%), K 8 community 6 (20%), K 8 community 1 (14%)

Leading journals: Journal of medical Internet research 9%; BMC psychology 8%; JMIR mental health 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.39 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.97 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 0.97 |
| PMC12686698 | A Scoping Review of Large Language Models in Personal Sleep Wellness | Mayo Clinic proceedings. Digital health | 0.97 |
| PMC12133009 | Evaluating the capacity of large language models to interpret emotions in images | PloS one | 0.95 |
| PMC12149125 | From text to motion: grounding GPT-4 in a humanoid robot “Alter3” | Frontiers in robotics and AI | 0.89 |
| PMC12677872 | (title not in the OpenAlex cache) | Journal of medical Internet research | 0.97 |
| PMC12487504 | Evaluating motivational interview quality using large language models and hidden Markov models | BMC psychiatry | 0.90 |

Characteristic child hyperedges: cbs/C/en llm/C/focal (1.00); cb/C/en llm/C/focal (0.89); health/C/en mental/M/en professional/C/en (0.84); engineering/C/en prompt/M/en (0.62); ideation/C/en suicidal/M/en (0.81); underestimate/P/en (0.76); risk/C/en suicide/C/en (0.69); advancement/C/en llm/C/focal recent/M/en (0.60); bing/C/en gpt_4/C/focal (0.95); application/C/en health/C/en llm/C/focal mental/M/en (0.87); scope/P/en (0.53); language/C/en natural/M/en processing/C/en (0.66)

### K 13 · community 12 — size 0.048, reproducibility 0.36 (chance 0.11); origin K 8 community 0 (29%), K 8 community 2 (16%), K 8 community 1 (15%)

Leading journals: Scientific reports 6%; JMIR formative research 6%; Frontiers in robotics and AI 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 1.00 |
| PMC13359307 | Inferring Personality From Social Media Activity Using Large Language Models: Cross‐Model Agreement, Temporal Stability, and Convergent Validity With Self‐Reports | Journal of personality | 1.00 |
| PMC13062796 | Human–AI co-research on design and evaluation of Embodied Conversational Agent in rehabilitation contexts | Frontiers in robotics and AI | 1.00 |

Characteristic child hyperedges: judge/C/en llm/C/focal (0.85); frequency/C/en llm/C/focal word/C/en (1.00); llm/C/focal naive/M/en (1.00); fit/P/en (0.58); judge/C/en (0.67); chunk/C/en (0.80); stratify/P/en (0.80); evaluator/C/en llm/C/focal (0.80); corpus/C/en llm/C/focal (0.63); lloomi/C/en (0.97); first/M/en step/C/en (0.65); gemini_1_5_pro/C/focal (0.58)

### K 13 · community 9 — size 0.046, reproducibility 0.47 (chance 0.11); origin K 8 community 0 (21%), K 8 community 6 (20%), K 8 community 5 (17%)

Leading journals: Frontiers in psychology 12%; Scientific reports 11%; NPJ digital medicine 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 0.70 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC12427617 | Leveraging Large Language Models to Estimate Clinically Relevant Psychological Constructs in Psychotherapy Transcripts | Computational psychiatry | 1.00 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 1.00 |
| PMC11822111 | AI can outperform humans in predicting correlations between personality items | Communications psychology | 1.00 |
| PMC13631235 | (title not in the OpenAlex cache) | NPJ digital medicine | 1.00 |
| PMC10898781 | Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners | Open mind : discoveries in cognitive science | 1.00 |
| PMC13509560 | Can Large Language Models Support University Counseling? Evidence from Perceived Counseling Alliance, Disclosure Willingness, and Risk Recognition | Behavioral sciences | 0.87 |

Characteristic child hyperedges: gpt_5_mini/C/focal (0.79); palm_2/C/focal (0.90); benchmark/P/en (0.77); ci/C/en percent/C/en (0.74); effect/C/en size/C/en (0.65); automl/C/en palm_2/C/focal (1.00); few_shot/M/en learning/C/en (0.70); favor/P/en (0.55); crowd/C/en gpt_5_mini/C/focal (1.00); claude_opus_3/C/focal (0.74); chatgpt/C/focal condition/C/en open/M/en (0.97); bar/C/en chart/C/en (0.78)

### K 13 · community 6 — size 0.042, reproducibility 0.36 (chance 0.11); origin K 8 community 3 (47%), K 8 community 6 (20%), K 8 community 7 (14%)

Leading journals: Scientific reports 14%; Frontiers in psychology 8%; PloS one 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12454144 | Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts | Nature human behaviour | 1.00 |
| PMC11554496 | Does ChatGPT have a typical or atypical theory of mind? | Frontiers in psychology | 0.95 |
| PMC12141452 | A paper-and-pencil questionnaire outperforms GPT for measuring cognitive vulnerability to depression and predicting depressive symptoms | Scientific reports | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC11678044 | GenAI Creativity in Narrative Tasks: Exploring New Forms of Creativity | Journal of Intelligence | 0.67 |
| PMC10615993 | Divergent semantic integration (DSI): Extracting creativity from narratives with distributional semantic modeling | Behavior research methods | 1.00 |

Characteristic child hyperedges: good/M/en performance/C/en (0.55); f1/C/en score/C/en (0.76); solve/P/en (0.53); fusion_convbert/C/focal (0.94); clinicalbert/C/focal (0.83); svm/C/en (0.96); good/M/en result/C/en (0.52); comment/C/en (0.73); precision/C/en (0.51); track/P/en (0.55); stand/P/en (0.52); high/M/en precision/C/en (0.72)
