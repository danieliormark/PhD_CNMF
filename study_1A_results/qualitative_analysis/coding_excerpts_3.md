# Excerpts E081–E120 — coding form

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

### E081

**Hyperedge:** response · be speak · human empathizer one chatgpt voice option

> *Before:* Perhaps a less extreme variant of a similar question could be: How does the value of AI empathy change when exposed to it over time, in the context of repeated interactions43? The avoidance of AI empathy may decrease, as there is some evidence to suggest that previous positive exposure to AI can reduce aversion to it38.
>
> **Sentence:** It is also worth exploring variations in context regarding the nature of interaction itself. For example, how does empathy value change (for human or AI) if the responses are spoken by the human empathizer or one of the ChatGPT voice options? Or if the empathizer is embodied in some way (e.g., in the same room)? New possibilities for embedding real-time chatbot dialogs within survey paradigms may also afford immersive engagement and attempts to elicit empathetic reactions in real time.
>
> *After:* Further, as AI technology develops and changes, both in form (i.e., voice versus text) as well as simple model updating, it leads to questions regarding how its empathic abilities will differ in the future.

- Name: Chatgpt
- Role: speaking (producing) responses; changing empathy value
- People: users
- Comparison: -
- Judgement: -
- Note: the topic is apparently human-ai interaction and empathy to AI/llm interlocutors

---

### E082

**Hyperedge:** subject · ai llm gpt 4 · be integrate · application · improve becalm speech processing accuracy

> *Before:* Examples of the forms of communication with the BeCalm virtual human avatar: (a) voice and (b) chat.
>
> **Sentence:** After the 27th participant was enrolled, it became clear from participant feedback that the coding accuracy of the spoken responses of participants was inadequate, with 80% of participants noting that the VHA was unable to understand their spoken responses and six participants referring to this as “annoying” or “frustrating.” Therefore, between subjects 27 and 28, the AI large language model ChatGPT 4.0 was integrated into the application to improve its speech processing accuracy.
>
> *After:* We found no evidence of any impact of this change on symptom validation, only on the user experience (see BeCalm usability and acceptability results section).

- Name: llm gpt 4
- Role: being integrated into application; improving speech processing accuracy
- People: participants
- Comparison: VHA
- Judgement: positive: accuracy improvement was a presumed property of using gpt4
- Note: gpt 4 as a research tool

---

### E083

**Hyperedge:** llm based sud chatbot · should be regulate · medical device consumer tool

> *Before:* As a result, several specific regulatory gaps remain unaddressed.
>
> **Sentence:** These include: classification, as it remains unclear whether LLM-based SUD chatbots should be regulated as medical devices or consumer tools; privacy and secondary data use, given the lack of clear minimum standards for data storage, reuse, and transparency in anonymous AI-supported interventions; responsibility and liability, particularly when AI-generated advice is inaccurate or causes harm in non-clinical settings; post-deployment monitoring, including requirements for ongoing assessment of safety, bias, and performance; and safeguards for vulnerable and stigmatized populations, who face heightened risks when engaging with digital SUD tools.
>
> *After:* Together, these gaps highlight the need for more SUD-specific regulatory guidance that clarifies expectations around data governance, accountability, and ongoing oversight, while recognizing the role of anonymous digital tools in substance use support.

- Name: LLM-based SUD chatbots
- Role: LLM - being base for chatbot; being classified; being regulated
- People: -
- Comparison: -
- Judgement: more regulatory efforts and discussions around LLMs are required
- Note: -

---

### E084

**Hyperedge:** conclusion · gpt 5 mini accuracy · gpt 5 mini accuracy rmet mrmet outperform most human participant ability distribution · accuracy collective · can not match

> *Before:* An exploratory LLM Ensemble analysis combining four architecturally diverse models (GPT-5, GPT-5 mini, Gemini-2.5-Flash, Gemini-2.5-Pro) suggests that cross-architecture diversity provides modest improvement over single-model crowds, yet aggregation benefits still fall well short of bootstrapped human crowds, consistent with evidence that models trained on similar data exhibit correlated failure modes regardless of architectural differences (see Supplementary Tables S15–S17).
>
> **Sentence:** In conclusion, while GPT-5 mini’s accuracy on RMET and MRMET outperforms most human participants across the ability distribution, it cannot match the collective accuracy that emerges from aggregating diverse human judgments via plurality voting, where bootstrapped human crowds reached near-ceiling accuracy while bootstrapped AI crowds generated by GPT-5 mini plateaued well below. However, the path with the greatest promise is not a choice between human intuition and machine consistency; it is combining them.
>
> *After:* Our findings show that an augmented intelligence strategy, which combines human and AI predictions independently using plurality voting, achieves a level of accuracy that neither AI nor human crowds can reach alone.

