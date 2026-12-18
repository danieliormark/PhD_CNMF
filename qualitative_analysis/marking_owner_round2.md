# Trait marking, round 2 — 20 new excerpts, revised cards (RL-683)

**How to mark.** Each section is one question. Read its definitions, then go through the excerpts and tick every trait the excerpt shows: type `x`
between the brackets, e.g. `[x] R4 helps people directly`. Several traits may apply; if none does, tick `none`. Mark from the excerpt (mainly
the **sentence**; the sentences before and after may be used if they are about the same LLM use), not from your earlier codes. The excerpts
are in the same order in every section. Do not look at the assistant's marks: they are not on GitHub until you are done.

**Unsure?** Tick every trait you hesitate between and add a note after the line (`/ note: ...`), as in round 1: several ticks with a note
mean "one of these"; several ticks without a note mean all apply. `x` or `1` both count as a tick.

*Sample: 20 of the 120 excerpts you did not mark in round 1, drawn at random (seed 682, `marking_sample_round2.json`). Name and titles are not
marked. Cards changed after round 1 (RL-683): R3, P1, P2, C2, C3, J4, J5; new: R6, C4, J6, J7 (marked NEW).*

---

## Role — what is the LLM, or what does it do?

| Trait | Definition |
|---|---|
| **R1** part of the authors' model | It is built into, trained, fine-tuned or used as a part of a model or pipeline (encoding, embeddings, features, classification). |
| **R2** does research work in place of a person | It produces data or measurements for the study: labels, codes, rates, scores, generates items or scenarios, simulates respondents. Not: being trained or built into a model (R1). |
| **R3** its own abilities or behaviour are studied | Its own abilities, behaviour or inner workings are the topic: what it can do, how it reasons, what biases it shows, what it attends to. Not: how well it does a job it is given (R6). |
| **R4** helps people directly | It interacts with or serves people outside research: chatbot, agent, robot, support, advice, therapy, learning. |
| **R5** a social phenomenon | Its spread, use in society, effects or regulation are discussed. |
| **R6** its performance in a task is evaluated | NEW. How well it does a job it is given (classifying, scoring, assisting, helping) is measured or reported. Usually ticked together with R1, R2 or R4. |

**1. E080** · *Hyperedge:* natural language processing llm

> *Before:* Recent advances in natural language processing and machine learning, particularly large language models (LLMs), have substantially improved the accuracy of LBAs.
>
> **Accordingly, a growing body of work has applied natural language processing and LLMs to assess and understand mental illness.**
>
> *After:* Within the scope of internalizing symptoms and suicidality, studies have analyzed social media posts, text responses and essays, and text messages and conversations, as well as clinical interview and psychotherapy transcripts, collectively yielding meaningful insight into depression, anxiety, and suicidality symptoms, profiles, and trajectories.

[1 ] R1 part of the authors' model  [1 ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [x ] none / note: here I am unsure as the roles in which LLMs were used is unspecified

**2. E036** · *Hyperedge:* experience direct world · llm · train text · lack

> *Before:* The second pillar is the lack of conscious evaluation: human creative thought involves evaluating candidate ideas against internal standards of quality and novelty, whereas LLM outputs are the direct product of a decoding strategy applied to a probability distribution; even the appearance of self-critique is itself a generated token sequence, not a genuine evaluative process.
>
> **The third pillar is disembodiment: human creativity is shaped by embodied experience, emotional engagement, and social context, and LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.**
>
> *After:* Recent evidence complicates attribution further: in human–AI collaborative problem-solving, the quality of social interaction rather than the perceived cognitive utility of the AI predicted positive affective experiences, and this affective pathway was linked specifically to convergent rather than divergent thinking.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behavior are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ 1] none /note: performance is rather discussed than studied

**3. E032** · *Hyperedge:* generative ai tool chatgpt

> *Before:* Recent studies have shown that this sensitivity to conflict also extends to creative thinking, where it helps individuals distinguish between ideas shaped by cognitive fixation and those that emerge through conceptual expansion.
>
> **Building on these findings, and in light of the growing integration of generative AI into creative processes, a central question emerges: to what extent can a generative AI tool such as ChatGPT produce genuinely creative ideas? Does it exhibit a fixation bias similar to the bias observed in human idea generation? Can it, in turn, identify conflicts between the task instructions and its generated outputs, analogous to how humans detect cognitive conflict during idea generation?**
>
> *After:* Cognitive models of human creativity, such as a12369561r20 triadic model, emphasise the critical role of inhibitory control and metacognitive monitoring in enabling the generation of novel ideas.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [x ] R6 its performance in a task is evaluated  [] none 

**4. E096** · *Hyperedge:* our ai suggest platform chatgpt · use ai content user be train · allow control · user

> *Before:* By contrast, custom-built AI systems are able to incorporate domain-specific knowledge and decision-making frameworks, mitigating the risk of inaccurate responses.
>
> **To counter this, our participant instructions for prompts included ‘evidence-based’ when searching for information using AI, as in our pilot testing this increased the accuracy of responses; the workbook also provided evidence-based content independent of AI-generated guidance; (d) While our participants were instructed to ask AI for information about technique or content rather than personalised mental health advice, and our suggested AI platform (ChatGPT) allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures, as these depend on the specific policies of the chosen tools.**
>
> *After:* We recommend future research with general AI platforms specifically highlights tools with this privacy feature to ensure uniformity and enhanced security; (e) We note that, while AI was positioned as a tool to facilitate self-guided CBT, its use should not be misconstrued as equivalent to professional mental health advice where there is unique capacity to provide nuanced, clinical judgment or adapt dynamically to complex psychological needs.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**5. E008** · *Hyperedge:* multimodal advanced technique self supervised pre training confidence aware pseudo label filtering strict threshold iterative refinement integration llm generation feature alignment · integrate

> *Before:* This clarity enhances the model’s practical utility and facilitates more effective analysis and response to emotional signals in both scientific research and real-world scenarios—such as identifying subtle emotional distress in mental health monitoring or adapting virtual assistant responses to user mood shifts.
>
> **In the future, we aim to address the identified limitations and enhance the model’s performance and applicability by expanding multi-modal validation through experiments on text-audio-visual subsets of SemEval-2018 to fully demonstrate cross-modal capabilities, improving semi-supervised learning performance by integrating advanced techniques, including self-supervised pre-training, confidence-aware pseudo-label filtering with a stricter threshold and iterative refinement, and integration of large language models for pseudo-label generation and multimodal feature alignment—conducting more comprehensive domain generalization experiments covering cross-corpus, speaker-independent, and low-resource multilingual evaluations to validate real-world robustness, and extending the model to handle ambiguous and mixed emotions by modifying the loss function to support multi-label classification with soft labels for more nuanced emotion representation.**
>
> *After:* These efforts will solidify the model’s standing as a prominent method in affective computing and broaden its suitability for a wider range of scenarios and domains.

[x ] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**6. E061** · *Hyperedge:* use · pre trained bert based ner model biobert bert clinical adverse drug event

> *Before:* We use the benchmark NER datasets: NCBI-Disease, i2b2-clinical, and i2b2 2012 for evaluation.
>
> **For preparing our own test set, we performed the following steps: (i) we use the pre-trained BERT-based NER models (ner_jsl_biobert and bert-clinical for adverse drug events) that are fine-tuned on a dataset of annotated text containing mentions of drugs, clinical entities (disease, symptoms etc.), and demographics (age, gender, race); (ii) to annotate an unlabelled corpus, we first select a sample of 1,500 tweets, pre-process the text, and input it into the pre-trained models.**
>
> *After:* These models then generate labels and start/end positions for each named entity in the text.

