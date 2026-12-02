# Stage-2 inspection material — approach 1

**Purpose.** Choose K for this approach (K₁ for approach 1, K₂ for approach 2) among the candidates of the K protocol (existence flat inside the band; value and stability fall with K). Shown: K 4 (r* 0.3), K 6 (r* 0.3); binary journal matrix (J*).

**What is shown.** Hold-out group 1; of its 5 seeds the fit with the lowest final data loss. Communities in order of size. *Size* = mean article membership m_k (share of all article membership in the community). *Members* = entities with membership ≥ 0.3 (core ≥ 0.5 in brackets). *Reproducibility* = largest cosine between this community's article membership column and any community of each of the group's other 4 seeds, mean over the 4 (1 = found again exactly); *chance* = the same after shuffling the other seeds' articles (non-negative columns overlap by chance). *Origin* = where the community's article membership mass sits in the previous K's shown fit (communities with ≥ 10 %). *Leading journals* = share of the community's article membership mass per journal. Articles are ranked by the membership mass they carry in the community; *share* = their membership share in it. Child hyperedges: share ≥ 0.5 in the community, largest mass first. Authors and organisations appear as counts only.

## Overview

| K | Community | Size | Reproducibility (chance) | Member articles | Member child hyperedges | Member authors | Member organisations | Origin (previous K) | Leading journal |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 0.337 | 0.87 (0.38) | 804 (717) | 20664 (15469) | 3426 (2571) | 729 (656) | — | Scientific reports (9%) |
| 4 | 2 | 0.238 | 0.80 (0.32) | 533 (497) | 32438 (20285) | 2310 (1895) | 536 (478) | — | Frontiers in psychology (16%) |
| 4 | 1 | 0.225 | 0.79 (0.31) | 508 (463) | 28192 (17516) | 2733 (2223) | 535 (480) | — | Journal of medical Internet research (7%) |
| 4 | 0 | 0.200 | 0.75 (0.31) | 526 (435) | 39367 (26191) | 3796 (3097) | 948 (812) | — | Scientific reports (10%) |
| 6 | 3 | 0.216 | 0.81 (0.26) | 519 (430) | 16346 (12601) | 2327 (1565) | 444 (369) | 3 (83%) | Scientific reports (11%) |
| 6 | 2 | 0.175 | 0.77 (0.23) | 394 (354) | 21994 (14129) | 1424 (1139) | 346 (289) | 2 (80%) | Frontiers in psychology (17%) |
| 6 | 4 | 0.168 | 0.64 (0.22) | 406 (359) | 10035 (7085) | 1769 (1410) | 402 (363) | 0 (29%), 3 (27%), 1 (25%) | Frontiers in psychology (10%) |
| 6 | 1 | 0.160 | 0.70 (0.22) | 363 (334) | 17056 (10218) | 2023 (1565) | 399 (336) | 1 (73%), 3 (11%) | Journal of medical Internet research (6%) |
| 6 | 0 | 0.147 | 0.68 (0.22) | 373 (329) | 26264 (15453) | 2992 (2144) | 661 (539) | 0 (51%), 1 (20%), 3 (18%) | Scientific reports (11%) |
| 6 | 5 | 0.134 | 0.68 (0.20) | 316 (284) | 21071 (13709) | 1892 (1538) | 481 (436) | 3 (44%), 0 (27%), 2 (19%) | Scientific reports (10%) |

## K 4 (r* 0.3) — seed 3 of hold-out group 1

### K 4 · community 3 — size 0.337, reproducibility 0.87 (chance 0.38)

Leading journals: Scientific reports 9%; Frontiers in psychology 7%; Sensors 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC13257188 | Explainable Text-Based Depression and Suicide Risk Prediction from Social Media Using Deep Learning and Graph Neural Networks | Healthcare | 1.00 |
| PMC13155441 | Advancing minority stress detection with transformers: insights from the social media datasets | Social network analysis and mining | 1.00 |
| PMC11188778 | Leveraging ChatGPT to optimize depression intervention through explainable deep learning | Frontiers in psychiatry | 0.93 |
| PMC12417593 | Enhancing TextGCN for depression detection on social media with emotion representation | Frontiers in psychology | 1.00 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 0.99 |