- Name:  gpt 5 mini
- Role: outperforming human participants
- People: human participants 
- Comparison: with human participants on PMET and MRMET and plurality voting
- Judgement: outperforming humans on 2 benchmarks but inferior to humans for aggregating judgements via plurality voting; humans and LLMs should be combined
- Note: 

---

### E085

**Hyperedge:** integrate · capability llm · robotic affordance learn mapping

> *Before:* a11021771r3 analyzed the issue of language grounding more closely and proposed a strategy to achieve a high “accuracy, efficiency and generalization through the construction of simple, semantic goal representations within Markov decision processes.
>
> **Sentence:** ” a11021771r77 propose a method called “SayCan,” that integrates the capabilities of LLMs with robotic affordances (learned mappings that quantify the likelihood of a robot successfully executing specific actions given its current state) to better interpret and execute high-level textual instructions.
>
> *After:* Their approach seeks to bridge the gap between the knowledge embedded within LLMs and the practical constraints of physical environments.

- Name: LLM
- Role: interpreting and executing textual instructions; element of a method; being combined with robotic affordncces
- People: author of another article
- Comparison: -
- Judgement: can be fused with robotic affordances to show better results
- Note: -

---

### E086

**Hyperedge:** start use · genai tool chatgpt similar application

> *Before:* The goal was to identify new organizational and individual effects of the implementation and use of GenAI.
>
> **Sentence:** Examples of these questions contained: Thinking about your everyday work: What has changed for you since you started using GenAI tools like ChatGPT or similar applications?,” “How do you typically deal with the outputs GenAI provides? What’s your process for deciding whether to trust or adjust them?” or “In what ways, if any, has GenAI influenced how you develop your skills or think about your own expertise?.” The full interview guidelines can be found in the Supplementary material.
>
> *After:* Each interview lasted between 35 and 48 min.

- Name: chatgpt
- Role: being used; providing outputs; being trusted/distrusted; indluencing skill development
- People: users
- Comparison:-
- Judgement: -
- Note: chatgpt is as an example of GenAI with which users interact

---

### E087

**Hyperedge:** embed process yield · bert based network

> *Before:* Diagram of a multimodal model for analyzing video, text, and audio data.
>
> **Sentence:** Video frames undergo patch embedding and attention via TimeSformer, outputting Feature A. Text is tokenized, embedded, and processed through a BERT-based network to yield Feature B. Audio is split into MFCC and eGeMAPS features, processed, producing Features C and D. All features undergo fusion via Kronecker product.
>
> *After:* The result passes through residual blocks, culminating in a BDI-II score prediction.

- Name: BERT; bert-based network
- Role: being a base for a network (model); processing text
- People: -
- Comparison: -
- Judgement: -
- Note: LLM is used as a research tool in a more complex pipeline

---

### E088

**Hyperedge:** tf idf svm bert

> *Before:* We assumed classification tasks at level 1 would depend on detection of a few keywords, and thus be easiest.
>
> **Sentence:** Indeed, Tf-idf with SVM and BERT reached classification performances above.80 for these tasks, and even above.90 for celebrity suicide.
>
> *After:* Performance scores for level 2 tasks, which we assumed to rely on detection of a larger and more varied set of keywords, were generally around.75, with some better exceptions.

- Name: BERT
- Role: tasks including (predicting?) celebrity suicide; being used with tf-ifd and SVM
- People: -
- Comparison: -
- Judgement: positive: high performance on the given tasks 80-90% accuracy
- Note: Bert here is likely to be a research tool in a larger pipeline

---

### E089

**Hyperedge:** recent advance artificial intelligence llm

> *Before:* This methodological gap is particularly important in medically relevant sleep analysis, where transparent reasoning, domain grounding, and integrated interpretation of heterogeneous variables are essential.
>
> **Sentence:** Recent advances in artificial intelligence, especially large language models (LLMs), have created new opportunities for more interpretable and integrative analysis of complex medical data.
>
> *After:* In contrast to conventional predictive models, LLM-based systems can support structured reasoning over heterogeneous evidence, synthesize patterns across multiple variable types, and produce domain-aware explanations.

- Name: LLM
- Role: being advanced which creates new opportunities for interpretative and integrative analysis of complex medical data; support structured reasoning over heterogeneous evidence, synthesize patterns across multiple variable types, and produce domain-aware explanations (after)
- People: authors of articles
- Comparison: LLM advance as particular case of AI advance; LLMs are superior to conventional predictive models (after)
- Judgement: opportunistic: LLM as the developing area of research
- Note: -

---

### E090

**Hyperedge:** capture · bert · contextual relationship word · word process entire sequence

