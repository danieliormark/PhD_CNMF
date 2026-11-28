# D1 text-check material (pre-registration §5 step 5)

**Purpose.** The D1 rule gives a default journal setting (J* = binary journal matrix in both approaches); you decide after reading the journal-shaped communities: are they about a journal (venue, house style, a broad mixed readership) or about a coherent set of ideas and people that happens to publish there?

**What is shown.** Hold-out group 1, seeds 1–5 of each setting. A community is *journal-shaped* if at least 25 % of its article membership mass comes from one journal, beyond 95 % of 999 shuffles of journal labels (the D1-M4 test, on the articles covered in that fit). For the first seed of each setting every journal-shaped community is listed with (i) the 10 articles with the largest membership share in it, (ii) the 10 articles of its journal with the largest share, (iii) the 15 child hyperedges with membership share ≥ 0.5 in it that carry most of its child mass (hyperedges mostly in this community, so generic words drop out). Articles are ranked by the membership mass they carry in the community, since many membership shares are 1.00. *Share* = membership share in that community (0–1). Titles: OpenAlex; journal names: NLM catalogue.

Source: `fit/results/stage1/d1_analysis.json`.

## Overview: journal-shaped communities per fit

| Approach | K | Setting | Per seed (seeds 1–5) | Journals involved (communities over the 5 seeds) |
|---|---|---|---|---|
| 1 | 5 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 5 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 5 | binary journals, semantic share 0.65 | 1 / 1 / 1 / 1 / 1 | Frontiers in psychology (5) |
| 1 | 5 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 8 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 8 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 8 | binary journals, semantic share 0.65 | 1 / 1 / 2 / 2 / 1 | Frontiers in psychology (5); Scientific reports (2) |
| 1 | 8 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 13 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 13 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 13 | binary journals, semantic share 0.65 | 3 / 2 / 3 / 5 / 3 | Scientific reports (5); Frontiers in psychology (5); PloS one (3); Behavioral sciences (2); Frontiers in psychiatry (1) |
| 1 | 13 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 20 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 1 | 20 | binary journal matrix | 2 / 0 / 1 / 1 / 1 | Frontiers in psychology (4); Scientific reports (1) |
| 1 | 20 | binary journals, semantic share 0.65 | 7 / 6 / 6 / 10 / 6 | Scientific reports (5); Frontiers in psychology (5); Behavioral sciences (4); PloS one (4); Frontiers in robotics and AI (3); Frontiers in psychiatry (3); BMC psychology (2); JMIR mental health (2); Open mind : discoveries in cognitive science (1); Journal of Intelligence (1); Behavior research methods (1); Journal of medical Internet research (1); Frontiers in artificial intelligence (1); Proceedings of the National Academy of Sciences of the United States of America (1); JMIR formative research (1) |
| 1 | 20 | idf-weighted journals | 1 / 0 / 0 / 0 / 1 | Scientific reports (1); Frontiers in psychology (1) |
| 2 | 5 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 5 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 5 | binary journals, semantic share 0.65 | 1 / 0 / 1 / 1 / 1 | Frontiers in psychology (4) |
| 2 | 5 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 8 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 8 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 8 | binary journals, semantic share 0.65 | 1 / 1 / 2 / 1 / 1 | Frontiers in psychology (5); Scientific reports (1) |
| 2 | 8 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 13 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 13 | binary journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 13 | binary journals, semantic share 0.65 | 2 / 1 / 1 / 0 / 2 | Frontiers in psychology (4); PloS one (1); Scientific reports (1) |
| 2 | 13 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 20 | no journal matrix | 0 / 0 / 0 / 0 / 0 | — |
| 2 | 20 | binary journal matrix | 0 / 0 / 1 / 0 / 1 | Frontiers in robotics and AI (1); Frontiers in psychology (1) |
| 2 | 20 | binary journals, semantic share 0.65 | 10 / 6 / 5 / 7 / 9 | Scientific reports (5); Frontiers in psychology (5); JMIR mental health (5); Behavioral sciences (4); Sensors (3); Frontiers in robotics and AI (3); Behavior research methods (2); Journal of Intelligence (2); PloS one (2); Frontiers in digital health (1); JMIR formative research (1); Frontiers in artificial intelligence (1); Journal of medical Internet research (1); Frontiers in psychiatry (1); BMC psychology (1) |
| 2 | 20 | idf-weighted journals | 0 / 0 / 0 / 0 / 0 | — |

## Approach 1, K 5, binary journals, semantic share 0.65 — seed 1: 1 journal-shaped communities

### Community 2: Frontiers in psychology — 32% of its article mass from this journal; community size 20.7% of all article membership; 93% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 1.00 |
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 1.00 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 1.00 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | 1.00 |
| PMC11554496 | Does ChatGPT have a typical or atypical theory of mind? | 1.00 |
| PMC13619835 | (title not in the OpenAlex cache) | 1.00 |
| PMC13139343 | Value systems of artificial intelligence and university students: theoretical dominance in large language models and religious priority in humans | 1.00 |
| PMC12239739 | Large language models prompt engineering as a method for embodied cognitive linguistic representation: a case study of political metaphors in Trump’s discourse | 0.95 |
| PMC10254409 | ChatGPT outperforms humans in emotional awareness evaluations | 1.00 |
| PMC10702579 | ChatGPT’s advice is perceived as better than that of professional advice columnists | 1.00 |
| PMC13493293 | Linguistic perspective-taking in verbal communication with LLMs: evidence of an egocentric bias | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 15279 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.52 | 0.0088 |
| participant/C/en | 0.65 | 0.0031 |
| user/C/en | 0.54 | 0.0021 |
| feel/P/en | 0.85 | 0.0011 |
| people/C/en | 0.75 | 0.0010 |
| perceive/P/en | 0.64 | 0.0010 |
| student/C/en | 0.69 | 0.0009 |
| rate/P/en | 0.58 | 0.0009 |
| interact/P/en | 0.64 | 0.0008 |
| chatgpt/C/focal response/C/en | 0.86 | 0.0008 |
| write/P/en | 0.56 | 0.0008 |
| individual/C/en | 0.54 | 0.0008 |
| seek/P/en | 0.55 | 0.0008 |
| receive/P/en | 0.55 | 0.0008 |
| express/P/en | 0.71 | 0.0007 |

## Approach 1, K 8, binary journals, semantic share 0.65 — seed 1: 1 journal-shaped communities

### Community 7: Frontiers in psychology — 29% of its article mass from this journal; community size 20.1% of all article membership; 88% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.99 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.88 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.94 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.77 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.94 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.97 |
| PMC13476434 | Real-world use of large language models for mental health in 2024 | NPJ digital medicine | 0.93 |
| PMC13117997 | Working Memory, Attention Control, and Vocabulary Retention in AI (ChatGPT)-Assisted Foreign Language Learning: A Structural Cognitive Modelling Approach | Journal of Intelligence | 0.93 |
| PMC11635025 | Language-specific representation of emotion-concept knowledge causally supports emotion inference | iScience | 0.96 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 0.99 |
| PMC11327060 | War, emotions, mental health, and artificial intelligence | 1.00 |
| PMC13560642 | Generative AI and cognitive load in education: a systematic review of WoS/SSCI-indexed studies through the lens of cognitive load theory | 1.00 |
| PMC13220169 | (title not in the OpenAlex cache) | 1.00 |
| PMC13473821 | Peirce's revenge on the Chinese Room | 0.51 |
| PMC13598090 | (title not in the OpenAlex cache) | 1.00 |
| PMC13645511 | (title not in the OpenAlex cache) | 1.00 |
| PMC8751545 | (title not in the OpenAlex cache) | 1.00 |
| PMC13588684 | A critical narrative synthesis of psychological correlates, measurement, and reported findings on conversational AI engagement and dependence-related constructs | 1.00 |
| PMC8511417 | Capturing the Trajectory of Psychological Status and Analyzing Online Public Reactions During the Coronavirus Disease 2019 Pandemic Through Weibo Posts in China | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 6372 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| raise/P/en | 0.53 | 0.0021 |
| health/C/en mental/M/en | 0.51 | 0.0011 |
| cbs/C/en llm/C/focal | 1.00 | 0.0010 |
| bring/P/en | 0.69 | 0.0009 |
| based/M/en ca/C/en llm/C/focal | 0.70 | 0.0008 |
| constitute/P/en | 0.73 | 0.0007 |
| health/C/en mental/M/en support/C/en | 0.61 | 0.0007 |
| cb/C/en llm/C/focal | 0.79 | 0.0006 |
| attract/P/en | 0.79 | 0.0006 |
| frequency/C/en llm/C/focal word/C/en | 0.83 | 0.0005 |
| cai/C/en enhanced/M/en llm/C/focal | 0.91 | 0.0005 |
| scope/P/en | 0.78 | 0.0005 |
| risk/P/en | 0.80 | 0.0005 |
| avhubert/C/focal | 0.96 | 0.0005 |
| concern/C/en ethical/M/en | 0.56 | 0.0004 |

## Approach 1, K 13, binary journals, semantic share 0.65 — seed 1: 3 journal-shaped communities

### Community 0: Scientific reports — 33% of its article mass from this journal; community size 10.2% of all article membership; 69% of the journal's 146 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.94 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.98 |
| PMC12303271 | Leveraging large language models for automated depression screening | PLOS digital health | 1.00 |
| PMC12433451 | The impact of fine-tuning LLMs on the quality of automated therapy assessed by digital patients | Npj mental health research | 1.00 |
| PMC12533096 | Exploring biases related to the use of large language models in a multilingual depression corpus | Scientific reports | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 0.82 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 0.85 |
| PMC12307350 | The cognitive impacts of large language model interactions on problem solving and decision making using EEG analysis | Frontiers in computational neuroscience | 1.00 |
| PMC13631235 | (title not in the OpenAlex cache) | NPJ digital medicine | 0.91 |
| PMC12589491 | Enhanced large language models for effective screening of depression and anxiety | Communications medicine | 0.99 |

Articles of Scientific reports carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | 0.98 |
| PMC12533096 | Exploring biases related to the use of large language models in a multilingual depression corpus | 1.00 |
| PMC13454280 | Large language model empowered explainable and interpretable mental health analysis | 0.99 |
| PMC12214774 | Exploring the potential of lightweight large language models for AI-based mental health counselling task: a novel comparative study | 0.99 |
| PMC11542080 | Enhancing intention prediction and interpretability in service robots with LLM and KG | 1.00 |
| PMC10739834 | Verbal lie detection using Large Language Models | 1.00 |
| PMC12982610 | Quantifying improvement of psychotic symptoms in clozapine-treated schizophrenia: clinical note analysis with large language models | 1.00 |
| PMC12764474 | Empowering emotional intelligence through deep learning techniques | 1.00 |
| PMC12343941 | Development and validation of large language model rating scales for automatically transcribed psychological therapy sessions | 0.81 |
| PMC12032126 | Trade-offs between machine learning and deep learning for mental illness detection on social media | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 7033 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| albert/C/focal | 0.81 | 0.0009 |
| depression/C/en detection/C/en | 0.81 | 0.0006 |
| harness/P/en | 0.53 | 0.0005 |
| utilise/P/en | 0.71 | 0.0005 |
| curate/P/en | 0.69 | 0.0004 |
| xlm_roberta/C/focal | 0.66 | 0.0004 |
| wang/C/en | 0.64 | 0.0004 |
| inherit/P/en | 0.68 | 0.0004 |
| datum/C/en medium/C/en social/M/en | 0.75 | 0.0004 |
| twhin_bert/C/focal | 0.92 | 0.0003 |
| deproberta/C/focal | 1.00 | 0.0003 |
| medium/C/en post/C/en social/M/en | 0.84 | 0.0003 |
| mentalbert/C/focal mentalroberta/C/focal | 0.93 | 0.0003 |
| approach/C/en novel/M/en | 0.67 | 0.0003 |
| medium/C/en social/M/en | 0.75 | 0.0003 |