Characteristic child hyperedges: use/P/en (0.81); bert/C/focal (1.00); bert/C/focal model/C/en (0.90); fine_tune/P/en (0.57); train/P/en (0.51); employ/P/en (0.53); transformer_model/C/focal (0.79); roberta/C/focal (0.85); extract/P/en (0.58); language_model/C/focal pre_trained/M/en (0.92); distilbert/C/focal (0.83); bert/C/focal embedding/C/en (1.00)

### K 4 · community 2 — size 0.238, reproducibility 0.80 (chance 0.32)

Leading journals: Frontiers in psychology 16%; Behavioral sciences 8%; JMIR mental health 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 1.00 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.51); participant/C/en (0.77); user/C/en (0.60); report/P/en (0.52); become/P/en (0.60); student/C/en (0.87); feel/P/en (0.92); people/C/en (0.85); question/C/en (0.54); perceive/P/en (0.72); write/P/en (0.71); individual/C/en (0.65)

### K 4 · community 1 — size 0.225, reproducibility 0.79 (chance 0.31)

Leading journals: Journal of medical Internet research 7%; Frontiers in psychology 7%; Frontiers in robotics and AI 7%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.96 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 1.00 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 0.95 |
| PMC13062796 | Human–AI co-research on design and evaluation of Embodied Conversational Agent in rehabilitation contexts | Frontiers in robotics and AI | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.71); guide/P/en (0.67); potential/C/en (0.51); power/P/en (0.69); review/C/en (0.54); face/P/en (0.79); advance/P/en (0.66); deploy/P/en (0.79); operate/P/en (0.52); robot/C/en (0.66); based/M/en chatbot/C/en llm/C/focal (0.65); llm/C/focal use/C/en (0.50)

### K 4 · community 0 — size 0.200, reproducibility 0.75 (chance 0.31)

Leading journals: Scientific reports 10%; Frontiers in psychology 5%; PloS one 3%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 1.00 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 1.00 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 0.80 |

Characteristic child hyperedges: gpt_4o/C/focal (0.62); test/P/en (0.51); gpt_3_5/C/focal (0.52); gpt_3/C/focal (0.75); yield/P/en (0.61); performance/C/en (0.60); llama_3/C/focal (0.83); estimate/P/en (0.73); llm/C/focal performance/C/en (0.52); calculate/P/en (0.61); range/P/en (0.60); llama/C/focal (0.79)

## K 6 (r* 0.3) — seed 2 of hold-out group 1

### K 6 · community 3 — size 0.216, reproducibility 0.81 (chance 0.26); origin K 4 community 3 (83%)

Leading journals: Scientific reports 11%; Sensors 8%; Journal of medical Internet research 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | Sensors | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC12913122 | Depression detection through dual-stream modeling with large language models: a fusion-based transfer learning framework integrating BERT and T5 representations | Frontiers in big data | 1.00 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | Scientific reports | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 1.00 |
| PMC13155441 | Advancing minority stress detection with transformers: insights from the social media datasets | Social network analysis and mining | 1.00 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | PloS one | 1.00 |

Characteristic child hyperedges: bert/C/focal (0.80); bert/C/focal model/C/en (0.87); fine_tune/P/en (0.55); transformer_model/C/focal (0.75); roberta/C/focal (0.82); extract/P/en (0.56); language_model/C/focal pre_trained/M/en (0.91); distilbert/C/focal (0.90); bert/C/focal model/C/en pre_trained/M/en (1.00); bert/C/focal embedding/C/en (0.93); pretraine/P/en (0.80); embedding/C/en (0.78)

### K 6 · community 2 — size 0.175, reproducibility 0.77 (chance 0.23); origin K 4 community 2 (80%)

Leading journals: Frontiers in psychology 17%; Behavioral sciences 7%; JMIR mental health 6%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.91 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.84 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | JMIR mental health | 0.81 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13559149 | Large Language Models as a New Tool for Therapists in Internet-Based Cognitive Behavioral Therapy: Blinded Clinician Rating Pilot Experiment | JMIR mental health | 1.00 |

Characteristic child hyperedges: chatgpt/C/focal (0.55); participant/C/en (0.55); user/C/en (0.55); feel/P/en (0.91); individual/C/en (0.65); perceive/P/en (0.61); people/C/en (0.69); student/C/en (0.63); seek/P/en (0.59); chatgpt/C/focal response/C/en (0.85); engage/P/en (0.58); receive/P/en (0.51)