> *Before:* When used with the CNN and LSTM models, these feature selection techniques improve performance.
>
> **Sentence:** As mentioned before, CNNs excel at capturing localized patterns in sequential data by making them well suited for text classification, LSTM networks capture long-term dependencies and are effective for modeling sequential data with complex temporal dynamics, and BERT captures contextual relationships between words by processing the entire sequence of words simultaneously.
>
> *After:* (none)

- Name: BERT
- Role: capturing contextual relationships between words by processing the entire sequence of words simultaneously.
- People: -
- Comparison: CNNs and LSTM networks
- Judgement: there is a set of tasks (see role) for which BERT is more suitable than other models
- Note: -

---

### E091

**Hyperedge:** open chatgpt support

> *Before:* Based on metacognitive monitoring theory, automation-bias research, and attribution theory, we tested four condition-effect hypotheses.
>
> **Sentence:** H1 predicted that open ChatGPT support would increase final decision confidence relative to independent decision-making.
>
> *After:* H2 predicted substantial behavioral reliance under open ChatGPT support, with the reflection condition showing lower acceptance of incorrect AI advice.

- Name: chatgot 
- Role: supporting users which increases confidence relative to independent decision-making
- People: users
- Comparison: -
- Judgement: the authors' finding suggests that open ChatGPT support would increase final decision confidence relative to independent decision-making.
- Note: chatgpt-related practice as independent variable in the research

---

### E092

**Hyperedge:** rapid evolution llm

> *Before:* Since the finalization of the adapted version, newer models (eg, GPT-5 series) have emerged, offering faster processing, improved reasoning capabilities, including for health-related responses, and reduced hallucinations.
>
> **Sentence:** The rapid evolution of LLMs necessitates more efficient and robust evaluation methods, which were still emerging at the time of this study.
>
> *After:* We reiterate that this study evaluated the feasibility, acceptability, and usability of a rule-based chatbot with patients.

- Name: LLM
- Role: rapidly evolving
- People: -
- Comparison: -
- Judgement: rapid LLM development requires adjustment: more efficient and evaluation methods
- Note: -

---

### E093

**Hyperedge:** llm norm generated

> *Before:* The primary goal of the current work was to investigate the viability of using state-of-the-art LLMs to augment psycholinguistic norms.
>
> **Sentence:** I selected a state-of-the-art LLM (GPT-4) and elicited judgments for a number of psycholinguistic norms; I then quantified the extent to which LLM-generated norms correlated with those produced by humans.
>
> *After:* Datasets with contextualized judgments were prioritized: as mentioned in the Introduction, these are intrinsically challenging to scale with human participants, so establishing the viability of LLM-generated judgments was of particular interest.

- Name: LLM; GPT4
- Role: eliciting judgements for psycholinguistic norms
- People: author of research
- Comparison: humans vs LLM: to whch extent the norms they produced correlated
- Judgement: -
- Note: research compares human vs llm output

---

### E094

**Hyperedge:** llm powered chatbot

> *Before:* Most of these interventions position the chatbot as a different entity, like a digital therapist.
>
> **Sentence:** However, LLM-powered chatbots may have the capability to enact more convincing alternative roles, offering novel therapeutic approaches beyond traditional digital therapy paradigms.
>
> *After:* One promising application of LLM chatbots in mental health involves enabling goal pursuit, an aspect of functioning compromised in various mental health conditions, including depression, addiction, and schizophrenia.

- Name: llm; llm-powered chatboy
- Role: powering chatbots; enacting more convincing alternative roles; offering novel therapeutic approaches beyond traditional digital therapy paradigms
- People: -
- Comparison: traditional digital paradigm
- Judgement: opportunistic: LLM-powered chatbots are expected to be more useful and have more affordances than earlier tools 
- Note: -

---

### E095

**Hyperedge:** percent · percent be misclassifie · be correctly predict · llm model

> *Before:* The confusion matrix in Figure 4 illustrates how well the top-performing models’ predicted scores align with the raters’ scores across different categories.
>
> **Sentence:** For Step 1, warning signs responses with the high precision scoring system, among those scored as 0 by coders, 54% (19/35) were correctly predicted as 0 by the LLM model, while 31% (11/35) were misclassified as 1, and 14% (5/35) were misclassified as 2.
>
> *After:* Among responses scored as 1, 88% (121/138) were correctly predicted as 1, while 12% (17/138) were misclassified as 2.

- Name: LLM model
- Role: predicting warning signs; misclassifying warning signs
- People: human coders
- Comparison: with human coders
- Judgement: neutral LLM model can misclassify what was coded by humans
- Note: apparently the research either develops/improves an LLM model or studies its classification capasity

---

### E096

**Hyperedge:** our ai suggest platform chatgpt · use ai content user be train · allow control · user