### Community 2: Behavioral sciences — 27% of its article mass from this journal; community size 6.7% of all article membership; 74% of the journal's 61 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 0.93 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 0.92 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | Frontiers in psychology | 0.77 |
| PMC11678044 | GenAI Creativity in Narrative Tasks: Exploring New Forms of Creativity | Journal of Intelligence | 0.86 |
| PMC10837442 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires | Scientific reports | 0.87 |
| PMC12730108 | As Effective as You Perceive It: The Relationship Between ChatGPT’s Perceived Effectiveness and Mental Health Stigma | Behavioral sciences | 1.00 |
| PMC11221738 | How funny is ChatGPT? A comparison of human- and A.I.-produced jokes | PloS one | 0.87 |
| PMC11758403 | “Having providers who are trained and have empathy is life-saving”: Improving primary care communication through thematic analysis with ChatGPT and human expertise | PEC innovation | 1.00 |

Articles of Behavioral sciences carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12730108 | As Effective as You Perceive It: The Relationship Between ChatGPT’s Perceived Effectiveness and Mental Health Stigma | 1.00 |
| PMC13509224 | Enhancing Case Formulation Competence in Novice Counselors: A ChatGPT-Assisted Approach Using the 4P Model | 1.00 |
| PMC11505557 | Tech vs. Tradition: ChatGPT and Mindfulness in Enhancing Older Adults’ Emotional Health | 1.00 |
| PMC13509547 | Artificial Intelligence as a Personal Coach: A Narrative Review of Benefits and Risks in Educational and Health Contexts | 0.76 |
| PMC12382817 | Teens, Tech, and Talk: Adolescents’ Use of and Emotional Reactions to Snapchat’s My AI Chatbot | 1.00 |
| PMC13295698 | Human 2.0? AI and the Future of Well-Being, Connection, and Personal Growth: A Narrative Review | 0.99 |
| PMC12937711 | How Consistent Friendlike Conversation with AI Companions Influences Our Attitudes and Perceptions Toward AI: An Exploratory Experiment | 1.00 |
| PMC11939552 | AI as the Therapist: Student Insights on the Challenges of Using Generative AI for School Mental Health Frameworks | 1.00 |
| PMC13203814 | “I Don’t Trust AI”: A Generic Qualitative Analysis of College-Aged Mental Health Clients’ Perceptions of Artificial Intelligence Used in Mental Health Counseling | 1.00 |
| PMC10740653 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 5094 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.75 | 0.0319 |
| feel/P/en | 0.80 | 0.0025 |
| people/C/en | 0.53 | 0.0018 |
| chatgpt/C/focal response/C/en | 0.65 | 0.0016 |
| talk/P/en | 0.76 | 0.0013 |
| think/P/en | 0.76 | 0.0012 |
| ability/C/en chatgpt/C/focal | 0.64 | 0.0012 |
| say/P/en | 0.60 | 0.0012 |
| get/P/en | 0.55 | 0.0011 |
| prefer/P/en | 0.78 | 0.0009 |
| people/C/en young/M/en | 0.81 | 0.0008 |
| helpful/C/en | 0.63 | 0.0007 |
| answer/C/en chatgpt/C/focal | 0.75 | 0.0007 |
| day/C/en | 0.63 | 0.0007 |
| help/C/en | 0.84 | 0.0007 |

### Community 7: Frontiers in psychology — 67% of its article mass from this journal; community size 8.9% of all article membership; 94% of the journal's 183 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.50 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 0.95 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13476434 | Real-world use of large language models for mental health in 2024 | NPJ digital medicine | 0.97 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.93 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.95 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 0.96 |
| PMC13388895 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs | Frontiers in digital health | 0.91 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.82 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 1.00 |
| PMC13493293 | Linguistic perspective-taking in verbal communication with LLMs: evidence of an egocentric bias | 1.00 |
| PMC11341445 | A high-frequency sense list | 1.00 |
| PMC12954588 | Algorithmic anxiety: AI, work, and the evolving psychological contract in digital discourse | 1.00 |
| PMC11327060 | War, emotions, mental health, and artificial intelligence | 1.00 |
| PMC13201446 | Attribution of consciousness to non-human animals: insights from AI and multidimensional frameworks | 1.00 |
| PMC12283995 | The illusion of empathy: evaluating AI-generated outputs in moments that matter | 1.00 |
| PMC8984258 | Can Recurrent Neural Networks Validate Usage-Based Theories of Grammar Acquisition? | 1.00 |
| PMC13220169 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 4116 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| come/P/en | 0.73 | 0.0027 |
| bring/P/en | 0.67 | 0.0014 |
| shape/P/en | 0.52 | 0.0013 |
| arise/P/en | 0.67 | 0.0013 |
| cai/C/en enhanced/M/en llm/C/focal | 1.00 | 0.0010 |
| view/P/en | 0.71 | 0.0009 |
| attempt/P/en | 0.55 | 0.0008 |
| acquire/P/en | 0.57 | 0.0008 |
| ems/C/en | 0.86 | 0.0007 |
| risk/P/en | 0.76 | 0.0007 |
| initiate/P/en | 0.74 | 0.0007 |
| reshape/P/en | 0.81 | 0.0007 |
| communicate/P/en | 0.77 | 0.0006 |
| view/C/en | 0.75 | 0.0006 |
| anthropomorphize/P/en | 0.85 | 0.0006 |

## Approach 1, K 20, binary journal matrix — seed 1: 2 journal-shaped communities

### Community 14: Scientific reports — 25% of its article mass from this journal; community size 3.9% of all article membership; 17% of the journal's 146 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 0.97 |
| PMC11086867 | An appraisal-based chain-of-emotion architecture for affective language model game agents | PloS one | 0.85 |
| PMC12672715 | Identifying psychiatric manifestations in outpatients with depression and anxiety: a large language model-based approach | Npj mental health research | 0.99 |
| PMC13066113 | Ensemble of transformers for depression emotion classification | Cognitive neurodynamics | 1.00 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 0.31 |
| PMC13454280 | Large language model empowered explainable and interpretable mental health analysis | Scientific reports | 0.96 |
| PMC11427259 | Navigating pathways to automated personality prediction: a comparative study of small and medium language models | Frontiers in big data | 1.00 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 0.86 |
| PMC13170875 | Automating multi-label crisis detection in psychological support hotlines with pre-trained models | PLOS digital health | 1.00 |

Articles of Scientific reports carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13454280 | Large language model empowered explainable and interpretable mental health analysis | 0.96 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | 0.95 |
| PMC12230148 | Comparing traditional natural language processing and large language models for mental health status classification: a multi-model evaluation | 0.92 |
| PMC12764474 | Empowering emotional intelligence through deep learning techniques | 0.99 |
| PMC12267514 | Advancing psychological assessment: quantifying self-compassion through free-text responses and language model BERT | 0.79 |
| PMC11829003 | MemoCMT: multimodal emotion recognition using cross-modal transformer-based feature fusion | 1.00 |
| PMC11850819 | Optimizing depression detection in clinical doctor-patient interviews using a multi-instance learning framework | 1.00 |
| PMC13369197 | Research on contextual sentiment recognition based on neural encoding and decoding and knowledge guidance | 0.48 |
| PMC11973163 | Real-time fear emotion recognition in mice based on multimodal data fusion | 1.00 |
| PMC11735808 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3843 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| albert/C/focal | 0.62 | 0.0011 |
| fuse/P/en | 0.50 | 0.0008 |
| wang/C/en | 0.74 | 0.0007 |
| attention/C/en mechanism/C/en | 0.66 | 0.0007 |
| mechanism/C/en self_attention/C/en | 0.75 | 0.0007 |
| clinicalbert/C/focal | 0.57 | 0.0006 |
| twhin_bert/C/focal | 0.93 | 0.0005 |
| initialize/P/en | 0.86 | 0.0005 |
| medium/C/en post/C/en social/M/en | 0.83 | 0.0005 |
| deep/M/en learning/C/en model/C/en | 0.56 | 0.0005 |
| network/C/en neural/M/en | 0.63 | 0.0005 |
| datum/C/en medium/C/en social/M/en | 0.62 | 0.0005 |
| overfitting/C/en | 0.81 | 0.0005 |
| batch/C/en size/C/en | 0.66 | 0.0005 |
| mentalbert/C/focal mentalroberta/C/focal | 0.79 | 0.0004 |

### Community 17: Frontiers in psychology — 53% of its article mass from this journal; community size 7.6% of all article membership; 64% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 0.94 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.99 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.97 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 0.99 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 0.99 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 0.97 |
| PMC13391510 | HAMAgent: human assisted multiagent system for emotion recognition and digital health—a survey and preliminary study | Frontiers in digital health | 0.96 |
| PMC11211928 | Large language models can infer psychological dispositions of social media users | PNAS nexus | 0.94 |
| PMC12860732 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection | iScience | 0.97 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 0.99 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 0.99 |
| PMC11130558 | Artificial intelligence, human cognition, and conscious supremacy | 0.98 |
| PMC13195682 | Artificial intelligence as a digital analytic third: the SADAR framework for reflective supervision in psychotherapy | 0.99 |
| PMC13593885 | Establishing the behavioral feasibility of a structured story-generation paradigm for neurophysiological research | 0.92 |
| PMC11061529 | Developing trustworthy artificial intelligence: insights from research on interpersonal, human-automation, and human-AI trust | 0.98 |
| PMC12589011 | (title not in the OpenAlex cache) | 1.00 |
| PMC8511417 | Capturing the Trajectory of Psychological Status and Analyzing Online Public Reactions During the Coronavirus Disease 2019 Pandemic Through Weibo Posts in China | 1.00 |
| PMC13619576 | (title not in the OpenAlex cache) | 0.62 |
| PMC13582594 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3119 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| deepseek/C/focal | 0.63 | 0.0022 |
| constitute/P/en | 0.76 | 0.0015 |
| frequency/C/en llm/C/focal word/C/en | 0.90 | 0.0013 |
| lay/P/en | 0.82 | 0.0009 |
| supply/P/en | 0.87 | 0.0008 |
| complicate/P/en | 0.81 | 0.0008 |
| upload/P/en | 0.80 | 0.0007 |
| term/P/en | 0.87 | 0.0007 |
| childlex/C/en | 0.95 | 0.0006 |
| mental/M/en state/C/en | 0.80 | 0.0006 |
| modification/C/en | 0.67 | 0.0006 |
| craft/P/en | 0.90 | 0.0006 |
| high/M/en performer/C/en | 0.98 | 0.0006 |
| append/P/en | 0.90 | 0.0005 |
| lloomi/C/en | 0.66 | 0.0005 |

## Approach 1, K 20, binary journals, semantic share 0.65 — seed 1: 7 journal-shaped communities

### Community 0: Scientific reports — 38% of its article mass from this journal; community size 9.9% of all article membership; 90% of the journal's 146 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 1.00 |
| PMC12533096 | Exploring biases related to the use of large language models in a multilingual depression corpus | Scientific reports | 0.99 |
| PMC12303271 | Leveraging large language models for automated depression screening | PLOS digital health | 0.87 |
| PMC13534083 | An Ubuntu-guided large language model framework for cognitive behavioral mental health dialogue | Frontiers in digital health | 0.82 |
| PMC12307350 | The cognitive impacts of large language model interactions on problem solving and decision making using EEG analysis | Frontiers in computational neuroscience | 0.91 |
| PMC13032092 | Large Language Model–Based Chatbots and Agentic AI for Mental Health Counseling: Systematic Review of Methodologies, Evaluation Frameworks, and Ethical Safeguards | JMIR AI | 1.00 |
| PMC12246224 | Reading comprehension in L1 and L2 readers: neurocomputational mechanisms revealed through large language models | NPJ science of learning | 1.00 |
| PMC11865037 | On the emergent capabilities of ChatGPT 4 to estimate personality traits | Frontiers in artificial intelligence | 0.94 |
| PMC13472528 | Large Language Models for Mental Health Prediction: Scoping Review of Bias and Clinical Utility Documentation in 2019-2024 | JMIR AI | 0.93 |
| PMC13245432 | (title not in the OpenAlex cache) | NPJ artificial intelligence | 1.00 |

