# Qualitative analysis of the four communities

What is an LLM for the authors of the articles at the core of each community? This folder holds everything needed to code the
material. Full rules: [protocol.md](protocol.md).

## Where we are

**Now: step 5, describe and then label each community** (protocol §4, step 5). Coding, grouping into traits, three rounds of marking and the
comparison of communities (step 4, RL-691) are done; the cards in [traits.md](traits.md) are frozen. One reading file per community, with the
community now shown, and boxes at the top for the description and the label:
[community 0](reading_community_0.md) · [community 1](reading_community_1.md) · [community 2](reading_community_2.md) · [community 3](reading_community_3.md).
Beside them, ranked lists without sentences (the 100 strongest parent hyperedges of at least 6 words, child hyperedges of at least 3 words,
and article titles): [community 0](strongest_community_0.md) · [community 1](strongest_community_1.md) · [community 2](strongest_community_2.md) · [community 3](strongest_community_3.md).

## Steps

| Step | Who | File |
|---|---|---|
| 1. Code 10 excerpts as a trial, then review the questions (done) | owner | [coding_excerpts_1.md](coding_excerpts_1.md), E001–E010 |
| 2. Code the other 150 excerpts | owner | [part 1](coding_excerpts_1.md) · [part 2](coding_excerpts_2.md) · [part 3](coding_excerpts_3.md) · [part 4](coding_excerpts_4.md) |
| 3. Code the 80 titles (only after all excerpts) | owner | [coding_titles.md](coding_titles.md) |
| 4. List all codes per question | assistant | not made yet |
| 5. Group the codes into traits | owner | [traits.md](traits.md) |
| 6. Mark the traits in every excerpt and title, separately | owner and assistant | not made yet |
| 7. Freeze the traits, then open the key and compare communities (done, RL-691) | both | key stays on university storage |
| 8. Describe, then label each community (protocol step 5) | owner | [0](reading_community_0.md) · [1](reading_community_1.md) · [2](reading_community_2.md) · [3](reading_community_3.md) |

## How to fill in a form on GitHub

1. Open the file and click the **pencil** (top right of the file).
2. Type after the colon, for example `- Name: ChatGPT`. Write `-` if the sentence does not say.
3. Click **Commit changes…** and choose to commit directly to the `main` branch. This saves your work; nothing is saved before.
4. Save often, for example every 5–10 cards. You can stop and continue at any time.

Please do not change the item numbers (E001, T01) or the field names; the codes are counted by them. The files hold 40 excerpts each,
so use the browser's search (Ctrl+F) for the number you stopped at.

## Other files

[excerpts.csv](excerpts.csv) and [titles.csv](titles.csv) are the plain lists the forms were made from. They need no editing.