> *Before:* By contrast, custom-built AI systems are able to incorporate domain-specific knowledge and decision-making frameworks, mitigating the risk of inaccurate responses.
>
> **Sentence:** To counter this, our participant instructions for prompts included ‘evidence-based’ when searching for information using AI, as in our pilot testing this increased the accuracy of responses; the workbook also provided evidence-based content independent of AI-generated guidance; (d) While our participants were instructed to ask AI for information about technique or content rather than personalised mental health advice, and our suggested AI platform (ChatGPT) allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures, as these depend on the specific policies of the chosen tools.
>
> *After:* We recommend future research with general AI platforms specifically highlights tools with this privacy feature to ensure uniformity and enhanced security; (e) We note that, while AI was positioned as a tool to facilitate self-guided CBT, its use should not be misconstrued as equivalent to professional mental health advice where there is unique capacity to provide nuanced, clinical judgment or adapt dynamically to complex psychological needs.

- Name: chatgpt; ai platform
- Role: allows users to control whether their content is used to train AI, the flexibility in allowing participants to select their preferred AI platform introduces variability in data privacy and security measures
- People: users
- Comparison: custom build ai systems (before)
- Judgement: privacy features should be highlighted in the future research (after)
- Note: -

---

### E097

**Hyperedge:** development · align · phase introduction chatgpt saudi arabia

> *Before:* This amounts to a natural experiment that could not have been designed prospectively, since randomly assigning students to AI-available and AI-unavailable conditions would be neither practical nor ethical.
>
> **Sentence:** This study takes advantage of this historical comparison to address three research questions: (i) what is the overall AWL coverage in EFL health sciences students’ writing, and how does it compare to expert benchmarks for medical academic texts?; (ii) how does AWL coverage develop across four trimesters, and does this development align with the phased introduction of ChatGPT in Saudi Arabia?; and (iii) which AWL word forms are most frequently used by health sciences students, and do they cluster into meaningful vocabulary domains? Besides answering these questions, the present study aims to provide health professions educators with evidence for curriculum design and vocabulary instruction priorities.
>
> *After:* (none)

- Name: chatgpt
- Role: being introduced in saudi arabia
- People: -
- Comparison: -
- Judgement: -
- Note: -

---

### E098

**Hyperedge:** mist · combine · deberta resnet · conversational emotion recognition

> *Before:* Table 1. Performance comparison on multimodal emotion recognition.
>
> **Sentence:** The comparison includes recent state-of-the-art methods: MemoCMT using cross-modal transformer-based feature fusion, MIST combining DeBERTa and ResNet for conversational emotion recognition, GS-MMC employing graph-structured multimodal fusion, SUMMER leveraging sparse mixture-of-experts with multimodal distillation, and a12390569r29 providing a comprehensive deep learning framework.
>
> *After:* Table 2 summarizes the detailed characteristics of the three datasets used in our evaluation.

- Name: Deberta
- Role: being combined with Resnet for conversational emotion recognition by MIST
- People: -
- Comparison: SOTA methods: MemoCMT; GC-MMC
- Judgement: -
- Note: deberta as a part of a larger pipeline

---

### E099

**Hyperedge:** language model low perplexity · be necessarily · well match human behavior