Articles of Scientific reports carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12533096 | Exploring biases related to the use of large language models in a multilingual depression corpus | 0.99 |
| PMC12480933 | A hybrid deep learning model with feature engineering technique to enhance teacher emotional support on students’ engagement for sustainable education | 1.00 |
| PMC8551225 | (title not in the OpenAlex cache) | 1.00 |
| PMC13365382 | (title not in the OpenAlex cache) | 1.00 |
| PMC13547324 | An algorithm for optimizing psychological regulation strategies for college students based on image recognition and reinforcement learning | 1.00 |
| PMC12137922 | First impressions of a humanoid social robot with natural language capabilities | 0.48 |
| PMC10130158 | Characteristics of online user-generated text predict the emotional intelligence of individuals | 1.00 |
| PMC11144695 | Individual and team profiling to support theory of mind in artificial social intelligence | 1.00 |
| PMC9411628 | (title not in the OpenAlex cache) | 1.00 |
| PMC9879964 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 1130 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| study/C/en | 0.61 | 0.0350 |
| important/C/en | 0.71 | 0.0044 |
| point_out/P/en | 0.89 | 0.0010 |
| utilise/P/en | 0.60 | 0.0009 |
| pave/P/en | 0.78 | 0.0008 |
| inherit/P/en | 0.58 | 0.0007 |
| source/P/en | 0.85 | 0.0006 |
| promising/C/en | 0.56 | 0.0006 |
| premature/C/en | 0.84 | 0.0004 |
| sad/C/en | 0.85 | 0.0003 |
| attend/P/en | 0.92 | 0.0003 |
| analysis/C/en code/C/en datum/C/en refine/P/en statistical/M/en | 1.00 | 0.0003 |
| lingant/C/en model/C/en | 1.00 | 0.0002 |
| adult/C/en chatgpt/C/focal cutting_edge/M/en expectation/C/en experience/C/en fully/M/en hope/C/en provide/P/en responsive/C/en seamless/M/en solution/C/en technological/M/en user/C/en would/M/en young/M/en | 1.00 | 0.0002 |
| mindbot/C/en | 1.00 | 0.0002 |

### Community 2: Behavioral sciences — 32% of its article mass from this journal; community size 6.4% of all article membership; 85% of the journal's 61 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.92 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | Frontiers in psychology | 0.80 |
| PMC13388895 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs | Frontiers in digital health | 0.80 |
| PMC10837442 | A pilot study of measuring emotional response and perception of LLM-generated questionnaire and human-generated questionnaires | Scientific reports | 0.84 |
| PMC12730108 | As Effective as You Perceive It: The Relationship Between ChatGPT’s Perceived Effectiveness and Mental Health Stigma | Behavioral sciences | 1.00 |
| PMC12912708 | Feasibility of Using ChatGPT to Generate Exposure Hierarchies for Treating Obsessive-Compulsive Disorder | Behavior therapy | 0.99 |
| PMC11678044 | GenAI Creativity in Narrative Tasks: Exploring New Forms of Creativity | Journal of Intelligence | 0.82 |

Articles of Behavioral sciences carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12730108 | As Effective as You Perceive It: The Relationship Between ChatGPT’s Perceived Effectiveness and Mental Health Stigma | 1.00 |
| PMC13509224 | Enhancing Case Formulation Competence in Novice Counselors: A ChatGPT-Assisted Approach Using the 4P Model | 1.00 |
| PMC11505557 | Tech vs. Tradition: ChatGPT and Mindfulness in Enhancing Older Adults’ Emotional Health | 1.00 |
| PMC12938042 | Power Distance and Psychological Safety in LLM Counseling: Effects on Self-Efficacy with Implications for Mental Health-Relevant Behavior Change | 0.99 |
| PMC13295698 | Human 2.0? AI and the Future of Well-Being, Connection, and Personal Growth: A Narrative Review | 0.99 |
| PMC12937711 | How Consistent Friendlike Conversation with AI Companions Influences Our Attitudes and Perceptions Toward AI: An Exploratory Experiment | 1.00 |
| PMC11939552 | AI as the Therapist: Student Insights on the Challenges of Using Generative AI for School Mental Health Frameworks | 1.00 |
| PMC10740653 | (title not in the OpenAlex cache) | 1.00 |
| PMC13406130 | A Q Methodological Study on Algorithmic Intimacy, Social Connection, Well-Being, and the Boundaries of Autonomy in University Students’ Conversational Artificial Intelligence Experiences | 1.00 |
| PMC13603825 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3034 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.67 | 0.0687 |
| feel/P/en | 0.58 | 0.0023 |
| talk/P/en | 0.53 | 0.0011 |
| helpful/C/en | 0.51 | 0.0008 |
| sure/C/en | 0.82 | 0.0007 |
| something/C/en | 0.85 | 0.0007 |
| help/C/en | 0.76 | 0.0007 |
| people/C/en young/M/en | 0.64 | 0.0007 |
| view/P/en | 0.53 | 0.0007 |
| thing/C/en | 0.68 | 0.0007 |
| someone/C/en | 0.93 | 0.0006 |
| id/C/en post/C/en | 0.99 | 0.0006 |
| open_up/P/en | 0.76 | 0.0006 |
| attract/P/en | 0.61 | 0.0006 |
| ems/C/en | 0.79 | 0.0006 |

### Community 7: PloS one — 51% of its article mass from this journal; community size 4.8% of all article membership; 88% of the journal's 77 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 1.00 |
| PMC11231450 | The Role of Humanization and Robustness of Large Language Models in Conversational Artificial Intelligence for Individuals With Depression: A Critical Analysis | JMIR mental health | 0.84 |
| PMC12145134 | Leveraging Context for Perceptual Prediction Using Word Embeddings | Cognitive science | 1.00 |
| PMC13222020 | Perplexity and proximity: Large language model perplexity complements semantic distance metrics for the detection of incoherent speech | Journal of biomedical informatics | 1.00 |
| PMC12730220 | Predicting and Synchronising Co-Speech Gestures for Enhancing Human–Robot Interactions Using Deep Learning Models | Biomimetics | 1.00 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | PloS one | 1.00 |
| PMC6822746 | An exploration of automated narrative analysis via machine learning | PloS one | 1.00 |
| PMC11635025 | Language-specific representation of emotion-concept knowledge causally supports emotion inference | iScience | 0.91 |
| PMC12558650 | The Relationship Between Surprisal and Prosodic Prominence in Conversation Reflects Intelligibility‐Oriented Pressures | Cognitive science | 1.00 |
| PMC12190728 | Using transformers and Bi-LSTM with sentence embeddings for prediction of openness human personality trait | PeerJ. Computer science | 0.87 |

Articles of PloS one carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | 1.00 |
| PMC8535177 | Automated quality assessment of cognitive behavioral therapy sessions through highly contextualized language representations | 1.00 |
| PMC6822746 | An exploration of automated narrative analysis via machine learning | 1.00 |
| PMC11093288 | A machine learning approach to detect potentially harmful and protective suicide-related content in broadcast media | 1.00 |
| PMC12704900 | A psycho-ecological signal recognition framework for user behavior prediction on digital media platforms | 1.00 |
| PMC12694876 | Online propagation of emotions: A study of resharing dynamics on social media following celebrity suicides | 1.00 |
| PMC11271960 | Empathy and redemption: Exploring the narrative transformation of online support for mental health across communities before and after Covid-19 | 1.00 |
| PMC13581304 | (title not in the OpenAlex cache) | 1.00 |
| PMC9232132 | Doing well-being: Self-reported activities are related to subjective well-being | 1.00 |
| PMC13440837 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2067 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| come/P/en | 0.69 | 0.0036 |
| depend/P/en | 0.59 | 0.0029 |
| exploit/P/en | 0.76 | 0.0014 |
| analyse/P/en | 0.61 | 0.0013 |
| unlikely/C/en | 0.72 | 0.0012 |
| scratch/C/en | 0.82 | 0.0009 |
| interesting/C/en | 0.51 | 0.0009 |
| stand_out/P/en | 0.84 | 0.0009 |
| apparent/C/en | 0.95 | 0.0008 |
| bert/C/focal context_free/M/en embedding/C/en | 0.91 | 0.0007 |
| consume/P/en | 0.80 | 0.0007 |
| sememnn/C/en | 1.00 | 0.0007 |
| simplify/P/en | 0.89 | 0.0006 |
| well_suited/C/en | 0.87 | 0.0006 |
| cite/P/en | 0.75 | 0.0006 |

### Community 15: BMC psychology — 29% of its article mass from this journal; community size 3.6% of all article membership; 96% of the journal's 26 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 0.53 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 1.00 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 1.00 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 0.60 |
| PMC10936766 | Large language models are able to downplay their cognitive abilities to fit the persona they simulate | PloS one | 0.81 |
| PMC13563824 | Comparing human and AI emotional evaluations of images: GPT-4o performance across standard, persona, and language-specific prompting strategies | BMC psychology | 1.00 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.24 |
| PMC11211928 | Large language models can infer psychological dispositions of social media users | PNAS nexus | 0.40 |

Articles of BMC psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13563824 | Comparing human and AI emotional evaluations of images: GPT-4o performance across standard, persona, and language-specific prompting strategies | 1.00 |
| PMC11451268 | (title not in the OpenAlex cache) | 1.00 |
| PMC12870236 | Unpacking the relationship between self-control and academic engagement: the mediating role of meaning in life and the moderating role of GenAI dependence | 1.00 |
| PMC12232789 | (title not in the OpenAlex cache) | 1.00 |
| PMC12542454 | (title not in the OpenAlex cache) | 1.00 |
| PMC13455145 | The association between cognitive flexibility and creativity across childhood and adolescence: a scoping review | 1.00 |
| PMC12400738 | (title not in the OpenAlex cache) | 1.00 |
| PMC13088452 | (title not in the OpenAlex cache) | 1.00 |
| PMC11656977 | Exploring the interplay of academic stress, motivation, emotional intelligence, and mindfulness in higher education: a longitudinal cross-lagged panel model approach | 1.00 |
| PMC13430763 | When cognitive offloading becomes dependence: how AI dependence mediates the pathway from academic stress to burnout and anxiety | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2526 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| bring/P/en | 0.67 | 0.0013 |
| shift/P/en | 0.59 | 0.0009 |
| discover/P/en | 0.76 | 0.0009 |
| push/P/en | 0.86 | 0.0007 |
| anchor/P/en | 0.76 | 0.0007 |
| scholar/C/en | 0.86 | 0.0007 |
| diminish/P/en | 0.82 | 0.0006 |
| mixtral/C/focal | 0.88 | 0.0006 |
| be/M/en task/P/en | 0.65 | 0.0006 |
| exception/C/en | 0.93 | 0.0006 |
| transition/P/en | 0.70 | 0.0005 |
| life/C/en satisfaction/C/en | 0.83 | 0.0005 |
| cognition/C/en | 0.71 | 0.0005 |
| associates/C/en remote/C/en task/C/en | 1.00 | 0.0004 |
| enjoyment/C/en | 0.86 | 0.0004 |