### K 6 · community 4 — size 0.168, reproducibility 0.64 (chance 0.22); origin K 4 community 0 (29%), K 4 community 3 (27%), K 4 community 1 (25%)

Leading journals: Frontiers in psychology 10%; Journal of medical Internet research 4%; Open mind : discoveries in cognitive science 4%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 1.00 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC13667423 | (title not in the OpenAlex cache) | Sensors | 1.00 |
| PMC13619835 | (title not in the OpenAlex cache) | Frontiers in psychology | 1.00 |
| PMC12677872 | (title not in the OpenAlex cache) | Journal of medical Internet research | 1.00 |

Characteristic child hyperedges: be/P/en (0.81); gpt_2/C/focal (0.60); deepseek/C/focal (0.59); surprisal/C/en (0.85); precede/P/en (0.72); frequency/C/en llm/C/focal word/C/en (1.00); general/C/en (0.62); relevant/C/en (0.66); shift/P/en (0.57); avhubert/C/focal (1.00); bertagent/C/focal (1.00); fit/P/en (0.56)

### K 6 · community 1 — size 0.160, reproducibility 0.70 (chance 0.22); origin K 4 community 1 (73%), K 4 community 3 (11%)

Leading journals: Journal of medical Internet research 6%; Frontiers in psychology 6%; Frontiers in robotics and AI 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.93 |
| PMC12089884 | The Applications of Large Language Models in Mental Health: Scoping Review | Journal of medical Internet research | 1.00 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.85 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 1.00 |
| PMC12594504 | (title not in the OpenAlex cache) | JMIR mental health | 1.00 |
| PMC12672715 | Identifying psychiatric manifestations in outpatients with depression and anxiety: a large language model-based approach | Npj mental health research | 0.92 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 1.00 |

Characteristic child hyperedges: llm/C/focal (0.75); guide/P/en (0.56); power/P/en (0.61); operate/P/en (0.55); face/P/en (0.64); based/M/en ca/C/en llm/C/focal (1.00); deploy/P/en (0.54); possess/P/en (0.56); retrieve/P/en (0.52); critical/C/en (0.60); promise/C/en (0.62); revolutionize/P/en (0.70)

### K 6 · community 0 — size 0.147, reproducibility 0.68 (chance 0.22); origin K 4 community 0 (51%), K 4 community 1 (20%), K 4 community 3 (18%)

Leading journals: Scientific reports 11%; Frontiers in psychology 8%; JMIR formative research 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.96 |
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC13168697 | Collective and augmented intelligence outperform artificial intelligence on emotion recognition tests | Scientific reports | 0.96 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 0.88 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 0.96 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.98 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.83 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 1.00 |

Characteristic child hyperedges: llama_3/C/focal (0.66); summary/C/en (0.51); fine_tuning/C/en (0.52); fine_tuned/M/en llm/C/focal (0.61); gpt_3_5_turbo/C/focal (0.51); gpt_5_mini/C/focal (0.68); approach/C/en based/M/en llm/C/focal (0.79); cockpit_llama/C/focal (1.00); palm_2/C/focal (0.92); mentallama/C/focal (1.00); analysis/C/en our/M/en (0.51); benchmarke/P/en (0.73)

### K 6 · community 5 — size 0.134, reproducibility 0.68 (chance 0.20); origin K 4 community 3 (44%), K 4 community 0 (27%), K 4 community 2 (19%)

Leading journals: Scientific reports 10%; Frontiers in psychology 8%; Frontiers in robotics and AI 5%

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 1.00 |
| PMC12865673 | Large Language Model (LLM) and Human Performance in Child Investigative Interviewing Question Formulation Tasks | Behavioral sciences & the law | 1.00 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |

Characteristic child hyperedges: gpt_4/C/focal (0.86); gpt/C/focal (0.68); human/C/en (0.52); gpt_3_5/C/focal (0.51); gpt_3/C/focal (0.69); gpt/C/focal model/C/en (0.52); correlate/P/en (0.84); gemini/C/focal (0.67); human/C/en llm/C/focal (0.68); correlation/C/en (0.77); match/P/en (0.51); average/C/en (0.66)