[x ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**7. E110** · *Hyperedge:* mother answer want recipe cooking medicine · chatgpt · can easily get

> *Before:* George, an older adult, suggested that the robot could remind him about medications, hydration, or exercise, saying, “If the robot reminded me to take my medicine or do some stretches, I think that would be helpful.
>
> **” Nancy envisioned how Artificial Intelligence (AI) enabled robots could offer information in accessible ways: “My mother likes asking a lot of questions, but because of ChatGPT, they can now easily get the answers she wants like recipes for cooking or how to take medicine.” Some older participants also spoke about how the robot could reduce isolation: “The existence of a conversation from the robot to the person living alone is a great therapy and cutting the loneliness.” These comments highlight the desire for the robots to serve as both cognitive aids and socially supportive technologies.**
>
> *After:* This focus on daily integration and emotional reassurance may reflect older adults’ lived experiences with routine, dependency, and the need for emotional continuity in later life.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [x ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**8. E125** · *Hyperedge:* call · gpt 4 · api · python based backend · datum processing

> *Before:* Moreover, GPT-4’s large context window of up to 128K tokens and its 99.9% API uptime support consistent, multi-turn intervention dialogues.
>
> **Accordingly, we call the GPT-4 API on a Python-based backend for data processing and build the frontend with Gradio—using global variables and the State feature to track sessions and history, storing dialogue logs in a hash map, and deploying via the Gradio server for web access.**
>
> *After:* Figure 4 illustrates its front−end interface, and we named it “Mind Guardian” to humanize the AI and reduce psychological distance.

[ x] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**9. E143** · *Hyperedge:* average · gemini inference · year · extraversion 0%2e21 0%2e25 openness 0%2e19 disattenuate 0%2e29

> *Before:* For Gemini 1.5 Pro, correlations at T 0 ranged from ρ   0.06 (disattenuated ρ   0.08, Neuroticism) to ρ   0.18 (disattenuated ρ   0.21, Extraversion), while at T −1, correlations ranged from ρ   0.11 (disattenuated ρ   0.16, Neuroticism) to ρ   0.19 (disattenuated ρ   0.22, Extraversion).
>
> **When averaging Gemini inferences across years, Extraversion (ρ   0.21, disattenuated ρ   0.25) and Openness (ρ   0.19, disattenuated ρ   0.29) showed the strongest associations, with Agreeableness (ρ   0.13, disattenuated ρ   0.24), Conscientiousness (ρ   0.13, disattenuated ρ   0.17), and Neuroticism (ρ   0.11, disattenuated ρ   0.15) showing weaker but significant correlations.**
>
> *After:* For GPT‐4o, correlations at T 0 ranged from ρ   0.11 (disattenuated ρ   0.15, Neuroticism) to ρ   0.18 (disattenuated ρ   0.28, Openness), while at T −1, they ranged from ρ   0.11 (disattenuated ρ   0.14, Conscientiousness) to ρ   0.21 (disattenuated ρ   0.25, Extraversion).

[ x] R1 part of the authors' model  [ x] R2 does research work in place of a person  [ x] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [x ] R6 its performance in a task is evaluated  [ ] none /note: it is difficult to figure out what was the pipeline and what was the exact role done by gemini

**10. E141** · *Hyperedge:* use · llm · chatbot · simulate behavior mental health client

> *Before:* Additionally, chatbots offer the advantage of being readily accessible platforms for simulated therapeutic interactions at any time.
>
> **In this study, we present Client101, a web-based conversational platform that uses LLMs as chatbots to simulate the behavior of mental health clients.**
>
> *After:* We used 2 distinct prompt configurations to generate 2 types of virtual clients: one simulating the experience of depression and the other representing individuals coping with generalized anxiety disorder (GAD).

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [x ] R3 its own abilities or behaviour are studied  [] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**11. E070** · *Hyperedge:* observe result see bert based distilbert model show high prediction success label presence dataset top correct option be predict majority time rate decrease less · bert based model · distilbert model do · label bottom · label correct · label · predict only · majority time

> *Before:* These matrices are shown in Figure 9.
>
> **For the sake of readability, the complete matrices with the data per cell can be found in Appendix C. In these matrices, the rows have been ordered from the most frequent label in the dataset to the least frequent, meaning that other_peer (the label in the first row) is the gesture type that appears in the most instances, while thinking is the one that appears in the least. When observing the results, we see that both the BERT-based and DistilBERT-based models show consistently high prediction success for labels with higher presence in the dataset (for all top 10 labels, the correct option was predicted the majority of times), the success rate decreases for labels with less presence (for the bottom 11 labels, the BERT-based model only predicted the correct label the majority of times for 5 labels, while the DistilBERT-based model did it for 4).**
>
> *After:* For the RoBERTa-based and CRF-based approaches, we see that the results are more consistent, with the RoBERTa-based model predicting the correct label the majority of times for 7 out of the 11 least present labels, and the CRF-based approach doing the same for 8 labels.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ x] R6 its performance in a task is evaluated  [ ] none

**12. E064** · *Hyperedge:* chatgpt midjourney · operate · text to text text to image · basis

> *Before:* ChatGPT (gpt-3.5-turbo-0301; OpenAI), a language model for generating stories, MidJourney (version 4.0), a generative text-image AI developed by MidJourney, Inc for generating images, and Soundful (Soundful Inc), an AI music generative platform for composing songs.
>
> **ChatGPT and MidJourney operate on text-to-text and text-to-image bases, requiring users to input prompts, while Soundful allowed participants to create music by selecting options from its user interface (the text-to-music functionality was not available in a user-friendly format at the time of conducting this study, although such features have since been developed).**

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [x ] none / a general description of models capacities; maybe require a new trait

**13. E045** · *Hyperedge:* cost storage space no monetary · require · roberta bert

> *Before:* Embedding dimensions also differ, with RoBERTa and BERT producing 768-dimensional vectors, while OpenAI generates higher-dimensional embeddings at 1536 dimensions.
>
> **Computational costs further distinguish these models: OpenAI’s embeddings incurred an approximate cost of US$ 20 for our dataset and took 48 hours to generate embeddings for all datasets and required additional storage space to reduce runtime cost, whereas RoBERTa and BERT required no monetary cost and storage space, but demanded nearly 2 hours for inferencing runtime.**
>
> *After:* Performance evaluation using the AUROC for binary classification yielded insightful comparisons, as shown in Table 6.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [1 ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ ] none

**14. E157** · *Hyperedge:* ai therapy group chatgpt

> **Overall, both the AI therapy group and the ChatGPT group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC.**
>
> *After:* Changes in well-being scores were not significant in any group.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behaviour are studied  [ 1] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ ] none

**15. E101** · *Hyperedge:* three transformer model mbert banglabert xlm · be assess · ref002003 · utilize variety dl ml model corpus bemoc

> *Before:* However, in this instance, the model’s effectiveness depends on having an extensive vocabulary of emotions, which calls for constant updates as new words and dialects appear.
>
> **Three transformer models, m-BERT, BanglaBERT, and XLM-R, were assessed by a11436096r5 utilizing a variety of DL and ML models on a corpus BEmoC. This work obtained the highest weighted F1-score of 69.73% with XLM-R. a11436096r7 developed a dynamic strategy leveraging the Word2Vec model, employing both skip-gram and continuous bag of words (CBOW) techniques, focusing on three emotion classes: happy, angry, and excited.**
>
> *After:* This work may not capture the full range of human emotions in the text due to the lower number of classes.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ ] none

**16. E158** · *Hyperedge:* gpt generated item · base diagnostic description · capture

> *Before:* For the BFI, facet-level alphas ranged from 0.41 to 0.85, with high reliability across the five broader factors.
>
> **The DSM-based model showed facet-level alphas of 0.40–0.65, with one exception: the obsessive-compulsive personality disorder facet, which showed At the broader level, cluster-level consistency was higher: Clusters A and B both showed, and Cluster C This pattern suggests that GPT-generated items based on diagnostic descriptions captured meaningful shared variance, particularly at the cluster level.**
>
> *After:* In contrast, astrology-based facets showed weaker internal consistency, and cluster-level alphas for the four classical elements were lower.

[1 ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [1 ] R6 its performance in a task is evaluated  [ ] none

**17. E028** · *Hyperedge:* success human be unremarkable · gpt 3 performance · suggest · sensitivity real world knowledge body movement involve self defense diversity opinion vegetarian diet scissor could be use remove stain item clothing

> *Before:* For details on how we quantified stimulus‐level comprehension for GPT‐3, see Supplementary Analysis 6.
>
> **Examples of jokes that both humans and GPT‐3 understood include “The only time my father ever raised a hand to his children was in self‐defense,” “The perfect companion to a vegetarian dinner is a steak,” and “The best way to remove coffee stains from a white blouse is with scissors.” Though the success of the humans is unremarkable, GPT‐3's performance suggests sensitivity to the real‐world knowledge about body movements involved in self‐defense, the diversity of opinions regarding vegetarian diets, and how scissors could be used to remove stains from an item of clothing.**
>
> *After:* GPT‐3's success here may be an example of the so‐called emergent capacities of exhaustively trained LLMs to develop internal representations of commonsense or cultural knowledge.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [1 ] R6 its performance in a task is evaluated  [ ] none

**18. E123** · *Hyperedge:* context window llm

> *Before:* a11458034r11 have investigated a similar question, but using language model architectures which differ in how much of the context is considered, without including the transformer-based architecture nor performing reading simulations.
>
> **We emphasize that such investigation would require careful thinking on how to align the context window of the LLM with that of the model of reading simulation.**
>
> *After:* Follow-up work may address such gap.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ 1] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**19. E133** · *Hyperedge:* harness large scale self supervised representation · propose system · integrate · two transformer based backbone wavlm audio encoding roberta text

> **To harness large-scale self-supervised representations, the proposed system integrates two transformer-based backbones: WavLM for audio encoding and RoBERTa for text encoding Figure 2. Although both follow the canonical “embeddings → stacked transformer” paradigm, In this paradigm, raw inputs are first mapped into dense vector representations using subword lookup embeddings for text and linear or convolutional feature projections for speech, followed by positional encodings to preserve sequence order Algorithm 2.**
>
> *After:* The resulting embedding sequence is processed by a deep stack of Transformer layers, where multi-head self-attention captures long-range contextual interactions and position-wise feed-forward networks iteratively refine representations, supported by residual connections and normalization for stable optimization.

[1 ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ ] R6 its performance in a task is evaluated  [ ] none

**20. E131** · *Hyperedge:* modality model temporal dependency · use · transformer model · instead lstms