### Community 17: Frontiers in psychology — 58% of its article mass from this journal; community size 10.0% of all article membership; 95% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 0.75 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.87 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 1.00 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.91 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 1.00 |
| PMC12860732 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection | iScience | 0.95 |
| PMC13391510 | HAMAgent: human assisted multiagent system for emotion recognition and digital health—a survey and preliminary study | Frontiers in digital health | 0.69 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 0.63 |
| PMC12526670 | Multimodal Behavioral Sensors for Lie Detection: Integrating Visual, Auditory, and Generative Reasoning Cues | Sensors | 0.99 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 0.87 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 1.00 |
| PMC11130558 | Artificial intelligence, human cognition, and conscious supremacy | 1.00 |
| PMC13195682 | Artificial intelligence as a digital analytic third: the SADAR framework for reflective supervision in psychotherapy | 1.00 |
| PMC12014614 | From robots to chatbots: unveiling the dynamics of human-AI interaction | 1.00 |
| PMC13588684 | A critical narrative synthesis of psychological correlates, measurement, and reported findings on conversational AI engagement and dependence-related constructs | 1.00 |
| PMC12926905 | On the origin of Earth’s Universal BioConsciousness | 1.00 |
| PMC13533653 | Sentient AI in robots and agents: prolegomena for an evidence-based research program | 1.00 |
| PMC12589011 | (title not in the OpenAlex cache) | 1.00 |
| PMC9577286 | (title not in the OpenAlex cache) | 0.97 |

