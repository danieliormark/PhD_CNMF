# Coding forms (Markdown) from the two shuffled lists of qualitative_lists_rl664.py: excerpts as cards in four files of 40, titles and
# traits as tables, guidelines on top. Refuses to overwrite a form, because forms hold the owner's codes. Reads no key.
# Usage (fullscale_pipeline/m1): python fit/qualitative_forms_rl664.py DIR
import csv, os, sys
d = sys.argv[1]; rd = lambda n: list(csv.DictReader(open(os.path.join(d, n), encoding="utf-8")))
E, T = rd("excerpts.csv"), rd("titles.csv")
def put(name, text):
    p = os.path.join(d, name); assert not os.path.exists(p), p + " exists (may hold codes)"; open(p, "w", encoding="utf-8").write(text)
esc = lambda s: " ".join(s.split()).replace("<", "&lt;").replace("*", "\\*").replace("|", "\\|")
G = """# Excerpts {a}–{b} — coding form

**What you see.** Each card is one excerpt from one article. *Hyperedge*: the words the model worked with (groups separated by ·).
*Sentence*: where it comes from. *Before* and *After*: the sentences around it. The order is random and the community is hidden.

**What to code.** What the **sentence** says about the LLM that appears in the hyperedge. Use *before* and *after* only to understand it.

| Field | Question | Example of a code (invented) |
|---|---|---|
| Name | What is the LLM called? | ChatGPT; "an AI chatbot" |
| Role | What does it do, or what is done to it? | scores essays |
| People | Who uses, meets, builds or studies it, and where? | teachers, secondary school |
| Comparison | What is it compared with? | human raters |
| Judgement | Which benefits, risks or doubts are stated, and how firmly? | as strict as teachers, stated as a finding |

**Rules**
- A few words are enough. Stay close to the wording of the text.
- If the sentence does not say, write `-` (= not stated). Leave a field empty only if you have not coded it yet.
- Two different answers to one question: separate them with `;`.
- Do not look up the article, and code the titles only after all 160 excerpts: 37 of the 80 titles belong to one of these articles.
- Do not group codes yet. Doubts and ideas go into *Note*.

"""
for q in range(4):
    X = E[q * 40:(q + 1) * 40]; t = G.format(a=X[0]["id"], b=X[-1]["id"])
    for e in X:
        t += f"---\n\n### {e['id']}\n\n**Hyperedge:** {esc(e['hyperedge'])}\n\n"
        t += f"> *Before:* {esc(e['before']) or '(none)'}\n>\n> **Sentence:** {esc(e['sentence'])}\n>\n> *After:* {esc(e['after']) or '(none)'}\n\n"
        t += "- Name: \n- Role: \n- People: \n- Comparison: \n- Judgement: \n- Note: \n\n"
    put(f"coding_excerpts_{q + 1}.md", t)
put("coding_titles.md", """# Titles T01–T80 — coding form

Code these after the 160 excerpts. The order is random and the community is hidden.

| Column | Question | Answers |
|---|---|---|
| Topic | What is the article about? | a few words |
| Place | Where does the LLM stand in the title? | `subject` (the main subject), `means` (a means to something else), `AI` (only AI or a chatbot is named), `none` |
| Framing | How is the article presented? | `promise`, `risk`, `question`, `comparison`, `neutral`; several possible, separated by `;` |

| ID | Title | Topic | Place | Framing | Note |
|---|---|---|---|---|---|
""" + "".join(f"| {t['id']} | {esc(t['title'])} |  |  |  |  |\n" for t in T))
put("traits.md", """# Traits — one row per trait

Fill in after all codes are written (protocol §4a). Excerpts and titles separately. Aim: 10–15 traits for the excerpts.

**Rules**
- Join two codes if replacing one by the other would leave the LLM the same kind of thing to the authors.
- Word a trait as a statement, not as a topic. Opposites are separate traits. (Exception: the title question *Topic*.)
- *ID*: first letter of the question and a number: N (Name), R (Role), P (People), C (Comparison), J (Judgement); titles TT (Topic), TF (Framing).

## Excerpts

| ID | Name | Definition | Include | Exclude | Example (excerpt ID) |
|---|---|---|---|---|---|
| *R0* | *The LLM judges what people produce (invented example, delete)* | *It scores, rates or classifies something made or said by people* | *scoring essays, rating answers* | *people rating the LLM's output* | *–* |

## Titles

| ID | Name | Definition | Include | Exclude | Example (title ID) |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
""")