> **We compare our model with the following state of the art (SOTA) works where the audio, visual and text modalities are considered: (1) Late Fusion LSTM (LF-LSTM), where each modality uses an individual LSTM to extract global features followed by an MLP for unimodal decision, and the final prediction is obtained by weighted fusion; (2) Late Fusion Transformer (LF-TRANS) which is similar to LF-LSTM except that the Transformer models are used instead of LSTMs to model the temporal dependency for each modality; (3) EmoEmbs where three LSTMs are adopted to obtain the global features for each modality and generates modality-specific emotion embeddings through mapping the GloVe textual emotion embeddings to the non-textual modalities respectively, and finally the similarity scores between the emotion embedding and the global features are calculated and fused to get the final prediction; (4) MulT that employs six cross-modal attention modules for any two pairs of the three modalities, and then three self-attention modules to collect temporal information within each modality.**
>
> *After:* Finally the concatenated features are passed through the fully-connected layers to make predictions; (5) BIMHA mainly consists of two parts: inter-modal interaction and inter-bimodal interaction, where the outer product is first used to represent three pairs of bimodal global features and then the bimodal attention is calculated via an extended multi-head attention mechanism; (6) CMHA where the core is connecting multiple multi-head attention modules in series, to model the interactions between two unimodal feature sequences first and then with the third one.

[ ] R1 part of the authors' model  [ ] R2 does research work in place of a person  [ ] R3 its own abilities or behaviour are studied  [ ] R4 helps people directly  [ ] R5 a social phenomenon  [ 1] R6 its performance in a task is evaluated  [ ] none

---

## People — who uses, meets or studies it, or whose data does it work on?

| Trait | Definition |
|---|---|
| **P1** researchers | Researchers appear in the excerpt as actors: we, the authors, researchers, a cited team. Not when only implied. |
| **P2** lay people | Users, participants, patients, students, clients; also participants or raters whose expertise is not stated. |
| **P3** professionals | Clinicians, therapists, experts, human coders or raters stated as such, teachers — using it, working beside it or as its yardstick. |

**1. E080** · *Hyperedge:* natural language processing llm

> *Before:* Recent advances in natural language processing and machine learning, particularly large language models (LLMs), have substantially improved the accuracy of LBAs.
>
> **Accordingly, a growing body of work has applied natural language processing and LLMs to assess and understand mental illness.**
>
> *After:* Within the scope of internalizing symptoms and suicidality, studies have analyzed social media posts, text responses and essays, and text messages and conversations, as well as clinical interview and psychotherapy transcripts, collectively yielding meaningful insight into depression, anxiety, and suicidality symptoms, profiles, and trajectories.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none /note: I would consider adding one more trait: collective entities (e.g. other scientists, governments, journals, growing body of work, etc)

**2. E036** · *Hyperedge:* experience direct world · llm · train text · lack

> *Before:* The second pillar is the lack of conscious evaluation: human creative thought involves evaluating candidate ideas against internal standards of quality and novelty, whereas LLM outputs are the direct product of a decoding strategy applied to a probability distribution; even the appearance of self-critique is itself a generated token sequence, not a genuine evaluative process.
>
> **The third pillar is disembodiment: human creativity is shaped by embodied experience, emotional engagement, and social context, and LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.**
>
> *After:* Recent evidence complicates attribution further: in human–AI collaborative problem-solving, the quality of social interaction rather than the perceived cognitive utility of the AI predicted positive affective experiences, and this affective pathway was linked specifically to convergent rather than divergent thinking.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**3. E032** · *Hyperedge:* generative ai tool chatgpt

> *Before:* Recent studies have shown that this sensitivity to conflict also extends to creative thinking, where it helps individuals distinguish between ideas shaped by cognitive fixation and those that emerge through conceptual expansion.
>
> **Building on these findings, and in light of the growing integration of generative AI into creative processes, a central question emerges: to what extent can a generative AI tool such as ChatGPT produce genuinely creative ideas? Does it exhibit a fixation bias similar to the bias observed in human idea generation? Can it, in turn, identify conflicts between the task instructions and its generated outputs, analogous to how humans detect cognitive conflict during idea generation?**
>
> *After:* Cognitive models of human creativity, such as a12369561r20 triadic model, emphasise the critical role of inhibitory control and metacognitive monitoring in enabling the generation of novel ideas.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**4. E096** · *Hyperedge:* our ai suggest platform chatgpt · use ai content user be train · allow control · user

> *Before:* By contrast, custom-built AI systems are able to incorporate domain-specific knowledge and decision-making frameworks, mitigating the risk of inaccurate responses.
>
> **To counter this, our participant instructions for prompts included ‘evidence-based’ when searching for information using AI, as in our pilot testing this increased the accuracy of responses; the workbook also provided evidence-based content independent of AI-generated guidance; (d) While our participants were instructed to ask AI for information about technique or content rather than personalised mental health advice, and our suggested AI platform (ChatGPT) allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures, as these depend on the specific policies of the chosen tools.**
>
> *After:* We recommend future research with general AI platforms specifically highlights tools with this privacy feature to ensure uniformity and enhanced security; (e) We note that, while AI was positioned as a tool to facilitate self-guided CBT, its use should not be misconstrued as equivalent to professional mental health advice where there is unique capacity to provide nuanced, clinical judgment or adapt dynamically to complex psychological needs.