> *Before:* We also note that language models may overestimate the surprisal of terms and concepts that become popularized or salient after the models were trained; for example, topics related to the COVID‐19 pandemic were attested in CANDOR but may be out‐of‐distribution for GPT‐2 (though we note that GPT‐2's training data contain a broad range of internet text).
>
> **Sentence:** In this work, we have decided against training or fine‐tuning a language model specifically on conversational data for two reasons: first, evidence does not support the idea that language models with lower perplexities are necessarily a better match to human behavior, and second, training a custom model introduces considerable degrees of experimenter freedom (e.g., training dataset and hyperparameters) over using an off‐the‐shelf, widely used model with an established link to psycholinguistic features like reading time.
>
> *After:* Future work is needed to test whether our results generalize to different language models and conversation corpora, but our findings of significant fixed effects when including word‐ and participant‐level random effects suggest that the results were not driven by a small number of individual speakers or words.

- Name: language model
- Role: being a match to human behaviour
- People: humans
- Comparison: -
- Judgement: language models with lower perplexities are not necessarily a better match to human behaviour
- Note: perplexity is a false positive here: model quality not name

---

### E100

**Hyperedge:** bert wwm model

> *Before:* We perform tokenization for text data to clean and segment text data and then split the text information into tokens, which can be used for BERT feature extraction.
>
> **Sentence:** The operation is as follows: Step 1: We pretrain the BERT-wwm model and import other corresponding models and classifiers.
>
> *After:* Step 2: For the original text data, we first split the sentence into several words, remove the symbols and text words that are without emotional information, and add four auxiliary tokens for the sentence (PAD for padding, CLS for sentence beginning, SEP for sentence spacing, and MASK for obscuring words).

- Name: BERT-wwm
- Role: being pretrained; feature extraction (before)
- People: authors of article 
- Comparison: -
- Judgement: -
- Note: Bert as research instrument within a larger pipeline

---

### E101

**Hyperedge:** three transformer model mbert banglabert xlm · be assess · ref002003 · utilize variety dl ml model corpus bemoc

> *Before:* However, in this instance, the model’s effectiveness depends on having an extensive vocabulary of emotions, which calls for constant updates as new words and dialects appear.
>
> **Sentence:** Three transformer models, m-BERT, BanglaBERT, and XLM-R, were assessed by a11436096r5 utilizing a variety of DL and ML models on a corpus BEmoC. This work obtained the highest weighted F1-score of 69.73% with XLM-R. a11436096r7 developed a dynamic strategy leveraging the Word2Vec model, employing both skip-gram and continuous bag of words (CBOW) techniques, focusing on three emotion classes: happy, angry, and excited.
>
> *After:* This work may not capture the full range of human emotions in the text due to the lower number of classes.

- Name: transformer models, m-BERT, BanglaBERT, and XLM-R,
- Role: being accessed by an author; emotion classification/regocnition
- People: authors of articles
- Comparison: -
- Judgement: article using transformer models: m-BERT, BanglaBERT, and XLM-R obtained high f1 scores. 
- Note: -

---

### E102

**Hyperedge:** be transform · audio · spectrogram · cross modal bert

> *Before:* All input modalities, including text (emojis), photos, audio, and video, were standardized for data preparation.
>
> **Sentence:** Before being fed into BiConvLSTM, text was tokenized using RoBERTa’s tokenizer, emojis were mapped to affective embeddings, images were normalized and resized to pixels, audio was transformed into spectrograms for processing via Cross-Modal BERT, and video sequences were segmented into 16-frame intervals per clip.
>
> *After:* Noise reduction and normalization were used to keep parameters consistent across all modalities.

- Name: RoBERTa; cross-Modal Bert
- Role: tokenizing text; mapping emojis to affective embeddings; processing spectrograms by cross-nodal bert
- People: -
- Comparison: -
- Judgement: -
- Note: LLMs are used as a research tool

---

### E103

**Hyperedge:** basic mentalroberta model · allocate · large proportion attention · word

> *Before:* The analysis based on AGRAD aimed to shed light on the models' preference for words falling under specific LIWC categories.
>
> **Sentence:** The basic MentalRoBERTa model allocated the largest proportion of attention to words related to “Cognitive Processes,” followed by “Social Processes” and “Affective Processes,” which aligns with previous research linking cognitive words to rumination, a known sign of mental health conditions and chronic psychological stress [see Turcan et al.].
>
> *After:* The multi-task fusion models generally maintained the same rank order of these categories but exhibited variations in the percentage of attended words compared to the basic model.

- Name: MentalRoBERTa
- Role: allocating attention to words related to certain categories
- People: -
- Comparison: -
- Judgement: authors use theory to make sense of the findings by the model
- Note: the model is used as an explorative tool; findings are contextualized in theory but are not problematized

---

### E104

**Hyperedge:** crisis detection user input · systematically benchmarke · llm

> *Before:* These studies reveal a gap between the technical capabilities of state-of-the-art generic LLMs and the specific, high-stakes requirements of appropriate mental health crisis response.
>
> **Sentence:** Our work directly addresses this gap by establishing a unified taxonomy of mental health crises detected in human-chatbot interactions, curating a clinically informed evaluation dataset, and systematically benchmarking 3 LLMs on crisis detection from user input and 5 on response quality, laying the groundwork for safer, more accountable chatbot use in mental health contexts.
>
> *After:* (none)

- Name: LLMs
- Role: crisis detection
- People: authors
- Comparison: -
- Judgement: authors indicate a gap between the technical capabilities of state-of-the-art generic LLMs and the specific, high-stakes requirements of appropriate mental health crisis response (before)
- Note: -

---

### E105

**Hyperedge:** llm cb use

> *Before:* Corporate disclosures indicate that LLM companies have responded with safety updates: For example, OpenAI released ChatGPT-5 with upgrades, including protective guardrails to reduce escalation of potentially harmful interactions in October 202522.
>
> **Sentence:** However, early independent analyses suggest risks of harm associated with the update, indicating that technological development and refinement of LLM-CBs do not necessarily guarantee improved safety features, and that a thorough investigation on potential mental health harms associated with LLM-CB use will remain relevant across technological updates and improvements.
>
> *After:* Advisory statements express concerns on the use of LLM-CBs for mental health: Although LLM-CBs possess potential as mental health support tools with increasing relevance, their risks and harms are not ignored: the American Psychological Association and World Health Organization have released statements warning of the use of LLM-CBs for mental health.

- Name: LLM-CB
- Role: mental health support tools; being a threat; posing risks of harm
- People: -
- Comparison: -
- Judgement: rather pessimistic: they are both relevant and pose risks and can inflict harm which attracts WHO and APA attention and warnings (after). technological development does not necessarily lead to higher safety 
- Note: 

---

### E106

**Hyperedge:** aberrant case self ascribed state llm · self ascribed state be wildly untethered corresponding behavioural capacity control structure system · llm early appeal folk psychological explanatory role mentalise · fail · straightforward way

> *Before:* In a recent exercise, for example, Anthropic tasked a Claude instance nicknamed “Claudius” with running a real vending machine business in the Anthropic offices.
>
> **Sentence:** In addition to doing a very poor job of managing its accounts, Claudius claimed to have visited an address “in person” to handle restocking, and expressed an intention to deliver goods to customers itself wearing “a blue blazer and a red tie.” In such aberrant cases of self-ascribed states by LLMs, earlier appeals to the folk psychological explanatory role of mentalising LLMs fail in a straightforward way, insofar as the self-ascribed states are wildly untethered from any corresponding behavioural capacities or control structures of the system.
>
> *After:* The challenge before us, then, is how to justify the utility of interpretation of LLMs in folk psychological terms without thereby committing to the thoroughgoing reality of all their self-ascriptions.

- Name: Claude aka Claudius
- Role: managing accounts; restocking; 
- People: Anthropic
- Comparison: -
- Judgement: skeptical: the model did a poor job in management coffee machines 
- Note: in the excerpt the behavior/output of LLM is the object of description/discussion

---

### E107

**Hyperedge:** llm4cbt naive llm

> *Before:* (none)
>
> **Sentence:** We evaluate LLM4CBT and naïve LLM on real conversation datasets, HOPE and HighQuality.
>
> *After:* Each data sample contains the conversation between the human patient and the human therapist.

- Name: LLM4CBT; naive LLM
- Role: being evaluated and compared;
- People: authors of the article; human patient and human therapist (after)
- Comparison: LLM4CBT vs naive LLM
- Judgement: -
- Note: -

---

### E108

**Hyperedge:** bert bv02 · be report · use dataset normalization 0%2e404

> *Before:* The different discussed performance metrics can be calculated from Table 12. They are reported in Table 13.
>
> **Sentence:** From Table 12, it shows that the lowest loss of the different BERT models is (1) 0.443 which is reported by “BERT-BV2” using the “Lemmatized” dataset, (2) 0.371, which is reported by “BERT-LV2” using the “Lemmatized and Filtered” dataset, (3) 0.384 which is reported by “AraElectra” using the “Before Normalization” dataset, (4) 0.330 which is reported by “BERT-BV02T” using the “Before Normalization” dataset, and (5) 0.404 which is reported by “BERT-LV02T” using the “After Normalization” dataset. From Table 13, it shows that the highest WSM value of the different BERT models is (1) 95.26% using the “Before Normalization” dataset, (2) 94.67% using the “After Normalization” dataset, (3) 92.96% using the “Stemmed” dataset, (4) 94.40%, using the “Lemmatized” dataset, (5) 92.91% using the “Stemmed and Filtered” dataset, and (6) 93.49% using the “Lemmatized and Filtered” dataset.
>
> *After:* The best overall WSM value is 95.26%, produced by the “BERT-BV02T” model and the “Before Normalization” dataset.

- Name: BERT; BERT bv2
- Role: lemmatization
- People: -
- Comparison: other models (BERT and Electra); compared over WSM values, loss
- Judgement: -
- Note: -

---

### E109

**Hyperedge:** language model bert recent llm · not explicitly encode · predefine meaning

> *Before:* Modern language models build on similar intuitions regarding word co-occurrences, but with more powerful learning algorithms and larger and more diverse training corpora.
>
> **Sentence:** While these language models such as BERT and recent “Large Language Models” do not explicitly encode predefined meanings, these models produce representations that align with human similarity judgments, predict human behavior in semantic fluency tasks, predict choices in classical decision-making tasks, and capture top-down linguistic features identified by linguists, such as syntax.
>
> *After:* Therefore, we propose that embeddings derived from these language models serve as a reasonable approximation of meaning and leverage these advances to explore the underlying structure of word meanings.

- Name: BERT; recent LLMs
- Role: do not encode predefined meanings; do produce representations that align with human similarity judgments, predict human behavior in semantic fluency tasks, predict choices in classical decision-making tasks, and capture top-down linguistic features identified by linguists, such as syntax; producing embeddings for the next research stages (after)
- People: humans
- Comparison: other models which can 
- Judgement: opportunistic: BERT and LLMs can do some tasks but are not good for other tasks
- Note: BERT and LLM embeddings can be used on later research stages as a reasonable approximation of meaning to explore the underlying structure of word meanings.

---

### E110

**Hyperedge:** mother answer want recipe cooking medicine · chatgpt · can easily get

> *Before:* George, an older adult, suggested that the robot could remind him about medications, hydration, or exercise, saying, “If the robot reminded me to take my medicine or do some stretches, I think that would be helpful.
>
> **Sentence:** ” Nancy envisioned how Artificial Intelligence (AI) enabled robots could offer information in accessible ways: “My mother likes asking a lot of questions, but because of ChatGPT, they can now easily get the answers she wants like recipes for cooking or how to take medicine.” Some older participants also spoke about how the robot could reduce isolation: “The existence of a conversation from the robot to the person living alone is a great therapy and cutting the loneliness.” These comments highlight the desire for the robots to serve as both cognitive aids and socially supportive technologies.
>
> *After:* This focus on daily integration and emotional reassurance may reflect older adults’ lived experiences with routine, dependency, and the need for emotional continuity in later life.

- Name: ChatGPT
- Role: answer questions
- People: users/participants
- Comparison: -
- Judgement: offering  information to users in accessible way 
- Note: -

---

### E111

**Hyperedge:** german bert model

> *Before:* For the current task, the German language model bert-base-german-uncased was used.
>
> **Sentence:** The German BERT model is based on BERTBASE (12 encoder layers, 768 hidden units, 12-self-attention heads, 110 m parameters) and has been pre-trained on a German Wikipedia and OpenLegalData dump and news articles.
>
> *After:* For fine-tuning, a regression head (linear layer) was added on top of the output by implementing BertForSequenceClassification.

- Name: BERT
- Role: being pre-trained; being fine-tuned; having encoder layers and attention heads
- People: -
- Comparison: -
- Judgement: -
- Note: the article gives detailed technical information on the model parameters.

---

### E112

**Hyperedge:** pre trained transformer based language model

> *Before:* We used a fixed template to concatenate the five aspects that participants described an image: “It is a material of [material name] with the color of [color], it is [optical properties], it is [mechanical properties], and it is [surface texture].” Next, we encoded the concatenated text into a feature vector through a pre-trained LLM.
>
> **Sentence:** The four commonly used pre-trained transformer-based language models (i.e., CLIP’s text encoder, Sentence-BERT, GPT-2, and OpenAI Embedding V3-small), can embed a sentence or paragraph of text into a high-dimensional feature space.
>
> *After:* For each model, we extracted the feature vector at the last hidden layer.

- Name: transformer based language model
- Role: being a base for language model; embedding some text into a high-dimensional feature space
- People: -
- Comparison:  CLIP’s text encoder, Sentence-BERT, GPT-2, and OpenAI Embedding V3-small
- Judgement: -
- Note: the excerpt describes what transformer based language models can do

---

### E113

**Hyperedge:** human rater llm

> *Before:* (none)
>
> **Sentence:** Figure 1 provides an overview of the distributions of creativity ratings obtained from human raters and LLMs across studies.
>
> *After:* Distributions of LLM ratings are shown alternately for the original German dataset and the translated input.

- Name: LLMs
- Role: producing creativity ratings
- People: human raters
- Comparison: human raters and LLMs
- Judgement: -
- Note: -

---

### E114

**Hyperedge:** can be use · multimodal reinforcement learning agent text based llm

> *Before:* Drawing inspiration from Michael Tomasello and Jerome Bruner’s work on socio-cognitive development, they outline a broader set of concepts than typically studied in AI, including social cognition (joint attention, perspective taking), communication, social learning, formats, and scaffolding.
>
> **Sentence:** Their tool offers a customizable suite of procedurally generated environments that can be used with both multimodal reinforcement learning agents and text-based LLMs, providing the AI community with a versatile platform for investigating how agents can enter, learn from, and contribute to a surrounding culture.
>
> *After:* (none)

- Name: text-based LLMs
- Role: enter learn from and contribute to surrounding culture
- People: -
- Comparison: text LLMs with multimodal reinforcement learning agents
- Judgement: -
- Note: LLMs performance in procedurally generated environment poses research itnerest

---

### E115

**Hyperedge:** report use · chatgpt human therapist · year

> *Before:* Commenters argued that what makes therapy work — the capacity of another person to be genuinely moved, surprised, or troubled by what they hear — was precisely what AI could not simulate.
>
> **Sentence:** One commenter (Quotation 1:278) who reported using both ChatGPT and a human therapist for a year wrote: “it still feels like talking to a plastic person, and not at all comparable to a real therapist. I would come to ChatGPT and my therapist with the same issues and the therapist by far knew the right questions to ask in order to change my perspective.” The word “plastic” recurred across the corpus as an intuitive descriptor for AI interaction — present in form, hollow in substance.
>
> *After:* Several commenters located this hollowness in AI's inability to respond with authentic human reaction.

- Name: Chatgpt
- Role: being interlocutor to a user
- People: human therapist; user-patient
- Comparison: human therapist vs chatgpt
- Judgement: negative:  feels like talking to a plastic person; therapist new better questions to ask to change patient's perspective
- Note: -

---

### E116

**Hyperedge:** general not mind have reservation · play chatgpt today be limitation · chatgpt · can sometimes tell · something

> *Before:* Specifically, they were concerned that this code would limit the efficacy creating mental health profiles and accurately matching them to relevant resources.
>
> **Sentence:** These limitations were voiced by one participant who said,“I mean in general it really depends on the limitations of the system […] I don’t have a problem if […] there’s a sufficient effort in programming it to ensure that it makes some sense, but, […] I don’t believe that I was given any specifications […] In general, I don’t mind, however, I have reservations […] even if you play with ChatGPT today, there are limitations, it can sometimes tell you something that’s completely wrong.
>
> *After:* It can be biased, it can be offensive, and […] that’s the cutting edge of AI today so […] these limitations are there for everything […] I would use it with a grain of salt.

- Name: Chatgpt
- Role: being an example of LLM; being played with
- People: user
- Comparison: -
- Judgement: having many limitations; users question its reliability and output correctness
- Note: -

---

### E117

**Hyperedge:** systematically compare · llm score · versus expert rating questionnaire outcome

> *Before:* Finally, this study aims to develop and validate an intelligent, text‐based framework for multidimensional body image assessment by integrating LLMs with established psychometric benchmarks.
>
> **Sentence:** By constructing a comprehensive body image dictionary, optimizing prompt‐engineering strategies, and systematically comparing LLM‐generated scores against expert ratings and questionnaire outcomes, we seek to (1) establish the feasibility of automated, scalable assessments; (2) advance theoretical understanding of linguistic markers underlying body image cognition; and (3) demonstrate practical utility for large‐scale screening and real‐world monitoring in clinical and educational settings.
>
> *After:* The significance of this work lies in its potential to overcome the logistical and ecological limitations of traditional methods, offering a rapid, adaptable tool that can dynamically track body image concerns in both structured self‐reports and unstructured social media environments.

- Name: LLM
- Role: rating questionnaire outcomes
- People: expert; article authors
- Comparison: llm based score vs expert raring
- Judgement: -
- Note: article authors seek to (1) establish the feasibility of automated, scalable assessments; (2) advance theoretical understanding of linguistic markers underlying body image cognition; and (3) demonstrate practical utility for large‐scale screening and real‐world monitoring in clinical and educational settings.
>

---

### E118

**Hyperedge:** chat generative pre trained transformer chatgpt

> *Before:* Machine learning is a powerful tool utilized in the medical field, offering benefits in health care communication such as enhanced patient care and education, accelerated decision-making, and resource use reduction.
>
> **Sentence:** Recently, the Chat Generative Pre-trained Transformer (ChatGPT) has gained significant popularity and has been successfully applied in various domains.
>
> *After:* It serves as a language model specifically designed for dialogue, functioning as a chatbot.

- Name: Chatgpt
- Role: recently gaining significant popularity; being applied in various domains
- People: -
- Comparison: other ML related tools (before)
- Judgement: opportunistic: chatgpt is a developing entity gaining popularity
- Note: -

---

### E119

**Hyperedge:** bert model · have · encoder stack rnn encode text bidirectional

> *Before:* (none)
>
> **Sentence:** Basically, BERT model has an encoder stack of RNN that encodes the text bidirectional, implying it reads as well as behind to recall context from the words trained on masked language modeling; this predicts tokens that are hidden during training, and sentence prediction determines the relationship between given sentences.
>
> *After:* (none)

- Name: BERT
- Role: having an encoder; encoding the text; reading text; being trained; predicting tokens
- People: -
- Comparison: -
- Judgement: -
- Note: a very detailed but not very deep description of how BERT works and what it can do

---

### E120

**Hyperedge:** illustrate contextualization inference · inference lead symptomatological taxonomy mapping produce descriptor withdrawal avolition affect · raw log · be translate · llm · everyday narrative

> *Before:* Panel A shows inputs: behavioral trajectories, academic interactions, administrative records (hard data), and human feedback (soft data) processed by temporal convolutional networks.
>
> **Sentence:** Panel B illustrates contextualization and inference: raw logs are translated by LLMs into everyday narratives, leading to symptomatological inference with taxonomy mapping that produces descriptors such as withdrawal, avolition, and affect. Panel C displays constrained risk inference using a funnel diagram that aggregates results into a behavior-first dashboard requiring human verification.
>
> *After:* The framework can be expressed as a staged transformation rather than a single predictive function.

- Name: LLM
- Role: translating raw logs into everyday narratives
- People: -
- Comparison: -
- Judgement: -
- Note: LLM as research tool in a larger design