Child hyperedges mostly in the community (share ≥ 0.5; 2661 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| face/P/en | 0.76 | 0.0043 |
| deepseek/C/focal | 0.52 | 0.0026 |
| constitute/P/en | 0.75 | 0.0017 |
| frequency/C/en llm/C/focal word/C/en | 0.77 | 0.0012 |
| reshape/P/en | 0.90 | 0.0010 |
| chunk/C/en | 0.86 | 0.0010 |
| lay/P/en | 0.76 | 0.0009 |
| complicate/P/en | 0.80 | 0.0008 |
| group/P/en | 0.78 | 0.0008 |
| upload/P/en | 0.81 | 0.0008 |
| supply/P/en | 0.82 | 0.0008 |
| term/P/en | 0.89 | 0.0007 |
| locate/P/en | 0.78 | 0.0007 |
| craft/P/en | 0.92 | 0.0007 |
| echo/P/en | 0.52 | 0.0006 |

### Community 18: Frontiers in robotics and AI — 44% of its article mass from this journal; community size 4.1% of all article membership; 86% of the journal's 58 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.76 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.59 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 1.00 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 0.82 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 0.13 |
| PMC10898781 | Davinci the Dualist: The Mind–Body Divide in Large Language Models and in Human Learners | Open mind : discoveries in cognitive science | 0.79 |
| PMC10850600 | The impact of chatbots based on large language models on second language vocabulary acquisition | Heliyon | 1.00 |
| PMC12651002 | StressSpeak: A Speech-Driven Framework for Real-Time Personalized Stress Detection and Adaptive Psychological Support | Diagnostics | 1.00 |
| PMC12541253 | Exploring multimodal collaborative storytelling with Pepper: a preliminary study with zero-shot LLMs | Frontiers in robotics and AI | 1.00 |
| PMC13469423 | Contextualized sensorimotor norms: Multi-dimensional measures of sensorimotor strength for ambiguous English words, in context | Behavior research methods | 0.87 |

Articles of Frontiers in robotics and AI carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | 1.00 |
| PMC12541253 | Exploring multimodal collaborative storytelling with Pepper: a preliminary study with zero-shot LLMs | 1.00 |
| PMC12444663 | Integrating emotional intelligence, memory architecture, and gestures to achieve empathetic humanoid robot interaction in an educational setting | 1.00 |
| PMC12040702 | An open-source reproducible chess robot for human-robot interaction research | 0.96 |
| PMC12044221 | Investigation of the conditions for continuous information conveyance by two autonomous conversational agents | 1.00 |
| PMC12703188 | Editorial: Innovative methods in social robot behavior generation | 0.98 |
| PMC13279693 | Data-centric review of multimodal emotion recognition: datasets, feature extraction, data fusion and limitations | 1.00 |
| PMC13630705 | (title not in the OpenAlex cache) | 1.00 |
| PMC12521808 | (title not in the OpenAlex cache) | 1.00 |
| PMC12353729 | Towards fluid human-agent collaboration: From dynamic collaboration patterns to models of theory of mind reasoning | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2534 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| open/P/en | 0.51 | 0.0014 |
| clear/C/en | 0.76 | 0.0012 |
| encompass/P/en | 0.51 | 0.0012 |
| generated/M/en llm/C/focal norm/C/en | 0.64 | 0.0011 |
| initiate/P/en | 0.79 | 0.0009 |
| convey/P/en | 0.72 | 0.0009 |
| delve/P/en | 0.62 | 0.0008 |
| boost/P/en | 0.76 | 0.0008 |
| progress/P/en | 0.93 | 0.0006 |
| uncover/P/en | 0.89 | 0.0006 |
| personality/C/en trait/C/en | 0.53 | 0.0006 |
| deny/P/en | 0.96 | 0.0006 |
| be/M/en omit/P/en | 0.91 | 0.0005 |
| show_up/P/en | 1.00 | 0.0005 |
| chatbots/C/en llm/C/focal | 0.52 | 0.0005 |

### Community 19: JMIR mental health — 37% of its article mass from this journal; community size 4.0% of all article membership; 75% of the journal's 67 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12808479 | LLMs achieve adult human performance on higher-order theory of mind tasks | Frontiers in human neuroscience | 1.00 |
| PMC11272575 | Testing theory of mind in large language models and humans | Nature human behaviour | 1.00 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 0.96 |
| PMC12712314 | DepGLM: Depression degree recognition on social media based on large language models | Digital health | 0.86 |
| PMC11680777 | Finding deceivers in social context with large language models and how to find them: the case of the Mafia game | Scientific reports | 0.79 |
| PMC11623104 | Using large language models for extracting and pre-annotating texts on mental health from noisy data in a low-resource language | PeerJ. Computer science | 1.00 |
| PMC11379836 | Explainable depression symptom detection in social media | Health information science and systems | 1.00 |
| PMC12782459 | Automated Safety Plan Scoring in Outpatient Mental Health Settings Using Large Language Models: Exploratory Study | JMIR mental health | 1.00 |
| PMC10986996 | Infusing behavior science into large language models for activity coaching | PLOS digital health | 1.00 |
| PMC13234539 | Development, Feasibility, Acceptability, and Usability of an Artificial Intelligence–Powered Chatbot (Suzy) to Support Patients in Substance Use Disorder Recovery: Multiphase Study | JMIR formative research | 0.78 |

Articles of JMIR mental health carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | 0.96 |
| PMC12782459 | Automated Safety Plan Scoring in Outpatient Mental Health Settings Using Large Language Models: Exploratory Study | 1.00 |
| PMC13579130 | Exploring Real-World Use of AI Chatbots for Mental Health Support: Cross-Sectional Survey Study | 1.00 |
| PMC12371289 | An Examination of Generative AI Response to Suicide Inquires: Content Analysis | 1.00 |
| PMC12881907 | Triaging Casual From Critical—Leveraging Machine Learning to Detect Self-Harm and Suicide Risks for Youth on Social Media: Algorithm Development and Validation Study | 1.00 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | 0.47 |
| PMC12680128 | AI-Facilitated Cognitive Reappraisal via Socrates 2.0: Mixed Methods Feasibility Study | 0.60 |
| PMC10131846 | Predicting Generalized Anxiety Disorder From Impromptu Speech Transcripts Using Context-Aware Transformer-Based Neural Networks: Model Evaluation Study | 0.71 |
| PMC12582524 | Group Cognitive Behavioral Therapy With Virtual Reality Exposure Versus In-Vivo Exposure for Social Anxiety Disorder and Agoraphobia: Underpowered Results From the SoREAL Pragmatic Randomized Clinical Trial | 1.00 |
| PMC12669916 | Clinical Efficacy, Therapeutic Mechanisms, and Implementation Features of Cognitive Behavioral Therapy–Based Chatbots for Depression and Anxiety: Narrative Review | 0.99 |

Child hyperedges mostly in the community (share ≥ 0.5; 2302 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| risk/P/en | 0.83 | 0.0009 |
| attain/P/en | 0.60 | 0.0008 |
| place/C/en | 0.71 | 0.0005 |
| center/P/en | 0.59 | 0.0005 |
| corroborate/P/en | 0.97 | 0.0005 |
| flan_palm/C/focal gpt_4/C/focal | 0.73 | 0.0005 |
| chat/C/en chatgpt/C/focal generative/C/en pre_trained/C/en transformer/C/en | 0.87 | 0.0005 |
| suzy/C/en | 1.00 | 0.0004 |
| compromise/P/en | 0.55 | 0.0004 |
| flan_palm/C/focal | 0.73 | 0.0004 |
| deceiver/C/en | 0.96 | 0.0004 |
| depglm/C/en | 1.00 | 0.0004 |
| black/M/en box/C/en llm/C/focal nature/C/en | 0.94 | 0.0003 |
| amount/P/en | 0.94 | 0.0003 |
| coach/C/en phrase/C/en priming/C/en | 1.00 | 0.0003 |

## Approach 1, K 20, idf-weighted journals — seed 1: 1 journal-shaped communities

### Community 14: Scientific reports — 25% of its article mass from this journal; community size 4.1% of all article membership; 16% of the journal's 146 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13254357 | Affiliation in human-AI interactions is based on shared psychological traits | Communications psychology | 0.97 |
| PMC11086867 | An appraisal-based chain-of-emotion architecture for affective language model game agents | PloS one | 0.92 |
| PMC12672715 | Identifying psychiatric manifestations in outpatients with depression and anxiety: a large language model-based approach | Npj mental health research | 0.99 |
| PMC13066113 | Ensemble of transformers for depression emotion classification | Cognitive neurodynamics | 1.00 |
| PMC13454280 | Large language model empowered explainable and interpretable mental health analysis | Scientific reports | 0.96 |
| PMC11427259 | Navigating pathways to automated personality prediction: a comparative study of small and medium language models | Frontiers in big data | 0.98 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 0.65 |
| PMC12417627 | Analyzing Depression in College Students Using NLP and Transformer Models: Implications for Career and Educational Counseling | Brain and behavior | 1.00 |
| PMC13345396 | Can LLMs improve the accuracy of behavior prediction for personnel in high-stakes scenarios by predicting emotions? — A fine-tuning study based on scarce homogeneous cultural data in high-pressure environments | PloS one | 0.95 |
| PMC13170875 | Automating multi-label crisis detection in psychological support hotlines with pre-trained models | PLOS digital health | 1.00 |

Articles of Scientific reports carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13454280 | Large language model empowered explainable and interpretable mental health analysis | 0.96 |
| PMC12402072 | A deception detection model by using integrated LLM with emotion features | 0.94 |
| PMC12230148 | Comparing traditional natural language processing and large language models for mental health status classification: a multi-model evaluation | 0.94 |
| PMC12764474 | Empowering emotional intelligence through deep learning techniques | 0.97 |
| PMC12267514 | Advancing psychological assessment: quantifying self-compassion through free-text responses and language model BERT | 0.81 |
| PMC11829003 | MemoCMT: multimodal emotion recognition using cross-modal transformer-based feature fusion | 0.99 |
| PMC11850819 | Optimizing depression detection in clinical doctor-patient interviews using a multi-instance learning framework | 1.00 |
| PMC13369197 | Research on contextual sentiment recognition based on neural encoding and decoding and knowledge guidance | 0.41 |
| PMC11973163 | Real-time fear emotion recognition in mice based on multimodal data fusion | 1.00 |
| PMC11735808 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3832 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| albert/C/focal | 0.61 | 0.0011 |
| wang/C/en | 0.75 | 0.0007 |
| attention/C/en mechanism/C/en | 0.66 | 0.0007 |
| mechanism/C/en self_attention/C/en | 0.76 | 0.0007 |
| clinicalbert/C/focal | 0.58 | 0.0006 |
| twhin_bert/C/focal | 0.93 | 0.0006 |
| initialize/P/en | 0.86 | 0.0005 |
| medium/C/en post/C/en social/M/en | 0.83 | 0.0005 |
| deep/M/en learning/C/en model/C/en | 0.57 | 0.0005 |
| network/C/en neural/M/en | 0.65 | 0.0005 |
| datum/C/en medium/C/en social/M/en | 0.62 | 0.0005 |
| overfitting/C/en | 0.81 | 0.0005 |
| mentalbert/C/focal mentalroberta/C/focal | 0.79 | 0.0005 |
| batch/C/en size/C/en | 0.65 | 0.0005 |
| affiliate/P/en | 1.00 | 0.0004 |

## Approach 2, K 5, binary journals, semantic share 0.65 — seed 1: 1 journal-shaped communities

### Community 2: Frontiers in psychology — 30% of its article mass from this journal; community size 20.3% of all article membership; 88% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.93 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 1.00 |
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 1.00 |
| PMC11008499 | Folk psychological attributions of consciousness to large language models | Neuroscience of consciousness | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 1.00 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | 1.00 |
| PMC11554496 | Does ChatGPT have a typical or atypical theory of mind? | 1.00 |
| PMC13619835 | (title not in the OpenAlex cache) | 1.00 |
| PMC12954588 | Algorithmic anxiety: AI, work, and the evolving psychological contract in digital discourse | 1.00 |
| PMC13139343 | Value systems of artificial intelligence and university students: theoretical dominance in large language models and religious priority in humans | 1.00 |
| PMC12239739 | Large language models prompt engineering as a method for embodied cognitive linguistic representation: a case study of political metaphors in Trump’s discourse | 1.00 |
| PMC10702579 | ChatGPT’s advice is perceived as better than that of professional advice columnists | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 15619 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.60 | 0.0077 |
| participant/C/en | 0.64 | 0.0026 |
| user/C/en | 0.51 | 0.0018 |
| feel/P/en | 0.86 | 0.0010 |
| student/C/en | 0.71 | 0.0009 |
| people/C/en | 0.72 | 0.0009 |
| perceive/P/en | 0.62 | 0.0009 |
| write/P/en | 0.63 | 0.0009 |
| interact/P/en | 0.67 | 0.0008 |
| individual/C/en | 0.57 | 0.0008 |
| rate/P/en | 0.53 | 0.0008 |
| seek/P/en | 0.56 | 0.0007 |
| receive/P/en | 0.56 | 0.0007 |
| regard/P/en | 0.64 | 0.0007 |
| engage/P/en | 0.57 | 0.0007 |

## Approach 2, K 8, binary journals, semantic share 0.65 — seed 1: 1 journal-shaped communities

### Community 2: Frontiers in psychology — 38% of its article mass from this journal; community size 17.2% of all article membership; 92% of the journal's 182 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 0.80 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.84 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | Frontiers in psychology | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | Frontiers in psychology | 1.00 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC13509560 | Can Large Language Models Support University Counseling? Evidence from Perceived Counseling Alliance, Disclosure Willingness, and Risk Recognition | Behavioral sciences | 1.00 |
| PMC13107987 | Exploring the application of large language models in coding the experiencing scale (EXP) | Cogent mental health | 1.00 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 1.00 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | 1.00 |
| PMC12159045 | Bridging consciousness and AI: ChatGPT-assisted phenomenological analysis | 1.00 |
| PMC13619835 | (title not in the OpenAlex cache) | 1.00 |
| PMC13139343 | Value systems of artificial intelligence and university students: theoretical dominance in large language models and religious priority in humans | 1.00 |
| PMC12239739 | Large language models prompt engineering as a method for embodied cognitive linguistic representation: a case study of political metaphors in Trump’s discourse | 0.99 |
| PMC10702579 | ChatGPT’s advice is perceived as better than that of professional advice columnists | 1.00 |
| PMC11839766 | Leveraging on large language model to classify sentences: a case study applying STAGES scoring methodology for sentence completion test on ego development | 1.00 |
| PMC12907130 | Embodied simulation, body language, and symbolization: understanding somatic symptoms in psychoanalysis | 1.00 |
| PMC13201446 | Attribution of consciousness to non-human animals: insights from AI and multidimensional frameworks | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 8419 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.52 | 0.0152 |
| participant/C/en | 0.58 | 0.0050 |
| feel/P/en | 0.86 | 0.0018 |
| student/C/en | 0.66 | 0.0016 |
| receive/P/en | 0.57 | 0.0013 |
| people/C/en | 0.56 | 0.0013 |
| chatgpt/C/focal response/C/en | 0.71 | 0.0012 |
| chatgpt/C/focal llm/C/focal | 0.56 | 0.0010 |
| experience/P/en | 0.58 | 0.0009 |
| say/P/en | 0.62 | 0.0008 |
| talk/P/en | 0.69 | 0.0008 |
| ability/C/en chatgpt/C/focal | 0.63 | 0.0007 |
| get/P/en | 0.51 | 0.0007 |
| think/P/en | 0.68 | 0.0007 |
| bring/P/en | 0.57 | 0.0006 |

## Approach 2, K 13, binary journals, semantic share 0.65 — seed 1: 2 journal-shaped communities

### Community 2: Frontiers in psychology — 42% of its article mass from this journal; community size 14.0% of all article membership; 93% of the journal's 182 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 0.95 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.93 |
| PMC12817506 | The paradox of agency in psychotherapy: How people with mental distress experience support from generative AI chatbots and human therapists | BMC psychiatry | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12643404 | Chatbots’ Empathetic Conversations and Responses: A Qualitative Study of Help‑Seeking Queries on Depressive Moods Across 8 Commercial Conversational Agents | JMIR formative research | 0.98 |
| PMC11678044 | GenAI Creativity in Narrative Tasks: Exploring New Forms of Creativity | Journal of Intelligence | 0.95 |
| PMC11954822 | Single online self-compassion writing intervention reduces anxiety: With the feedback of ChatGPT | Internet interventions | 1.00 |
| PMC10838501 | Assessing the Effectiveness of ChatGPT in Delivering Mental Health Support: A Qualitative Study | Journal of multidisciplinary healthcare | 1.00 |
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | Frontiers in psychology | 0.93 |
| PMC12939045 | Artificial Intelligence in the Evaluation and Intervention of Developmental Coordination Disorder: A Scoping Review of Methods, Clinical Purposes, and Future Directions | Children | 1.00 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12950771 | Psychological engagement with automated design improvement feedback: a multiple case study of ChatGPT in design education | 0.93 |
| PMC10702579 | ChatGPT’s advice is perceived as better than that of professional advice columnists | 1.00 |
| PMC12515930 | Techno-emotional projection in human–GenAI relationships: a psychological and ethical conceptual perspective | 1.00 |
| PMC12907130 | Embodied simulation, body language, and symbolization: understanding somatic symptoms in psychoanalysis | 1.00 |
| PMC11839766 | Leveraging on large language model to classify sentences: a case study applying STAGES scoring methodology for sentence completion test on ego development | 0.93 |
| PMC13201446 | Attribution of consciousness to non-human animals: insights from AI and multidimensional frameworks | 1.00 |
| PMC13560642 | Generative AI and cognitive load in education: a systematic review of WoS/SSCI-indexed studies through the lens of cognitive load theory | 1.00 |
| PMC11554496 | Does ChatGPT have a typical or atypical theory of mind? | 0.71 |
| PMC13493293 | Linguistic perspective-taking in verbal communication with LLMs: evidence of an egocentric bias | 0.79 |
| PMC12014614 | From robots to chatbots: unveiling the dynamics of human-AI interaction | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3496 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.66 | 0.0523 |
| attract/P/en | 0.85 | 0.0007 |
| help/C/en | 0.77 | 0.0006 |
| sure/C/en | 0.75 | 0.0005 |
| reshape/P/en | 0.96 | 0.0005 |
| open_up/P/en | 0.80 | 0.0005 |
| someone/C/en | 0.95 | 0.0005 |
| id/C/en post/C/en | 0.99 | 0.0005 |
| people/C/en young/M/en | 0.51 | 0.0005 |
| something/C/en | 0.68 | 0.0004 |
| comment/P/en | 0.65 | 0.0004 |
| upload/P/en | 0.91 | 0.0004 |
| accept/P/en | 0.59 | 0.0004 |
| ems/C/en | 0.63 | 0.0004 |
| spark/P/en | 0.57 | 0.0004 |

### Community 7: PloS one — 29% of its article mass from this journal; community size 6.3% of all article membership; 64% of the journal's 77 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.91 |
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.38 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 0.43 |
| PMC11399123 | Large language models predict human sensory judgments across six modalities | Scientific reports | 1.00 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC12571048 | Can Large Language Models Generate Useful Linguistic Corpora?: A Case Study of the Word Frequency Effect in Young German Readers | Open mind : discoveries in cognitive science | 1.00 |
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | PloS one | 0.99 |
| PMC9434391 | Detecting Potentially Harmful and Protective Suicide-Related Content on Twitter: Machine Learning Approach | Journal of medical Internet research | 1.00 |
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.09 |
| PMC11093288 | A machine learning approach to detect potentially harmful and protective suicide-related content in broadcast media | PloS one | 1.00 |

Articles of PloS one carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11617003 | Deanthropomorphising NLP: Can a language model be conscious? | 0.99 |
| PMC11093288 | A machine learning approach to detect potentially harmful and protective suicide-related content in broadcast media | 1.00 |
| PMC11086867 | An appraisal-based chain-of-emotion architecture for affective language model game agents | 1.00 |
| PMC6822746 | An exploration of automated narrative analysis via machine learning | 1.00 |
| PMC11870376 | Comparing the performance of a large language model and naive human interviewers in interviewing children about a witnessed mock-event | 0.25 |
| PMC11216599 | (title not in the OpenAlex cache) | 1.00 |
| PMC10936766 | Large language models are able to downplay their cognitive abilities to fit the persona they simulate | 0.52 |
| PMC11271960 | Empathy and redemption: Exploring the narrative transformation of online support for mental health across communities before and after Covid-19 | 1.00 |
| PMC12101840 | Quantifying the roles of visual, linguistic, and visual-linguistic complexity in noun and verb acquisition | 1.00 |
| PMC13581304 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3733 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| constitute/P/en | 0.77 | 0.0008 |
| able/C/en | 0.53 | 0.0007 |
| clear/C/en | 0.61 | 0.0006 |
| frequency/C/en llm/C/focal word/C/en | 0.70 | 0.0005 |
| generated/M/en llm/C/focal norm/C/en | 0.51 | 0.0005 |
| interesting/C/en | 0.57 | 0.0005 |
| self_reports/C/en | 0.93 | 0.0005 |
| strong/C/en | 0.64 | 0.0004 |
| apparent/C/en | 0.91 | 0.0004 |
| unlikely/C/en | 0.58 | 0.0004 |
| our/M/en sample/C/en | 0.86 | 0.0004 |
| eye_movement/C/en measure/C/en reading/C/en | 0.75 | 0.0004 |
| deny/P/en | 1.00 | 0.0003 |
| successful/C/en | 0.94 | 0.0003 |
| maximize/P/en | 0.89 | 0.0003 |

## Approach 2, K 20, binary journals, semantic share 0.65 — seed 1: 10 journal-shaped communities

### Community 0: Scientific reports — 37% of its article mass from this journal; community size 6.7% of all article membership; 48% of the journal's 146 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11544339 | Aligning Large Language Models for Enhancing Psychiatric Interviews Through Symptom Delineation and Summarization: Pilot Study | JMIR formative research | 1.00 |
| PMC12343941 | Development and validation of large language model rating scales for automatically transcribed psychological therapy sessions | Scientific reports | 1.00 |
| PMC10739834 | Verbal lie detection using Large Language Models | Scientific reports | 1.00 |
| PMC12098529 | Employing large language models for emotion detection in psychotherapy transcripts | Frontiers in psychiatry | 1.00 |
| PMC13229841 | Detection of Self-Harm in Electronic Mental Health Records Using Privacy-Preserving Local Language Models: Methodological Study | JMIR mental health | 0.89 |
| PMC12183517 | Identifying Yalom’s group therapeutic factors in anonymous mental health discussions on Reddit: a mixed-methods analysis using large language models, topic modeling and human supervision | Frontiers in psychiatry | 1.00 |
| PMC7506856 | (title not in the OpenAlex cache) | Sensors | 0.95 |
| PMC13023058 | Perceive–Assess–Dose–Safeguard: a safety-gated state–action grammar for psychotherapy micro-decisions in computational psychiatry | Frontiers in psychiatry | 1.00 |
| PMC9659415 | Quantifying the narrative flow of imagined versus autobiographical stories | Proceedings of the National Academy of Sciences of the United States of America | 0.91 |
| PMC11832893 | Analysis of social media language reveals the psychological interaction of three successive upheavals | Scientific reports | 1.00 |

Articles of Scientific reports carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12343941 | Development and validation of large language model rating scales for automatically transcribed psychological therapy sessions | 1.00 |
| PMC10739834 | Verbal lie detection using Large Language Models | 1.00 |
| PMC11832893 | Analysis of social media language reveals the psychological interaction of three successive upheavals | 1.00 |
| PMC13272814 | Verification of the factors of individuality through avatar’s speech generation system | 0.75 |
| PMC11850819 | Optimizing depression detection in clinical doctor-patient interviews using a multi-instance learning framework | 1.00 |
| PMC12280142 | Examining embedded lies through computational text analysis | 1.00 |
| PMC12982610 | Quantifying improvement of psychotic symptoms in clozapine-treated schizophrenia: clinical note analysis with large language models | 0.96 |
| PMC11470124 | (title not in the OpenAlex cache) | 0.96 |
| PMC11045867 | (title not in the OpenAlex cache) | 0.98 |
| PMC12830904 | Automated speech-fluency explanations for schizophrenia diagnosis | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 738 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| study/C/en | 0.63 | 0.0455 |
| important/C/en | 0.76 | 0.0048 |
| chunk/C/en | 0.97 | 0.0009 |
| lay/P/en | 0.82 | 0.0008 |
| unexplored/C/en | 0.83 | 0.0006 |
| unknown/C/en | 0.53 | 0.0006 |
| premature/C/en | 0.95 | 0.0005 |
| sememnn/C/en | 1.00 | 0.0005 |
| hu/C/en | 0.94 | 0.0004 |
| pfd/C/en toolkit/C/en | 1.00 | 0.0004 |
| quantize/P/en | 0.96 | 0.0003 |
| groundwork/C/en | 0.86 | 0.0003 |
| create/P/en dialogue/C/en llm/C/focal natural/M/en non_task_oriented/M/en study/C/en system/C/en utilization/C/en | 1.00 | 0.0002 |
| dataset/C/en multiple_context/M/en | 1.00 | 0.0002 |
| important/C/en increasingly/M/en | 0.81 | 0.0002 |

### Community 2: Behavioral sciences — 26% of its article mass from this journal; community size 7.0% of all article membership; 72% of the journal's 61 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12254646 | “Shaping ChatGPT into my Digital Therapist”: A thematic analysis of social media discourse on using generative artificial intelligence for mental health | Digital health | 1.00 |
| PMC12661908 | Seeking Emotional and Mental Health Support From Generative AI: Mixed-Methods Study of ChatGPT User Experiences | JMIR mental health | 0.93 |
| PMC11008499 | Folk psychological attributions of consciousness to large language models | Neuroscience of consciousness | 1.00 |
| PMC12104094 | The influence of mental state attributions on trust in large language models | Communications psychology | 1.00 |
| PMC12949312 | ChatGPT as a mental health advisory service: Comparing evaluations from youth and health professionals | Digital health | 1.00 |
| PMC12440320 | (title not in the OpenAlex cache) | JMIR human factors | 0.99 |
| PMC12643404 | Chatbots’ Empathetic Conversations and Responses: A Qualitative Study of Help‑Seeking Queries on Depressive Moods Across 8 Commercial Conversational Agents | JMIR formative research | 0.94 |
| PMC11954822 | Single online self-compassion writing intervention reduces anxiety: With the feedback of ChatGPT | Internet interventions | 1.00 |
| PMC13117997 | Working Memory, Attention Control, and Vocabulary Retention in AI (ChatGPT)-Assisted Foreign Language Learning: A Structural Cognitive Modelling Approach | Journal of Intelligence | 0.93 |
| PMC12158938 | (title not in the OpenAlex cache) | Frontiers in digital health | 0.95 |

Articles of Behavioral sciences carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13509547 | Artificial Intelligence as a Personal Coach: A Narrative Review of Benefits and Risks in Educational and Health Contexts | 1.00 |
| PMC11939552 | AI as the Therapist: Student Insights on the Challenges of Using Generative AI for School Mental Health Frameworks | 1.00 |
| PMC12730108 | As Effective as You Perceive It: The Relationship Between ChatGPT’s Perceived Effectiveness and Mental Health Stigma | 1.00 |
| PMC10740653 | (title not in the OpenAlex cache) | 1.00 |
| PMC12937711 | How Consistent Friendlike Conversation with AI Companions Influences Our Attitudes and Perceptions Toward AI: An Exploratory Experiment | 1.00 |
| PMC11505557 | Tech vs. Tradition: ChatGPT and Mindfulness in Enhancing Older Adults’ Emotional Health | 1.00 |
| PMC13203178 | Conversational AI and Personal Growth: Insights from a Critical Integrative Review | 1.00 |
| PMC12938042 | Power Distance and Psychological Safety in LLM Counseling: Effects on Self-Efficacy with Implications for Mental Health-Relevant Behavior Change | 1.00 |
| PMC13406130 | A Q Methodological Study on Algorithmic Intimacy, Social Connection, Well-Being, and the Boundaries of Autonomy in University Students’ Conversational Artificial Intelligence Experiences | 1.00 |
| PMC13203814 | “I Don’t Trust AI”: A Generic Qualitative Analysis of College-Aged Mental Health Clients’ Perceptions of Artificial Intelligence Used in Mental Health Counseling | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2740 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| chatgpt/C/focal | 0.82 | 0.1075 |
| help/C/en | 0.88 | 0.0009 |
| sure/C/en | 0.73 | 0.0008 |
| open_up/P/en | 0.78 | 0.0007 |
| comment/P/en | 0.82 | 0.0007 |
| people/C/en young/M/en | 0.62 | 0.0007 |
| id/C/en post/C/en | 0.99 | 0.0007 |
| ems/C/en | 0.80 | 0.0007 |
| someone/C/en | 0.88 | 0.0007 |
| reshape/P/en | 0.73 | 0.0005 |
| disclose/P/en | 0.82 | 0.0005 |
| converse/P/en | 0.61 | 0.0005 |
| fulfill/P/en | 0.89 | 0.0005 |
| empathetic/C/en | 0.84 | 0.0004 |
| youth/C/en | 0.50 | 0.0004 |

### Community 4: Frontiers in psychology — 39% of its article mass from this journal; community size 13.6% of all article membership; 83% of the journal's 184 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12067846 | Reasoning language models for more transparent prediction of suicide risk | BMJ mental health | 1.00 |
| PMC10835279 | (title not in the OpenAlex cache) | Internet interventions | 1.00 |
| PMC12243968 | Characterizing research domain criteria symptoms among psychiatric inpatients using large language models | Journal of mood and anxiety disorders | 1.00 |
| PMC13292244 | Anna vs. Judith: A randomized comparison of AI-delivered psychodynamic and cognitive behavioral therapies for social anxiety disorder | Internet interventions | 1.00 |
| PMC13499352 | Internet-delivered unguided psychodynamic vs. cognitive behavior therapy for anxiety and depression symptoms: A large, full factorial randomized controlled trial on treatment length and peer support | Internet interventions | 1.00 |
| PMC11663973 | (title not in the OpenAlex cache) | Internet interventions | 1.00 |
| PMC13138788 | Cultural Relevance and Acceptability of Cognitive Behavioral Therapy Techniques Adapted by AI or a Human Psychologist: Experimental Study | JMIR formative research | 0.92 |
| PMC8330892 | Monitoring Depression Trends on Twitter During the COVID-19 Pandemic: Observational Study | JMIR infodemiology | 1.00 |
| PMC13639969 | (title not in the OpenAlex cache) | Internet interventions | 1.00 |
| PMC13027982 | Semantic Memory Structure and Self-Evaluation of Creativity: Evidence Across Tasks and Dimensions | Journal of Intelligence | 0.95 |

Articles of Frontiers in psychology carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC8255381 | (title not in the OpenAlex cache) | 1.00 |
| PMC9022676 | Predicting Personality and Psychological Distress Using Natural Language Processing: A Study Protocol | 1.00 |
| PMC12907130 | Embodied simulation, body language, and symbolization: understanding somatic symptoms in psychoanalysis | 0.91 |
| PMC13473821 | Peirce's revenge on the Chinese Room | 0.88 |
| PMC11130558 | Artificial intelligence, human cognition, and conscious supremacy | 0.89 |
| PMC13645511 | (title not in the OpenAlex cache) | 1.00 |
| PMC12833236 | Effect of AI empathy perception on employees' prosocial behavior: mediating role of warmth and moderating role of AI anthropomorphism | 0.92 |
| PMC13485899 | (title not in the OpenAlex cache) | 1.00 |
| PMC11825740 | Compositional depths of cognitive semantics: bridging perceptual experiences and conceptual structures | 1.00 |
| PMC9577286 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 1279 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| clear/C/en | 0.54 | 0.0014 |
| attract/P/en | 0.53 | 0.0010 |
| avhubert/C/focal | 0.80 | 0.0010 |
| bertagent/C/focal | 0.72 | 0.0009 |
| garner/P/en | 0.51 | 0.0008 |
| successful/C/en | 0.92 | 0.0007 |
| witness/P/en | 0.71 | 0.0005 |
| chatgpt/C/focal framework/C/en scale/C/en theoretical/M/en usage/C/en | 1.00 | 0.0004 |
| metaphorical/C/en | 1.00 | 0.0004 |
| advanced/M/en ai_based/C/en artificial/C/en creativity/C/en intelligence/C/en ocsai/C/en open/C/en platform/C/en scoring/C/en | 0.96 | 0.0004 |
| wesad/C/en | 1.00 | 0.0004 |
| artificial/M/en case/C/en chatgpt/C/focal emerge/P/en genai/C/en generative/M/en health/C/en intelligence/C/en mental/M/en programme/C/en psychological/M/en source/C/en support/C/en use/C/en | 1.00 | 0.0004 |
| grace/C/en | 1.00 | 0.0004 |
| gpt_4o/C/focal notebooklm/C/en | 1.00 | 0.0003 |
| 1d/C/en convolution/C/en | 0.90 | 0.0003 |

### Community 10: Sensors — 30% of its article mass from this journal; community size 6.2% of all article membership; 73% of the journal's 62 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.56 |
| PMC11379836 | Explainable depression symptom detection in social media | Health information science and systems | 1.00 |
| PMC12133835 | ExDoRA: enhancing the transferability of large language models for depression detection using free-text explanations | Frontiers in artificial intelligence | 0.98 |
| PMC11199861 | Prompt engineering for digital mental health: a short review | Frontiers in digital health | 0.92 |
| PMC13400936 | Improving clinical reliability of LLM reasoning for depression assessment via structured generation and GRPO | Science progress | 1.00 |
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | Sensors | 0.93 |
| PMC12568598 | Situational perception in distracted driving: an agentic multi-modal LLM framework | Frontiers in artificial intelligence | 1.00 |
| PMC12459122 | Object-scene semantics correlation analysis for image emotion classification | Frontiers in neuroscience | 1.00 |
| PMC12480878 | A multi-stage large language model framework for extracting suicide-related social determinants of health | Communications medicine | 1.00 |
| PMC13194370 | Language-based personality assessment from life narratives: a focus on model interpretability and efficiency | Frontiers in artificial intelligence | 1.00 |

Articles of Sensors carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13165907 | LLMs in the Loop: A Survey of Language-Driven Driver Monitoring and Assistance Systems | 0.93 |
| PMC7700332 | Fusion-ConvBERT: Parallel Convolution and BERT Fusion for Speech Emotion Recognition | 1.00 |
| PMC13517685 | ELI: A Conversational LLM-Based Interface for Human–AI Driving Teams and Its Impact on Performance and Driver Status | 0.93 |
| PMC12390055 | (title not in the OpenAlex cache) | 0.99 |
| PMC8618559 | Multimodal Emotion Recognition on RAVDESS Dataset Using Transfer Learning | 1.00 |
| PMC9370911 | (title not in the OpenAlex cache) | 1.00 |
| PMC8309914 | Multi-Modal Adaptive Fusion Transformer Network for the Estimation of Depression Level | 1.00 |
| PMC10781259 | Understanding Naturalistic Facial Expressions with Deep Learning and Multimodal Large Language Models | 0.99 |
| PMC12473767 | From Concept to Representation: Modeling Driving Capability and Task Demand with a Multimodal Large Language Model | 0.95 |
| PMC7309108 | NLP-Based Approach for Predicting HMI State Sequences Towards Monitoring Operator Situational Awareness | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3480 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| fuse/P/en | 0.85 | 0.0008 |
| inspire/P/en | 0.54 | 0.0004 |
| fusion_convbert/C/focal | 0.69 | 0.0004 |
| merge/P/en | 0.82 | 0.0004 |
| mechanism/C/en self_attention/C/en | 0.57 | 0.0004 |
| twhin_bert/C/focal | 0.74 | 0.0004 |
| equation/C/en | 0.93 | 0.0003 |
| reference/P/en | 0.88 | 0.0003 |
| signal/P/en | 0.81 | 0.0003 |
| be/M/en split/P/en | 0.80 | 0.0003 |
| declare/P/en | 1.00 | 0.0003 |
| instruct/C/en mistral/C/focal | 0.89 | 0.0003 |
| dp_care/C/en | 1.00 | 0.0003 |
| frozen/C/en | 0.82 | 0.0003 |
| ground/C/en truth/C/en | 0.92 | 0.0003 |

### Community 11: Behavior research methods — 25% of its article mass from this journal; community size 2.4% of all article membership; 48% of the journal's 25 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.26 |
| PMC12262148 | Psychometric Evaluation of Large Language Model Embeddings for Personality Trait Prediction | Journal of medical Internet research | 1.00 |
| PMC11928068 | Competency of Large Language Models in Evaluating Appropriate Responses to Suicidal Ideation: Comparative Study | Journal of medical Internet research | 1.00 |
| PMC13493897 | A scoping review on the mental health harms of LLM-based chatbots | NPJ digital medicine | 0.11 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | Behavior research methods | 1.00 |
| PMC12046268 | Large-Scale Deep Learning–Enabled Infodemiological Analysis of Substance Use Patterns on Social Media: Insights From the COVID-19 Pandemic | JMIR infodemiology | 1.00 |
| PMC13227335 | AI Chatbot Use and Disclosure for Mental Health Among US Adolescents and Young Adults | JAMA pediatrics | 1.00 |
| PMC13469423 | Contextualized sensorimotor norms: Multi-dimensional measures of sensorimotor strength for ambiguous English words, in context | Behavior research methods | 1.00 |
| PMC10615993 | Divergent semantic integration (DSI): Extracting creativity from narratives with distributional semantic modeling | Behavior research methods | 1.00 |
| PMC12369561 | The paradox of creativity in generative AI: high performance, human-like bias, and limited differential evaluation | Frontiers in psychology | 0.79 |

Articles of Behavior research methods carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | 0.26 |
| PMC12864368 | How well do large language models mirror human cognition of word concepts?: A comparison of psychological ratings for early-acquired English words | 1.00 |
| PMC13469423 | Contextualized sensorimotor norms: Multi-dimensional measures of sensorimotor strength for ambiguous English words, in context | 1.00 |
| PMC10615993 | Divergent semantic integration (DSI): Extracting creativity from narratives with distributional semantic modeling | 1.00 |
| PMC11133150 | AuDrA: An automated drawing assessment platform for evaluating creativity | 1.00 |
| PMC12361297 | CAP: The creativity assessment platform for online testing and automated scoring | 1.00 |
| PMC13433583 | (title not in the OpenAlex cache) | 1.00 |
| PMC12208991 | PoTeC: A German naturalistic eye-tracking-while-reading corpus | 1.00 |
| PMC12500800 | Crowdsourced and AI-generated age-of-acquisition (AoA) norms for vocabulary in print: Extending the Kuperman et al. (2012) norms | 0.21 |
| PMC12411597 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2230 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| generated/M/en llm/C/focal norm/C/en | 0.88 | 0.0012 |
| discrepancy/C/en | 0.80 | 0.0010 |
| ci/C/en percent/C/en | 0.61 | 0.0007 |
| pave/P/en | 0.75 | 0.0007 |
| norm/C/en | 0.76 | 0.0007 |
| broaden/P/en | 0.77 | 0.0006 |
| human/M/en norm/C/en | 0.65 | 0.0006 |
| states/C/en united/C/en | 0.92 | 0.0006 |
| property/C/en | 0.73 | 0.0006 |
| correlation/C/en strong/M/en | 0.51 | 0.0006 |
| life/C/en satisfaction/C/en | 0.92 | 0.0005 |
| pool/P/en | 0.77 | 0.0005 |
| self_report/P/en | 0.81 | 0.0004 |
| deviate/P/en | 0.91 | 0.0004 |
| cs/C/en norm/C/en | 1.00 | 0.0004 |

### Community 14: Frontiers in digital health — 39% of its article mass from this journal; community size 3.9% of all article membership; 57% of the journal's 58 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11335796 | Can large language models help augment English psycholinguistic datasets? | Behavior research methods | 0.48 |
| PMC13350872 | Large language models can detect verbal indicators of romantic attraction | Scientific reports | 0.92 |
| PMC11809463 | Applications of Large Language Models in the Field of Suicide Prevention: Scoping Review | Journal of medical Internet research | 0.84 |
| PMC12981376 | Large Language Model–Based Agents for Physical Activity and Cognitive Training: Scoping Review | JMIR AI | 1.00 |
| PMC13388895 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs | Frontiers in digital health | 1.00 |
| PMC12427617 | Leveraging Large Language Models to Estimate Clinically Relevant Psychological Constructs in Psychotherapy Transcripts | Computational psychiatry | 0.92 |
| PMC12609870 | Public Health Risk Management, Policy, and Ethical Imperatives in the Use of AI Tools for Mental Health Therapy | Healthcare | 1.00 |
| PMC11211928 | Large language models can infer psychological dispositions of social media users | PNAS nexus | 0.89 |
| PMC12339518 | Assessing the practicality of using freely available AI-based GPT tools for coach learning and athlete development | Frontiers in sports and active living | 1.00 |
| PMC12520832 | The Assessment of Body Image Based on Large Language Model | PsyCh journal | 1.00 |

Articles of Frontiers in digital health carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13388895 | Large language models for promoting physical activity: a review of experiential and behavioral outcomes, social roles, and human-likeness in persuasive LLMs | 1.00 |
| PMC13006841 | Depression detection using deep learning and large language models from multimodalities | 1.00 |
| PMC13391510 | HAMAgent: human assisted multiagent system for emotion recognition and digital health—a survey and preliminary study | 0.47 |
| PMC13558173 | From free association to free parameters: machine-learning empowers artificial intelligence models to rate the affective-relational aspects of narratives like an expert psychologist | 0.99 |
| PMC13522213 | Feasibility study of noninvasive assessment of emotional state in patients with ALS | 1.00 |
| PMC12973435 | SPEAK-SAFE: secure processing of electronic audio for knowledge in suicide assessment from therapeutic exchanges | 1.00 |
| PMC13243388 | Screening anxiety via contrastive autobiographical recall | 0.94 |
| PMC12807888 | Adapting virtual agent interaction style with reinforcement learning to enhance affective engagement | 1.00 |
| PMC13262087 | Automated emotion recognition via video-based semantic embeddings | 1.00 |
| PMC12698557 | AI-driven dynamic psychological measurement: correcting university student mental health scales using daily behavioral and cognitive data | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2872 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| promising/C/en | 0.80 | 0.0005 |
| source/P/en | 0.88 | 0.0005 |
| self_reports/C/en | 0.89 | 0.0004 |
| upload/P/en | 0.76 | 0.0004 |
| prevention/C/en suicide/C/en | 0.91 | 0.0004 |
| safeguard/C/en | 0.64 | 0.0003 |
| llm/C/focal self_distance/C/en | 0.85 | 0.0003 |
| shift/C/en | 0.67 | 0.0003 |
| absent/C/en | 0.97 | 0.0003 |
| imperative/C/en | 0.65 | 0.0003 |
| redefine/P/en | 0.80 | 0.0003 |
| coach/C/en sport/C/en | 0.87 | 0.0003 |
| accumulate/P/en | 0.88 | 0.0003 |
| exploratory/C/en | 0.88 | 0.0003 |
| warn/P/en | 0.90 | 0.0003 |

### Community 15: Journal of Intelligence — 26% of its article mass from this journal; community size 2.4% of all article membership; 54% of the journal's 28 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | Journal of Intelligence | 1.00 |
| PMC13143990 | A critical analysis of MBTI-based personality profiling with large language models | Frontiers in computational neuroscience | 0.59 |
| PMC11461045 | Personality testing of large language models: limited temporal stability, but highlighted prosociality | Royal Society open science | 0.89 |
| PMC11551352 | Evaluating large language models in theory of mind tasks | Proceedings of the National Academy of Sciences of the United States of America | 0.57 |
| PMC13608707 | (title not in the OpenAlex cache) | Journal of Intelligence | 0.51 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | Journal of Intelligence | 1.00 |
| PMC12685116 | Simulating human well-being with large language models: Systematic validation and misestimation across 64,000 individuals from 64 countries | Proceedings of the National Academy of Sciences of the United States of America | 0.83 |
| PMC13010328 | Large language models are homogeneously creative | PNAS nexus | 0.40 |
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.11 |
| PMC12860732 | Ensemble transformer with post-hoc explanations for depression emotion and severity detection | iScience | 1.00 |

Articles of Journal of Intelligence carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12942112 | Human vs. LLM Creativity: A Comparative Analysis of Task-Dependent Asymmetry and Linguistic Mechanisms | 1.00 |
| PMC13608707 | (title not in the OpenAlex cache) | 0.51 |
| PMC13514107 | Cognitive Processes of Probabilistic Prediction in Reading: Language Model Surprisal Across Model Sizes, Token Granularity, and Reading Paradigms | 1.00 |
| PMC13413310 | Beyond Cognitive Support: Social Interaction and Affective Experience in AI-Assisted Creative Thinking Among University Students | 0.77 |
| PMC13413298 | Self-Evaluation in AI-Assisted Cognition: An Explanatory Framework for Calibration and Miscalibration Effects | 1.00 |
| PMC12112869 | When ChatGPT Writes Your Research Proposal: Scientific Creativity in the Age of Generative AI | 0.35 |
| PMC12295035 | The Effects of (Dis)similarities Between the Creator and the Assessor on Assessing Creativity: A Comparison of Humans and LLMs | 0.47 |
| PMC13208176 | (title not in the OpenAlex cache) | 1.00 |
| PMC13514692 | The Impact of Generative AI Dependence on University Students’ Creativity: The Mediating Role of Critical Thinking and the Moderating Role of Thinking Orientation | 0.17 |
| PMC13413035 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2680 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| shift/P/en | 0.63 | 0.0007 |
| scholar/C/en | 0.85 | 0.0005 |
| stand_out/P/en | 0.86 | 0.0005 |
| push/P/en | 0.83 | 0.0005 |
| anchor/P/en | 0.73 | 0.0005 |
| diminish/P/en | 0.87 | 0.0005 |
| parallel/P/en | 0.90 | 0.0004 |
| axis/C/en | 0.85 | 0.0004 |
| door/C/en | 0.90 | 0.0004 |
| anthropomorphize/P/en | 0.53 | 0.0004 |
| regress/P/en | 0.80 | 0.0003 |
| alter/P/en | 0.51 | 0.0003 |
| be/M/en confine/P/en | 0.60 | 0.0003 |
| enjoyment/C/en | 0.78 | 0.0003 |
| reasonable/C/en | 0.57 | 0.0003 |

### Community 16: Frontiers in robotics and AI — 43% of its article mass from this journal; community size 4.8% of all article membership; 88% of the journal's 58 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | Frontiers in robotics and AI | 1.00 |
| PMC12998858 | Development, system design, safety, and performance metrics of a conversational agent for reducing depressive and anxious symptoms based on a large language model: The MHAI study | PloS one | 0.73 |
| PMC12686698 | A Scoping Review of Large Language Models in Personal Sleep Wellness | Mayo Clinic proceedings. Digital health | 1.00 |
| PMC13563824 | Comparing human and AI emotional evaluations of images: GPT-4o performance across standard, persona, and language-specific prompting strategies | BMC psychology | 1.00 |
| PMC13062796 | Human–AI co-research on design and evaluation of Embodied Conversational Agent in rehabilitation contexts | Frontiers in robotics and AI | 1.00 |
| PMC12894341 | Private speech: similarities between a large language model and children | Frontiers in artificial intelligence | 0.65 |
| PMC11751230 | Fostering effective hybrid human-LLM reasoning and decision making | Frontiers in artificial intelligence | 0.89 |
| PMC13168847 | Human Shadows in Machine Minds: Quantitative Study Interpreting AI Responses to the Rorschach Test | JMIR mental health | 0.89 |
| PMC12446991 | Aligning large language models for cognitive behavioral therapy: a proof-of-concept study | Frontiers in psychiatry | 0.43 |
| PMC12886016 | Transforming dementia caregiver support with AI-powered social robotics | Frontiers in robotics and AI | 1.00 |

Articles of Frontiers in robotics and AI carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC11021771 | Exploring a GPT-based large language model for variable autonomy in a VR-based human-robot teaming simulation | 1.00 |
| PMC13062796 | Human–AI co-research on design and evaluation of Embodied Conversational Agent in rehabilitation contexts | 1.00 |
| PMC12886016 | Transforming dementia caregiver support with AI-powered social robotics | 1.00 |
| PMC12149125 | From text to motion: grounding GPT-4 in a humanoid robot “Alter3” | 0.96 |
| PMC12541253 | Exploring multimodal collaborative storytelling with Pepper: a preliminary study with zero-shot LLMs | 1.00 |
| PMC13636050 | (title not in the OpenAlex cache) | 1.00 |
| PMC12444663 | Integrating emotional intelligence, memory architecture, and gestures to achieve empathetic humanoid robot interaction in an educational setting | 1.00 |
| PMC12975421 | Bridging art and AI in the global south: the development of the robot Zequinha considering the grand challenges of human-centered artificial intelligence | 1.00 |
| PMC12703188 | Editorial: Innovative methods in social robot behavior generation | 1.00 |
| PMC13043413 | Informing robot design through early public engagement: lay perceptions of soft versus rigid socially assistive and rescue robots | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 3005 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| relevant/C/en | 0.75 | 0.0009 |
| initiate/P/en | 0.86 | 0.0007 |
| flowchart/C/en | 0.75 | 0.0005 |
| fuel/P/en | 0.95 | 0.0005 |
| llm/C/focal naive/M/en | 0.53 | 0.0005 |
| progress/P/en | 0.91 | 0.0005 |
| private/M/en speech/C/en | 0.98 | 0.0004 |
| be/M/en insert/P/en | 0.93 | 0.0004 |
| append/P/en | 0.96 | 0.0004 |
| supply/P/en | 0.71 | 0.0004 |
| diagram/C/en | 0.77 | 0.0004 |
| coincide/P/en | 0.92 | 0.0004 |
| eca/C/en | 0.89 | 0.0004 |
| stay/P/en | 0.90 | 0.0004 |
| title/P/en | 0.84 | 0.0004 |

### Community 17: PloS one — 40% of its article mass from this journal; community size 5.4% of all article membership; 72% of the journal's 76 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC12913509 | Three frameworks for AI mentality | Frontiers in psychology | 0.70 |
| PMC12093450 | Turing Jest: Distributional Semantics and One‐Line Jokes | Cognitive science | 0.73 |
| PMC11939175 | Deep Learning-Based Detection of Depression and Suicidal Tendencies in Social Media Data with Feature Selection | Behavioral sciences | 0.93 |
| PMC11458034 | Language models outperform cloze predictability in a cognitive model of reading | PLoS computational biology | 1.00 |
| PMC11722838 | Cockpit-Llama: Driver Intent Prediction in Intelligent Cockpit via Large Language Model | Sensors | 0.94 |
| PMC13297558 | Large Language Models for Depression Detection: A Review with Prospects of Incomplete Multimodality | Brain sciences | 1.00 |
| PMC11854694 | Artificial Intelligence in Psychiatry: A Review of Biological and Behavioral Data Analyses | Diagnostics | 1.00 |
| PMC12233285 | (title not in the OpenAlex cache) | PloS one | 1.00 |
| PMC13066113 | Ensemble of transformers for depression emotion classification | Cognitive neurodynamics | 1.00 |
| PMC12240306 | (title not in the OpenAlex cache) | PloS one | 1.00 |

Articles of PloS one carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC12233285 | (title not in the OpenAlex cache) | 1.00 |
| PMC12240306 | (title not in the OpenAlex cache) | 1.00 |
| PMC12779158 | Deepening ideas vs. exploring new ones: AI strategy effects in human-AI creative collaboration | 1.00 |
| PMC13120240 | Enhanced graph attention network by integrating Long Short-Term Memory for artificial emotion representation in multi-modality datasets | 1.00 |
| PMC12704900 | A psycho-ecological signal recognition framework for user behavior prediction on digital media platforms | 1.00 |
| PMC12422456 | Investigating audience preferences within the hybrid competitive-comedic format of taskmaster UK | 1.00 |
| PMC12694876 | Online propagation of emotions: A study of resharing dynamics on social media following celebrity suicides | 1.00 |
| PMC13581304 | (title not in the OpenAlex cache) | 1.00 |
| PMC12558493 | Multimodal emotion recognition via adaptive high-order transforme network | 1.00 |
| PMC12118987 | Assessing ML classification algorithms and NLP techniques for depression detection: An experimental case study | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2067 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| constitute/P/en | 0.80 | 0.0018 |
| unlikely/C/en | 0.75 | 0.0013 |
| cockpit_llama/C/focal | 0.77 | 0.0013 |
| analyse/P/en | 0.53 | 0.0012 |
| account/C/en | 0.61 | 0.0011 |
| evidence/P/en | 0.56 | 0.0008 |
| mental/M/en state/C/en | 0.81 | 0.0008 |
| material/C/en supplementary/C/en | 0.71 | 0.0007 |
| medium/C/en post/C/en social/M/en | 0.55 | 0.0006 |
| information/C/en section/C/en supplementary/C/en | 0.65 | 0.0005 |
| analyse/P/en be/M/en | 0.56 | 0.0005 |
| fig/C/en | 0.90 | 0.0005 |
| cockpit/C/en | 1.00 | 0.0004 |
| great/C/en significantly/M/en | 0.88 | 0.0004 |
| highly/M/en unlikely/C/en | 0.78 | 0.0004 |

### Community 19: JMIR mental health — 36% of its article mass from this journal; community size 3.7% of all article membership; 49% of the journal's 67 articles have share ≥ 0.3

Articles carrying the most membership mass in the community:

| Article | Title | Journal | Share |
|---|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | JMIR mental health | 1.00 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | JMIR mental health | 1.00 |
| PMC12303271 | Leveraging large language models for automated depression screening | PLOS digital health | 1.00 |
| PMC13365878 | AI Chatbot Suicide Risk Detection and Response: Human Validation Study of the Open-Source VERA-MH Safety Evaluation | JMIR AI | 1.00 |
| PMC9434391 | Detecting Potentially Harmful and Protective Suicide-Related Content on Twitter: Machine Learning Approach | Journal of medical Internet research | 1.00 |
| PMC12095572 | Large language models are proficient in solving and creating emotional intelligence tests | Communications psychology | 0.98 |
| PMC12485036 | Optimizing large language models for detecting symptoms of depression/anxiety in chronic diseases patient communications | NPJ digital medicine | 0.85 |
| PMC11093288 | A machine learning approach to detect potentially harmful and protective suicide-related content in broadcast media | PloS one | 0.91 |
| PMC11822111 | AI can outperform humans in predicting correlations between personality items | Communications psychology | 1.00 |
| PMC13046095 | AI Chatbots for Mental Health Self-Management: Lived Experience–Centered Qualitative Study | JMIR mental health | 1.00 |

Articles of JMIR mental health carrying the most membership mass in the community:

| Article | Title | Share |
|---|---|---|
| PMC13256495 | Between Help and Harm: An Evaluation Study of Mental Health Crisis Handling by Large Language Models | 1.00 |
| PMC11301767 | The Opportunities and Risks of Large Language Models in Mental Health | 1.00 |
| PMC13046095 | AI Chatbots for Mental Health Self-Management: Lived Experience–Centered Qualitative Study | 1.00 |
| PMC12881907 | Triaging Casual From Critical—Leveraging Machine Learning to Detect Self-Harm and Suicide Risks for Youth on Social Media: Algorithm Development and Validation Study | 1.00 |
| PMC13132591 | Current Landscape of Mental Health Conversational Agents From a Trauma-Informed Care Lens: Scoping Review | 1.00 |
| PMC12782459 | Automated Safety Plan Scoring in Outpatient Mental Health Settings Using Large Language Models: Exploratory Study | 0.81 |
| PMC11375382 | Self-Administered Interventions Based on Natural Language Processing Models for Reducing Depressive and Anxiety Symptoms: Systematic Review and Meta-Analysis | 1.00 |
| PMC13077275 | Mass Media Narratives of Psychiatric Adverse Events Associated With Generative AI Chatbots: Rapid Scoping Review | 0.99 |
| PMC11530718 | Large Language Models for Mental Health Applications: Systematic Review | 0.40 |
| PMC9994427 | (title not in the OpenAlex cache) | 1.00 |

Child hyperedges mostly in the community (share ≥ 0.5; 2482 in all), largest mass first:

| Child hyperedge (typed atoms) | Share | Share of the community's child mass |
|---|---|---|
| overlap/P/en | 0.59 | 0.0009 |
| challenge/P/en | 0.55 | 0.0008 |
| risk/P/en | 0.82 | 0.0008 |
| stratify/P/en | 0.85 | 0.0007 |
| group/P/en | 0.80 | 0.0006 |
| uncover/P/en | 0.90 | 0.0005 |
| llama_4/C/focal scout/C/en | 0.93 | 0.0005 |
| moderate/C/en | 0.66 | 0.0005 |
| different/C/en | 0.71 | 0.0005 |
| maximize/P/en | 0.86 | 0.0005 |
| transition/P/en | 0.66 | 0.0005 |
| complicate/P/en | 0.56 | 0.0005 |
| corroborate/P/en | 0.92 | 0.0005 |
| decline/P/en | 0.52 | 0.0004 |
| collapse/P/en | 0.96 | 0.0003 |