[x ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**5. E008** · *Hyperedge:* multimodal advanced technique self supervised pre training confidence aware pseudo label filtering strict threshold iterative refinement integration llm generation feature alignment · integrate

> *Before:* This clarity enhances the model’s practical utility and facilitates more effective analysis and response to emotional signals in both scientific research and real-world scenarios—such as identifying subtle emotional distress in mental health monitoring or adapting virtual assistant responses to user mood shifts.
>
> **In the future, we aim to address the identified limitations and enhance the model’s performance and applicability by expanding multi-modal validation through experiments on text-audio-visual subsets of SemEval-2018 to fully demonstrate cross-modal capabilities, improving semi-supervised learning performance by integrating advanced techniques, including self-supervised pre-training, confidence-aware pseudo-label filtering with a stricter threshold and iterative refinement, and integration of large language models for pseudo-label generation and multimodal feature alignment—conducting more comprehensive domain generalization experiments covering cross-corpus, speaker-independent, and low-resource multilingual evaluations to validate real-world robustness, and extending the model to handle ambiguous and mixed emotions by modifying the loss function to support multi-label classification with soft labels for more nuanced emotion representation.**
>
> *After:* These efforts will solidify the model’s standing as a prominent method in affective computing and broaden its suitability for a wider range of scenarios and domains.

[ x] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**6. E061** · *Hyperedge:* use · pre trained bert based ner model biobert bert clinical adverse drug event

> *Before:* We use the benchmark NER datasets: NCBI-Disease, i2b2-clinical, and i2b2 2012 for evaluation.
>
> **For preparing our own test set, we performed the following steps: (i) we use the pre-trained BERT-based NER models (ner_jsl_biobert and bert-clinical for adverse drug events) that are fine-tuned on a dataset of annotated text containing mentions of drugs, clinical entities (disease, symptoms etc.), and demographics (age, gender, race); (ii) to annotate an unlabelled corpus, we first select a sample of 1,500 tweets, pre-process the text, and input it into the pre-trained models.**
>
> *After:* These models then generate labels and start/end positions for each named entity in the text.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**7. E110** · *Hyperedge:* mother answer want recipe cooking medicine · chatgpt · can easily get

> *Before:* George, an older adult, suggested that the robot could remind him about medications, hydration, or exercise, saying, “If the robot reminded me to take my medicine or do some stretches, I think that would be helpful.
>
> **” Nancy envisioned how Artificial Intelligence (AI) enabled robots could offer information in accessible ways: “My mother likes asking a lot of questions, but because of ChatGPT, they can now easily get the answers she wants like recipes for cooking or how to take medicine.” Some older participants also spoke about how the robot could reduce isolation: “The existence of a conversation from the robot to the person living alone is a great therapy and cutting the loneliness.” These comments highlight the desire for the robots to serve as both cognitive aids and socially supportive technologies.**
>
> *After:* This focus on daily integration and emotional reassurance may reflect older adults’ lived experiences with routine, dependency, and the need for emotional continuity in later life.

[ ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**8. E125** · *Hyperedge:* call · gpt 4 · api · python based backend · datum processing

> *Before:* Moreover, GPT-4’s large context window of up to 128K tokens and its 99.9% API uptime support consistent, multi-turn intervention dialogues.
>
> **Accordingly, we call the GPT-4 API on a Python-based backend for data processing and build the frontend with Gradio—using global variables and the State feature to track sessions and history, storing dialogue logs in a hash map, and deploying via the Gradio server for web access.**
>
> *After:* Figure 4 illustrates its front−end interface, and we named it “Mind Guardian” to humanize the AI and reduce psychological distance.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**9. E143** · *Hyperedge:* average · gemini inference · year · extraversion 0%2e21 0%2e25 openness 0%2e19 disattenuate 0%2e29

> *Before:* For Gemini 1.5 Pro, correlations at T 0 ranged from ρ   0.06 (disattenuated ρ   0.08, Neuroticism) to ρ   0.18 (disattenuated ρ   0.21, Extraversion), while at T −1, correlations ranged from ρ   0.11 (disattenuated ρ   0.16, Neuroticism) to ρ   0.19 (disattenuated ρ   0.22, Extraversion).
>
> **When averaging Gemini inferences across years, Extraversion (ρ   0.21, disattenuated ρ   0.25) and Openness (ρ   0.19, disattenuated ρ   0.29) showed the strongest associations, with Agreeableness (ρ   0.13, disattenuated ρ   0.24), Conscientiousness (ρ   0.13, disattenuated ρ   0.17), and Neuroticism (ρ   0.11, disattenuated ρ   0.15) showing weaker but significant correlations.**
>
> *After:* For GPT‐4o, correlations at T 0 ranged from ρ   0.11 (disattenuated ρ   0.15, Neuroticism) to ρ   0.18 (disattenuated ρ   0.28, Openness), while at T −1, they ranged from ρ   0.11 (disattenuated ρ   0.14, Conscientiousness) to ρ   0.21 (disattenuated ρ   0.25, Extraversion).

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**10. E141** · *Hyperedge:* use · llm · chatbot · simulate behavior mental health client

> *Before:* Additionally, chatbots offer the advantage of being readily accessible platforms for simulated therapeutic interactions at any time.
>
> **In this study, we present Client101, a web-based conversational platform that uses LLMs as chatbots to simulate the behavior of mental health clients.**
>
> *After:* We used 2 distinct prompt configurations to generate 2 types of virtual clients: one simulating the experience of depression and the other representing individuals coping with generalized anxiety disorder (GAD).

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**11. E070** · *Hyperedge:* observe result see bert based distilbert model show high prediction success label presence dataset top correct option be predict majority time rate decrease less · bert based model · distilbert model do · label bottom · label correct · label · predict only · majority time

> *Before:* These matrices are shown in Figure 9.
>
> **For the sake of readability, the complete matrices with the data per cell can be found in Appendix C. In these matrices, the rows have been ordered from the most frequent label in the dataset to the least frequent, meaning that other_peer (the label in the first row) is the gesture type that appears in the most instances, while thinking is the one that appears in the least. When observing the results, we see that both the BERT-based and DistilBERT-based models show consistently high prediction success for labels with higher presence in the dataset (for all top 10 labels, the correct option was predicted the majority of times), the success rate decreases for labels with less presence (for the bottom 11 labels, the BERT-based model only predicted the correct label the majority of times for 5 labels, while the DistilBERT-based model did it for 4).**
>
> *After:* For the RoBERTa-based and CRF-based approaches, we see that the results are more consistent, with the RoBERTa-based model predicting the correct label the majority of times for 7 out of the 11 least present labels, and the CRF-based approach doing the same for 8 labels.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**12. E064** · *Hyperedge:* chatgpt midjourney · operate · text to text text to image · basis

> *Before:* ChatGPT (gpt-3.5-turbo-0301; OpenAI), a language model for generating stories, MidJourney (version 4.0), a generative text-image AI developed by MidJourney, Inc for generating images, and Soundful (Soundful Inc), an AI music generative platform for composing songs.
>
> **ChatGPT and MidJourney operate on text-to-text and text-to-image bases, requiring users to input prompts, while Soundful allowed participants to create music by selecting options from its user interface (the text-to-music functionality was not available in a user-friendly format at the time of conducting this study, although such features have since been developed).**

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**13. E045** · *Hyperedge:* cost storage space no monetary · require · roberta bert

> *Before:* Embedding dimensions also differ, with RoBERTa and BERT producing 768-dimensional vectors, while OpenAI generates higher-dimensional embeddings at 1536 dimensions.
>
> **Computational costs further distinguish these models: OpenAI’s embeddings incurred an approximate cost of US$ 20 for our dataset and took 48 hours to generate embeddings for all datasets and required additional storage space to reduce runtime cost, whereas RoBERTa and BERT required no monetary cost and storage space, but demanded nearly 2 hours for inferencing runtime.**
>
> *After:* Performance evaluation using the AUROC for binary classification yielded insightful comparisons, as shown in Table 6.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**14. E157** · *Hyperedge:* ai therapy group chatgpt

> **Overall, both the AI therapy group and the ChatGPT group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC.**
>
> *After:* Changes in well-being scores were not significant in any group.

[ ] P1 researchers  [ x] P2 lay people  [ ] P3 professionals  [ ] none

**15. E101** · *Hyperedge:* three transformer model mbert banglabert xlm · be assess · ref002003 · utilize variety dl ml model corpus bemoc

> *Before:* However, in this instance, the model’s effectiveness depends on having an extensive vocabulary of emotions, which calls for constant updates as new words and dialects appear.
>
> **Three transformer models, m-BERT, BanglaBERT, and XLM-R, were assessed by a11436096r5 utilizing a variety of DL and ML models on a corpus BEmoC. This work obtained the highest weighted F1-score of 69.73% with XLM-R. a11436096r7 developed a dynamic strategy leveraging the Word2Vec model, employing both skip-gram and continuous bag of words (CBOW) techniques, focusing on three emotion classes: happy, angry, and excited.**
>
> *After:* This work may not capture the full range of human emotions in the text due to the lower number of classes.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**16. E158** · *Hyperedge:* gpt generated item · base diagnostic description · capture

> *Before:* For the BFI, facet-level alphas ranged from 0.41 to 0.85, with high reliability across the five broader factors.
>
> **The DSM-based model showed facet-level alphas of 0.40–0.65, with one exception: the obsessive-compulsive personality disorder facet, which showed At the broader level, cluster-level consistency was higher: Clusters A and B both showed, and Cluster C This pattern suggests that GPT-generated items based on diagnostic descriptions captured meaningful shared variance, particularly at the cluster level.**
>
> *After:* In contrast, astrology-based facets showed weaker internal consistency, and cluster-level alphas for the four classical elements were lower.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**17. E028** · *Hyperedge:* success human be unremarkable · gpt 3 performance · suggest · sensitivity real world knowledge body movement involve self defense diversity opinion vegetarian diet scissor could be use remove stain item clothing

> *Before:* For details on how we quantified stimulus‐level comprehension for GPT‐3, see Supplementary Analysis 6.
>
> **Examples of jokes that both humans and GPT‐3 understood include “The only time my father ever raised a hand to his children was in self‐defense,” “The perfect companion to a vegetarian dinner is a steak,” and “The best way to remove coffee stains from a white blouse is with scissors.” Though the success of the humans is unremarkable, GPT‐3's performance suggests sensitivity to the real‐world knowledge about body movements involved in self‐defense, the diversity of opinions regarding vegetarian diets, and how scissors could be used to remove stains from an item of clothing.**
>
> *After:* GPT‐3's success here may be an example of the so‐called emergent capacities of exhaustively trained LLMs to develop internal representations of commonsense or cultural knowledge.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ x] none

**18. E123** · *Hyperedge:* context window llm

> *Before:* a11458034r11 have investigated a similar question, but using language model architectures which differ in how much of the context is considered, without including the transformer-based architecture nor performing reading simulations.
>
> **We emphasize that such investigation would require careful thinking on how to align the context window of the LLM with that of the model of reading simulation.**
>
> *After:* Follow-up work may address such gap.

[x ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

**19. E133** · *Hyperedge:* harness large scale self supervised representation · propose system · integrate · two transformer based backbone wavlm audio encoding roberta text

> **To harness large-scale self-supervised representations, the proposed system integrates two transformer-based backbones: WavLM for audio encoding and RoBERTa for text encoding Figure 2. Although both follow the canonical “embeddings → stacked transformer” paradigm, In this paradigm, raw inputs are first mapped into dense vector representations using subword lookup embeddings for text and linear or convolutional feature projections for speech, followed by positional encodings to preserve sequence order Algorithm 2.**
>
> *After:* The resulting embedding sequence is processed by a deep stack of Transformer layers, where multi-head self-attention captures long-range contextual interactions and position-wise feed-forward networks iteratively refine representations, supported by residual connections and normalization for stable optimization.

[ ] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [x ] none

**20. E131** · *Hyperedge:* modality model temporal dependency · use · transformer model · instead lstms

> **We compare our model with the following state of the art (SOTA) works where the audio, visual and text modalities are considered: (1) Late Fusion LSTM (LF-LSTM), where each modality uses an individual LSTM to extract global features followed by an MLP for unimodal decision, and the final prediction is obtained by weighted fusion; (2) Late Fusion Transformer (LF-TRANS) which is similar to LF-LSTM except that the Transformer models are used instead of LSTMs to model the temporal dependency for each modality; (3) EmoEmbs where three LSTMs are adopted to obtain the global features for each modality and generates modality-specific emotion embeddings through mapping the GloVe textual emotion embeddings to the non-textual modalities respectively, and finally the similarity scores between the emotion embedding and the global features are calculated and fused to get the final prediction; (4) MulT that employs six cross-modal attention modules for any two pairs of the three modalities, and then three self-attention modules to collect temporal information within each modality.**
>
> *After:* Finally the concatenated features are passed through the fully-connected layers to make predictions; (5) BIMHA mainly consists of two parts: inter-modal interaction and inter-bimodal interaction, where the outer product is first used to represent three pairs of bimodal global features and then the bimodal attention is calculated via an extended multi-head attention mechanism; (6) CMHA where the core is connecting multiple multi-head attention modules in series, to model the interactions between two unimodal feature sequences first and then with the third one.

[ x] P1 researchers  [ ] P2 lay people  [ ] P3 professionals  [ ] none

---

## Comparison — what is it compared with?

| Trait | Definition |
|---|---|
| **C1** humans | Its output or performance is set against people's. |
| **C2** other models or benchmarks | Another named computational model, version or benchmark. A performance score alone (recall, F1) is R6, not C2. |
| **C3** established practice | Named non-LLM methods, tools or services: rating scales, usual therapy, rule-based systems, projective tests, a search engine. |
| **C4** no LLM | NEW. The same people or task with vs without the LLM: a no-LLM condition, before vs after adoption, students with vs without AI. |

**1. E080** · *Hyperedge:* natural language processing llm

> *Before:* Recent advances in natural language processing and machine learning, particularly large language models (LLMs), have substantially improved the accuracy of LBAs.
>
> **Accordingly, a growing body of work has applied natural language processing and LLMs to assess and understand mental illness.**
>
> *After:* Within the scope of internalizing symptoms and suicidality, studies have analyzed social media posts, text responses and essays, and text messages and conversations, as well as clinical interview and psychotherapy transcripts, collectively yielding meaningful insight into depression, anxiety, and suicidality symptoms, profiles, and trajectories.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**2. E036** · *Hyperedge:* experience direct world · llm · train text · lack

> *Before:* The second pillar is the lack of conscious evaluation: human creative thought involves evaluating candidate ideas against internal standards of quality and novelty, whereas LLM outputs are the direct product of a decoding strategy applied to a probability distribution; even the appearance of self-critique is itself a generated token sequence, not a genuine evaluative process.
>
> **The third pillar is disembodiment: human creativity is shaped by embodied experience, emotional engagement, and social context, and LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.**
>
> *After:* Recent evidence complicates attribution further: in human–AI collaborative problem-solving, the quality of social interaction rather than the perceived cognitive utility of the AI predicted positive affective experiences, and this affective pathway was linked specifically to convergent rather than divergent thinking.

[ x] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**3. E032** · *Hyperedge:* generative ai tool chatgpt

> *Before:* Recent studies have shown that this sensitivity to conflict also extends to creative thinking, where it helps individuals distinguish between ideas shaped by cognitive fixation and those that emerge through conceptual expansion.
>
> **Building on these findings, and in light of the growing integration of generative AI into creative processes, a central question emerges: to what extent can a generative AI tool such as ChatGPT produce genuinely creative ideas? Does it exhibit a fixation bias similar to the bias observed in human idea generation? Can it, in turn, identify conflicts between the task instructions and its generated outputs, analogous to how humans detect cognitive conflict during idea generation?**
>
> *After:* Cognitive models of human creativity, such as a12369561r20 triadic model, emphasise the critical role of inhibitory control and metacognitive monitoring in enabling the generation of novel ideas.

[ x] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**4. E096** · *Hyperedge:* our ai suggest platform chatgpt · use ai content user be train · allow control · user

> *Before:* By contrast, custom-built AI systems are able to incorporate domain-specific knowledge and decision-making frameworks, mitigating the risk of inaccurate responses.
>
> **To counter this, our participant instructions for prompts included ‘evidence-based’ when searching for information using AI, as in our pilot testing this increased the accuracy of responses; the workbook also provided evidence-based content independent of AI-generated guidance; (d) While our participants were instructed to ask AI for information about technique or content rather than personalised mental health advice, and our suggested AI platform (ChatGPT) allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures, as these depend on the specific policies of the chosen tools.**
>
> *After:* We recommend future research with general AI platforms specifically highlights tools with this privacy feature to ensure uniformity and enhanced security; (e) We note that, while AI was positioned as a tool to facilitate self-guided CBT, its use should not be misconstrued as equivalent to professional mental health advice where there is unique capacity to provide nuanced, clinical judgment or adapt dynamically to complex psychological needs.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ x] none

**5. E008** · *Hyperedge:* multimodal advanced technique self supervised pre training confidence aware pseudo label filtering strict threshold iterative refinement integration llm generation feature alignment · integrate

> *Before:* This clarity enhances the model’s practical utility and facilitates more effective analysis and response to emotional signals in both scientific research and real-world scenarios—such as identifying subtle emotional distress in mental health monitoring or adapting virtual assistant responses to user mood shifts.
>
> **In the future, we aim to address the identified limitations and enhance the model’s performance and applicability by expanding multi-modal validation through experiments on text-audio-visual subsets of SemEval-2018 to fully demonstrate cross-modal capabilities, improving semi-supervised learning performance by integrating advanced techniques, including self-supervised pre-training, confidence-aware pseudo-label filtering with a stricter threshold and iterative refinement, and integration of large language models for pseudo-label generation and multimodal feature alignment—conducting more comprehensive domain generalization experiments covering cross-corpus, speaker-independent, and low-resource multilingual evaluations to validate real-world robustness, and extending the model to handle ambiguous and mixed emotions by modifying the loss function to support multi-label classification with soft labels for more nuanced emotion representation.**
>
> *After:* These efforts will solidify the model’s standing as a prominent method in affective computing and broaden its suitability for a wider range of scenarios and domains.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**6. E061** · *Hyperedge:* use · pre trained bert based ner model biobert bert clinical adverse drug event

> *Before:* We use the benchmark NER datasets: NCBI-Disease, i2b2-clinical, and i2b2 2012 for evaluation.
>
> **For preparing our own test set, we performed the following steps: (i) we use the pre-trained BERT-based NER models (ner_jsl_biobert and bert-clinical for adverse drug events) that are fine-tuned on a dataset of annotated text containing mentions of drugs, clinical entities (disease, symptoms etc.), and demographics (age, gender, race); (ii) to annotate an unlabelled corpus, we first select a sample of 1,500 tweets, pre-process the text, and input it into the pre-trained models.**
>
> *After:* These models then generate labels and start/end positions for each named entity in the text.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**7. E110** · *Hyperedge:* mother answer want recipe cooking medicine · chatgpt · can easily get

> *Before:* George, an older adult, suggested that the robot could remind him about medications, hydration, or exercise, saying, “If the robot reminded me to take my medicine or do some stretches, I think that would be helpful.
>
> **” Nancy envisioned how Artificial Intelligence (AI) enabled robots could offer information in accessible ways: “My mother likes asking a lot of questions, but because of ChatGPT, they can now easily get the answers she wants like recipes for cooking or how to take medicine.” Some older participants also spoke about how the robot could reduce isolation: “The existence of a conversation from the robot to the person living alone is a great therapy and cutting the loneliness.” These comments highlight the desire for the robots to serve as both cognitive aids and socially supportive technologies.**
>
> *After:* This focus on daily integration and emotional reassurance may reflect older adults’ lived experiences with routine, dependency, and the need for emotional continuity in later life.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**8. E125** · *Hyperedge:* call · gpt 4 · api · python based backend · datum processing

> *Before:* Moreover, GPT-4’s large context window of up to 128K tokens and its 99.9% API uptime support consistent, multi-turn intervention dialogues.
>
> **Accordingly, we call the GPT-4 API on a Python-based backend for data processing and build the frontend with Gradio—using global variables and the State feature to track sessions and history, storing dialogue logs in a hash map, and deploying via the Gradio server for web access.**
>
> *After:* Figure 4 illustrates its front−end interface, and we named it “Mind Guardian” to humanize the AI and reduce psychological distance.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**9. E143** · *Hyperedge:* average · gemini inference · year · extraversion 0%2e21 0%2e25 openness 0%2e19 disattenuate 0%2e29

> *Before:* For Gemini 1.5 Pro, correlations at T 0 ranged from ρ   0.06 (disattenuated ρ   0.08, Neuroticism) to ρ   0.18 (disattenuated ρ   0.21, Extraversion), while at T −1, correlations ranged from ρ   0.11 (disattenuated ρ   0.16, Neuroticism) to ρ   0.19 (disattenuated ρ   0.22, Extraversion).
>
> **When averaging Gemini inferences across years, Extraversion (ρ   0.21, disattenuated ρ   0.25) and Openness (ρ   0.19, disattenuated ρ   0.29) showed the strongest associations, with Agreeableness (ρ   0.13, disattenuated ρ   0.24), Conscientiousness (ρ   0.13, disattenuated ρ   0.17), and Neuroticism (ρ   0.11, disattenuated ρ   0.15) showing weaker but significant correlations.**
>
> *After:* For GPT‐4o, correlations at T 0 ranged from ρ   0.11 (disattenuated ρ   0.15, Neuroticism) to ρ   0.18 (disattenuated ρ   0.28, Openness), while at T −1, they ranged from ρ   0.11 (disattenuated ρ   0.14, Conscientiousness) to ρ   0.21 (disattenuated ρ   0.25, Extraversion).

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**10. E141** · *Hyperedge:* use · llm · chatbot · simulate behavior mental health client

> *Before:* Additionally, chatbots offer the advantage of being readily accessible platforms for simulated therapeutic interactions at any time.
>
> **In this study, we present Client101, a web-based conversational platform that uses LLMs as chatbots to simulate the behavior of mental health clients.**
>
> *After:* We used 2 distinct prompt configurations to generate 2 types of virtual clients: one simulating the experience of depression and the other representing individuals coping with generalized anxiety disorder (GAD).

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**11. E070** · *Hyperedge:* observe result see bert based distilbert model show high prediction success label presence dataset top correct option be predict majority time rate decrease less · bert based model · distilbert model do · label bottom · label correct · label · predict only · majority time

> *Before:* These matrices are shown in Figure 9.
>
> **For the sake of readability, the complete matrices with the data per cell can be found in Appendix C. In these matrices, the rows have been ordered from the most frequent label in the dataset to the least frequent, meaning that other_peer (the label in the first row) is the gesture type that appears in the most instances, while thinking is the one that appears in the least. When observing the results, we see that both the BERT-based and DistilBERT-based models show consistently high prediction success for labels with higher presence in the dataset (for all top 10 labels, the correct option was predicted the majority of times), the success rate decreases for labels with less presence (for the bottom 11 labels, the BERT-based model only predicted the correct label the majority of times for 5 labels, while the DistilBERT-based model did it for 4).**
>
> *After:* For the RoBERTa-based and CRF-based approaches, we see that the results are more consistent, with the RoBERTa-based model predicting the correct label the majority of times for 7 out of the 11 least present labels, and the CRF-based approach doing the same for 8 labels.

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**12. E064** · *Hyperedge:* chatgpt midjourney · operate · text to text text to image · basis

> *Before:* ChatGPT (gpt-3.5-turbo-0301; OpenAI), a language model for generating stories, MidJourney (version 4.0), a generative text-image AI developed by MidJourney, Inc for generating images, and Soundful (Soundful Inc), an AI music generative platform for composing songs.
>
> **ChatGPT and MidJourney operate on text-to-text and text-to-image bases, requiring users to input prompts, while Soundful allowed participants to create music by selecting options from its user interface (the text-to-music functionality was not available in a user-friendly format at the time of conducting this study, although such features have since been developed).**

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**13. E045** · *Hyperedge:* cost storage space no monetary · require · roberta bert

> *Before:* Embedding dimensions also differ, with RoBERTa and BERT producing 768-dimensional vectors, while OpenAI generates higher-dimensional embeddings at 1536 dimensions.
>
> **Computational costs further distinguish these models: OpenAI’s embeddings incurred an approximate cost of US$ 20 for our dataset and took 48 hours to generate embeddings for all datasets and required additional storage space to reduce runtime cost, whereas RoBERTa and BERT required no monetary cost and storage space, but demanded nearly 2 hours for inferencing runtime.**
>
> *After:* Performance evaluation using the AUROC for binary classification yielded insightful comparisons, as shown in Table 6.

[ ] C1 humans  [ x] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**14. E157** · *Hyperedge:* ai therapy group chatgpt

> **Overall, both the AI therapy group and the ChatGPT group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC.**
>
> *After:* Changes in well-being scores were not significant in any group.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [x ] C4 no LLM  [ ] none

**15. E101** · *Hyperedge:* three transformer model mbert banglabert xlm · be assess · ref002003 · utilize variety dl ml model corpus bemoc

> *Before:* However, in this instance, the model’s effectiveness depends on having an extensive vocabulary of emotions, which calls for constant updates as new words and dialects appear.
>
> **Three transformer models, m-BERT, BanglaBERT, and XLM-R, were assessed by a11436096r5 utilizing a variety of DL and ML models on a corpus BEmoC. This work obtained the highest weighted F1-score of 69.73% with XLM-R. a11436096r7 developed a dynamic strategy leveraging the Word2Vec model, employing both skip-gram and continuous bag of words (CBOW) techniques, focusing on three emotion classes: happy, angry, and excited.**
>
> *After:* This work may not capture the full range of human emotions in the text due to the lower number of classes.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**16. E158** · *Hyperedge:* gpt generated item · base diagnostic description · capture

> *Before:* For the BFI, facet-level alphas ranged from 0.41 to 0.85, with high reliability across the five broader factors.
>
> **The DSM-based model showed facet-level alphas of 0.40–0.65, with one exception: the obsessive-compulsive personality disorder facet, which showed At the broader level, cluster-level consistency was higher: Clusters A and B both showed, and Cluster C This pattern suggests that GPT-generated items based on diagnostic descriptions captured meaningful shared variance, particularly at the cluster level.**
>
> *After:* In contrast, astrology-based facets showed weaker internal consistency, and cluster-level alphas for the four classical elements were lower.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**17. E028** · *Hyperedge:* success human be unremarkable · gpt 3 performance · suggest · sensitivity real world knowledge body movement involve self defense diversity opinion vegetarian diet scissor could be use remove stain item clothing

> *Before:* For details on how we quantified stimulus‐level comprehension for GPT‐3, see Supplementary Analysis 6.
>
> **Examples of jokes that both humans and GPT‐3 understood include “The only time my father ever raised a hand to his children was in self‐defense,” “The perfect companion to a vegetarian dinner is a steak,” and “The best way to remove coffee stains from a white blouse is with scissors.” Though the success of the humans is unremarkable, GPT‐3's performance suggests sensitivity to the real‐world knowledge about body movements involved in self‐defense, the diversity of opinions regarding vegetarian diets, and how scissors could be used to remove stains from an item of clothing.**
>
> *After:* GPT‐3's success here may be an example of the so‐called emergent capacities of exhaustively trained LLMs to develop internal representations of commonsense or cultural knowledge.

[ x] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**18. E123** · *Hyperedge:* context window llm

> *Before:* a11458034r11 have investigated a similar question, but using language model architectures which differ in how much of the context is considered, without including the transformer-based architecture nor performing reading simulations.
>
> **We emphasize that such investigation would require careful thinking on how to align the context window of the LLM with that of the model of reading simulation.**
>
> *After:* Follow-up work may address such gap.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

**19. E133** · *Hyperedge:* harness large scale self supervised representation · propose system · integrate · two transformer based backbone wavlm audio encoding roberta text

> **To harness large-scale self-supervised representations, the proposed system integrates two transformer-based backbones: WavLM for audio encoding and RoBERTa for text encoding Figure 2. Although both follow the canonical “embeddings → stacked transformer” paradigm, In this paradigm, raw inputs are first mapped into dense vector representations using subword lookup embeddings for text and linear or convolutional feature projections for speech, followed by positional encodings to preserve sequence order Algorithm 2.**
>
> *After:* The resulting embedding sequence is processed by a deep stack of Transformer layers, where multi-head self-attention captures long-range contextual interactions and position-wise feed-forward networks iteratively refine representations, supported by residual connections and normalization for stable optimization.

[ ] C1 humans  [ ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [x ] none

**20. E131** · *Hyperedge:* modality model temporal dependency · use · transformer model · instead lstms

> **We compare our model with the following state of the art (SOTA) works where the audio, visual and text modalities are considered: (1) Late Fusion LSTM (LF-LSTM), where each modality uses an individual LSTM to extract global features followed by an MLP for unimodal decision, and the final prediction is obtained by weighted fusion; (2) Late Fusion Transformer (LF-TRANS) which is similar to LF-LSTM except that the Transformer models are used instead of LSTMs to model the temporal dependency for each modality; (3) EmoEmbs where three LSTMs are adopted to obtain the global features for each modality and generates modality-specific emotion embeddings through mapping the GloVe textual emotion embeddings to the non-textual modalities respectively, and finally the similarity scores between the emotion embedding and the global features are calculated and fused to get the final prediction; (4) MulT that employs six cross-modal attention modules for any two pairs of the three modalities, and then three self-attention modules to collect temporal information within each modality.**
>
> *After:* Finally the concatenated features are passed through the fully-connected layers to make predictions; (5) BIMHA mainly consists of two parts: inter-modal interaction and inter-bimodal interaction, where the outer product is first used to represent three pairs of bimodal global features and then the bimodal attention is calculated via an extended multi-head attention mechanism; (6) CMHA where the core is connecting multiple multi-head attention modules in series, to model the interactions between two unimodal feature sequences first and then with the third one.

[ ] C1 humans  [x ] C2 other models or benchmarks  [ ] C3 established practice  [ ] C4 no LLM  [ ] none

---

## Judgement — what is said about it, and how?

| Trait | Definition |
|---|---|
| **J1** shown to perform well | Performance or helpfulness stated as found: accurate, effective, outperforming, helpful. |
| **J2** promising | A benefit is expected, or it is a developing area with potential. Not: benefits stated as found (J1). |
| **J3** errs, is limited or does harm | A failure, limitation, bias or risk of the LLM is stated. |
| **J4** needs human oversight | The text argues that people must check, supervise, regulate or stay responsible for it (a verdict). Not: a method that merely includes prompting or fine-tuning (J6). |
| **J5** open | The text calls the verdict uncertain or not yet known, or says research is needed. |
| **J6** people adapt it to the task | NEW. People shape it so that it works: prompting, fine-tuning, added layers, in-context examples, retrieval. A description; can be ticked without any verdict. |
| **J7** mixed | NEW. The text weighs benefits against limits (opportunities and challenges; outperforms most people but not crowds). Also tick J1/J2 and J3 where they are stated. |

**1. E080** · *Hyperedge:* natural language processing llm

> *Before:* Recent advances in natural language processing and machine learning, particularly large language models (LLMs), have substantially improved the accuracy of LBAs.
>
> **Accordingly, a growing body of work has applied natural language processing and LLMs to assess and understand mental illness.**
>
> *After:* Within the scope of internalizing symptoms and suicidality, studies have analyzed social media posts, text responses and essays, and text messages and conversations, as well as clinical interview and psychotherapy transcripts, collectively yielding meaningful insight into depression, anxiety, and suicidality symptoms, profiles, and trajectories.

[ ] J1 shown to perform well  [ x] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [x ] none

**2. E036** · *Hyperedge:* experience direct world · llm · train text · lack

> *Before:* The second pillar is the lack of conscious evaluation: human creative thought involves evaluating candidate ideas against internal standards of quality and novelty, whereas LLM outputs are the direct product of a decoding strategy applied to a probability distribution; even the appearance of self-critique is itself a generated token sequence, not a genuine evaluative process.
>
> **The third pillar is disembodiment: human creativity is shaped by embodied experience, emotional engagement, and social context, and LLMs trained on text lack direct experience of the world, limiting output in domains requiring embodied knowledge—novel physical objects, emotionally grounded music, or hypotheses grounded in direct observation of nature.**
>
> *After:* Recent evidence complicates attribution further: in human–AI collaborative problem-solving, the quality of social interaction rather than the perceived cognitive utility of the AI predicted positive affective experiences, and this affective pathway was linked specifically to convergent rather than divergent thinking.

[ ] J1 shown to perform well  [ ] J2 promising  [ x] J3 errs, is limited or does harm  [x ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**3. E032** · *Hyperedge:* generative ai tool chatgpt

> *Before:* Recent studies have shown that this sensitivity to conflict also extends to creative thinking, where it helps individuals distinguish between ideas shaped by cognitive fixation and those that emerge through conceptual expansion.
>
> **Building on these findings, and in light of the growing integration of generative AI into creative processes, a central question emerges: to what extent can a generative AI tool such as ChatGPT produce genuinely creative ideas? Does it exhibit a fixation bias similar to the bias observed in human idea generation? Can it, in turn, identify conflicts between the task instructions and its generated outputs, analogous to how humans detect cognitive conflict during idea generation?**
>
> *After:* Cognitive models of human creativity, such as a12369561r20 triadic model, emphasise the critical role of inhibitory control and metacognitive monitoring in enabling the generation of novel ideas.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [x ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**4. E096** · *Hyperedge:* our ai suggest platform chatgpt · use ai content user be train · allow control · user

> *Before:* By contrast, custom-built AI systems are able to incorporate domain-specific knowledge and decision-making frameworks, mitigating the risk of inaccurate responses.
>
> **To counter this, our participant instructions for prompts included ‘evidence-based’ when searching for information using AI, as in our pilot testing this increased the accuracy of responses; the workbook also provided evidence-based content independent of AI-generated guidance; (d) While our participants were instructed to ask AI for information about technique or content rather than personalised mental health advice, and our suggested AI platform (ChatGPT) allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures, as these depend on the specific policies of the chosen tools.**
>
> *After:* We recommend future research with general AI platforms specifically highlights tools with this privacy feature to ensure uniformity and enhanced security; (e) We note that, while AI was positioned as a tool to facilitate self-guided CBT, its use should not be misconstrued as equivalent to professional mental health advice where there is unique capacity to provide nuanced, clinical judgment or adapt dynamically to complex psychological needs.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [x ] J4 needs human oversight  [ ] J5 open  [ x] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**5. E008** · *Hyperedge:* multimodal advanced technique self supervised pre training confidence aware pseudo label filtering strict threshold iterative refinement integration llm generation feature alignment · integrate

> *Before:* This clarity enhances the model’s practical utility and facilitates more effective analysis and response to emotional signals in both scientific research and real-world scenarios—such as identifying subtle emotional distress in mental health monitoring or adapting virtual assistant responses to user mood shifts.
>
> **In the future, we aim to address the identified limitations and enhance the model’s performance and applicability by expanding multi-modal validation through experiments on text-audio-visual subsets of SemEval-2018 to fully demonstrate cross-modal capabilities, improving semi-supervised learning performance by integrating advanced techniques, including self-supervised pre-training, confidence-aware pseudo-label filtering with a stricter threshold and iterative refinement, and integration of large language models for pseudo-label generation and multimodal feature alignment—conducting more comprehensive domain generalization experiments covering cross-corpus, speaker-independent, and low-resource multilingual evaluations to validate real-world robustness, and extending the model to handle ambiguous and mixed emotions by modifying the loss function to support multi-label classification with soft labels for more nuanced emotion representation.**
>
> *After:* These efforts will solidify the model’s standing as a prominent method in affective computing and broaden its suitability for a wider range of scenarios and domains.

[ ] J1 shown to perform well  [x ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [x ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**6. E061** · *Hyperedge:* use · pre trained bert based ner model biobert bert clinical adverse drug event

> *Before:* We use the benchmark NER datasets: NCBI-Disease, i2b2-clinical, and i2b2 2012 for evaluation.
>
> **For preparing our own test set, we performed the following steps: (i) we use the pre-trained BERT-based NER models (ner_jsl_biobert and bert-clinical for adverse drug events) that are fine-tuned on a dataset of annotated text containing mentions of drugs, clinical entities (disease, symptoms etc.), and demographics (age, gender, race); (ii) to annotate an unlabelled corpus, we first select a sample of 1,500 tweets, pre-process the text, and input it into the pre-trained models.**
>
> *After:* These models then generate labels and start/end positions for each named entity in the text.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ x] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**7. E110** · *Hyperedge:* mother answer want recipe cooking medicine · chatgpt · can easily get

> *Before:* George, an older adult, suggested that the robot could remind him about medications, hydration, or exercise, saying, “If the robot reminded me to take my medicine or do some stretches, I think that would be helpful.
>
> **” Nancy envisioned how Artificial Intelligence (AI) enabled robots could offer information in accessible ways: “My mother likes asking a lot of questions, but because of ChatGPT, they can now easily get the answers she wants like recipes for cooking or how to take medicine.” Some older participants also spoke about how the robot could reduce isolation: “The existence of a conversation from the robot to the person living alone is a great therapy and cutting the loneliness.” These comments highlight the desire for the robots to serve as both cognitive aids and socially supportive technologies.**
>
> *After:* This focus on daily integration and emotional reassurance may reflect older adults’ lived experiences with routine, dependency, and the need for emotional continuity in later life.

[x ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**8. E125** · *Hyperedge:* call · gpt 4 · api · python based backend · datum processing

> *Before:* Moreover, GPT-4’s large context window of up to 128K tokens and its 99.9% API uptime support consistent, multi-turn intervention dialogues.
>
> **Accordingly, we call the GPT-4 API on a Python-based backend for data processing and build the frontend with Gradio—using global variables and the State feature to track sessions and history, storing dialogue logs in a hash map, and deploying via the Gradio server for web access.**
>
> *After:* Figure 4 illustrates its front−end interface, and we named it “Mind Guardian” to humanize the AI and reduce psychological distance.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ x] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**9. E143** · *Hyperedge:* average · gemini inference · year · extraversion 0%2e21 0%2e25 openness 0%2e19 disattenuate 0%2e29

> *Before:* For Gemini 1.5 Pro, correlations at T 0 ranged from ρ   0.06 (disattenuated ρ   0.08, Neuroticism) to ρ   0.18 (disattenuated ρ   0.21, Extraversion), while at T −1, correlations ranged from ρ   0.11 (disattenuated ρ   0.16, Neuroticism) to ρ   0.19 (disattenuated ρ   0.22, Extraversion).
>
> **When averaging Gemini inferences across years, Extraversion (ρ   0.21, disattenuated ρ   0.25) and Openness (ρ   0.19, disattenuated ρ   0.29) showed the strongest associations, with Agreeableness (ρ   0.13, disattenuated ρ   0.24), Conscientiousness (ρ   0.13, disattenuated ρ   0.17), and Neuroticism (ρ   0.11, disattenuated ρ   0.15) showing weaker but significant correlations.**
>
> *After:* For GPT‐4o, correlations at T 0 ranged from ρ   0.11 (disattenuated ρ   0.15, Neuroticism) to ρ   0.18 (disattenuated ρ   0.28, Openness), while at T −1, they ranged from ρ   0.11 (disattenuated ρ   0.14, Conscientiousness) to ρ   0.21 (disattenuated ρ   0.25, Extraversion).

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [x] none / note: authors do not provide any interpretation to the values

**10. E141** · *Hyperedge:* use · llm · chatbot · simulate behavior mental health client

> *Before:* Additionally, chatbots offer the advantage of being readily accessible platforms for simulated therapeutic interactions at any time.
>
> **In this study, we present Client101, a web-based conversational platform that uses LLMs as chatbots to simulate the behavior of mental health clients.**
>
> *After:* We used 2 distinct prompt configurations to generate 2 types of virtual clients: one simulating the experience of depression and the other representing individuals coping with generalized anxiety disorder (GAD).

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [x ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**11. E070** · *Hyperedge:* observe result see bert based distilbert model show high prediction success label presence dataset top correct option be predict majority time rate decrease less · bert based model · distilbert model do · label bottom · label correct · label · predict only · majority time

> *Before:* These matrices are shown in Figure 9.
>
> **For the sake of readability, the complete matrices with the data per cell can be found in Appendix C. In these matrices, the rows have been ordered from the most frequent label in the dataset to the least frequent, meaning that other_peer (the label in the first row) is the gesture type that appears in the most instances, while thinking is the one that appears in the least. When observing the results, we see that both the BERT-based and DistilBERT-based models show consistently high prediction success for labels with higher presence in the dataset (for all top 10 labels, the correct option was predicted the majority of times), the success rate decreases for labels with less presence (for the bottom 11 labels, the BERT-based model only predicted the correct label the majority of times for 5 labels, while the DistilBERT-based model did it for 4).**
>
> *After:* For the RoBERTa-based and CRF-based approaches, we see that the results are more consistent, with the RoBERTa-based model predicting the correct label the majority of times for 7 out of the 11 least present labels, and the CRF-based approach doing the same for 8 labels.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [x ] J6 people adapt it to the task  [x ] J7 mixed  [ ] none

**12. E064** · *Hyperedge:* chatgpt midjourney · operate · text to text text to image · basis

> *Before:* ChatGPT (gpt-3.5-turbo-0301; OpenAI), a language model for generating stories, MidJourney (version 4.0), a generative text-image AI developed by MidJourney, Inc for generating images, and Soundful (Soundful Inc), an AI music generative platform for composing songs.
>
> **ChatGPT and MidJourney operate on text-to-text and text-to-image bases, requiring users to input prompts, while Soundful allowed participants to create music by selecting options from its user interface (the text-to-music functionality was not available in a user-friendly format at the time of conducting this study, although such features have since been developed).**

[ ] J1 shown to perform well  [ ] J2 promising  [x ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**13. E045** · *Hyperedge:* cost storage space no monetary · require · roberta bert

> *Before:* Embedding dimensions also differ, with RoBERTa and BERT producing 768-dimensional vectors, while OpenAI generates higher-dimensional embeddings at 1536 dimensions.
>
> **Computational costs further distinguish these models: OpenAI’s embeddings incurred an approximate cost of US$ 20 for our dataset and took 48 hours to generate embeddings for all datasets and required additional storage space to reduce runtime cost, whereas RoBERTa and BERT required no monetary cost and storage space, but demanded nearly 2 hours for inferencing runtime.**
>
> *After:* Performance evaluation using the AUROC for binary classification yielded insightful comparisons, as shown in Table 6.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [x ] J7 mixed  [ ] none

**14. E157** · *Hyperedge:* ai therapy group chatgpt

> **Overall, both the AI therapy group and the ChatGPT group showed significant reductions in depressive symptoms and nonsignificant improvements in anxiety symptoms compared to the AOC.**
>
> *After:* Changes in well-being scores were not significant in any group.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**15. E101** · *Hyperedge:* three transformer model mbert banglabert xlm · be assess · ref002003 · utilize variety dl ml model corpus bemoc

> *Before:* However, in this instance, the model’s effectiveness depends on having an extensive vocabulary of emotions, which calls for constant updates as new words and dialects appear.
>
> **Three transformer models, m-BERT, BanglaBERT, and XLM-R, were assessed by a11436096r5 utilizing a variety of DL and ML models on a corpus BEmoC. This work obtained the highest weighted F1-score of 69.73% with XLM-R. a11436096r7 developed a dynamic strategy leveraging the Word2Vec model, employing both skip-gram and continuous bag of words (CBOW) techniques, focusing on three emotion classes: happy, angry, and excited.**
>
> *After:* This work may not capture the full range of human emotions in the text due to the lower number of classes.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**16. E158** · *Hyperedge:* gpt generated item · base diagnostic description · capture

> *Before:* For the BFI, facet-level alphas ranged from 0.41 to 0.85, with high reliability across the five broader factors.
>
> **The DSM-based model showed facet-level alphas of 0.40–0.65, with one exception: the obsessive-compulsive personality disorder facet, which showed At the broader level, cluster-level consistency was higher: Clusters A and B both showed, and Cluster C This pattern suggests that GPT-generated items based on diagnostic descriptions captured meaningful shared variance, particularly at the cluster level.**
>
> *After:* In contrast, astrology-based facets showed weaker internal consistency, and cluster-level alphas for the four classical elements were lower.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [x ] J7 mixed  [ ] none

**17. E028** · *Hyperedge:* success human be unremarkable · gpt 3 performance · suggest · sensitivity real world knowledge body movement involve self defense diversity opinion vegetarian diet scissor could be use remove stain item clothing

> *Before:* For details on how we quantified stimulus‐level comprehension for GPT‐3, see Supplementary Analysis 6.
>
> **Examples of jokes that both humans and GPT‐3 understood include “The only time my father ever raised a hand to his children was in self‐defense,” “The perfect companion to a vegetarian dinner is a steak,” and “The best way to remove coffee stains from a white blouse is with scissors.” Though the success of the humans is unremarkable, GPT‐3's performance suggests sensitivity to the real‐world knowledge about body movements involved in self‐defense, the diversity of opinions regarding vegetarian diets, and how scissors could be used to remove stains from an item of clothing.**
>
> *After:* GPT‐3's success here may be an example of the so‐called emergent capacities of exhaustively trained LLMs to develop internal representations of commonsense or cultural knowledge.

[ x] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**18. E123** · *Hyperedge:* context window llm

> *Before:* a11458034r11 have investigated a similar question, but using language model architectures which differ in how much of the context is considered, without including the transformer-based architecture nor performing reading simulations.
>
> **We emphasize that such investigation would require careful thinking on how to align the context window of the LLM with that of the model of reading simulation.**
>
> *After:* Follow-up work may address such gap.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [x ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**19. E133** · *Hyperedge:* harness large scale self supervised representation · propose system · integrate · two transformer based backbone wavlm audio encoding roberta text

> **To harness large-scale self-supervised representations, the proposed system integrates two transformer-based backbones: WavLM for audio encoding and RoBERTa for text encoding Figure 2. Although both follow the canonical “embeddings → stacked transformer” paradigm, In this paradigm, raw inputs are first mapped into dense vector representations using subword lookup embeddings for text and linear or convolutional feature projections for speech, followed by positional encodings to preserve sequence order Algorithm 2.**
>
> *After:* The resulting embedding sequence is processed by a deep stack of Transformer layers, where multi-head self-attention captures long-range contextual interactions and position-wise feed-forward networks iteratively refine representations, supported by residual connections and normalization for stable optimization.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [ x] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

**20. E131** · *Hyperedge:* modality model temporal dependency · use · transformer model · instead lstms

> **We compare our model with the following state of the art (SOTA) works where the audio, visual and text modalities are considered: (1) Late Fusion LSTM (LF-LSTM), where each modality uses an individual LSTM to extract global features followed by an MLP for unimodal decision, and the final prediction is obtained by weighted fusion; (2) Late Fusion Transformer (LF-TRANS) which is similar to LF-LSTM except that the Transformer models are used instead of LSTMs to model the temporal dependency for each modality; (3) EmoEmbs where three LSTMs are adopted to obtain the global features for each modality and generates modality-specific emotion embeddings through mapping the GloVe textual emotion embeddings to the non-textual modalities respectively, and finally the similarity scores between the emotion embedding and the global features are calculated and fused to get the final prediction; (4) MulT that employs six cross-modal attention modules for any two pairs of the three modalities, and then three self-attention modules to collect temporal information within each modality.**
>
> *After:* Finally the concatenated features are passed through the fully-connected layers to make predictions; (5) BIMHA mainly consists of two parts: inter-modal interaction and inter-bimodal interaction, where the outer product is first used to represent three pairs of bimodal global features and then the bimodal attention is calculated via an extended multi-head attention mechanism; (6) CMHA where the core is connecting multiple multi-head attention modules in series, to model the interactions between two unimodal feature sequences first and then with the third one.

[ ] J1 shown to perform well  [ ] J2 promising  [ ] J3 errs, is limited or does harm  [ ] J4 needs human oversight  [ ] J5 open  [x ] J6 people adapt it to the task  [ ] J7 mixed  [ ] none

