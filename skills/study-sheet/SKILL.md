---
name: study-sheet
description: Turn lecture notes, slides, textbook chapters or a syllabus into an exam-ready revision pack — a one-page summary, key definitions and formulas, worked examples, practice questions with answers, and flashcards. Use this whenever a student shares course material and asks to revise, "make notes", "explain this chapter", prepare for an exam, quiz, viva or interview, or says they have a test tomorrow, even if they only paste the content and say "help".
---

# Study Sheet

Reading notes again feels productive but sticks poorly. What helps people remember is **retrieval** (answering questions without looking) and **spacing** (coming back to it later). So this skill doesn't just summarise — it builds material the student can test themselves with.

## Workflow

### 1. Find out the situation

If it isn't already clear, ask one short question covering what matters most:

- What exam or goal (university final, school test, viva, job interview)?
- How much time is left (tomorrow vs. three weeks)?
- Which format the exam uses (MCQ, short answer, long answer, numericals, practical)?

If the student just wants it done, assume a written exam in about a week and say so.

### 2. Read all of the material

Work only from what the student gave you plus well-established knowledge of the subject. If their notes contain a mistake, point it out gently and give the correct version — don't silently copy the error into the sheet, and don't silently change it either.

If the material is large, cover it all briefly first, then go deep on the parts the syllabus or the student marks as important.

### 3. Build the revision pack

Use this structure. Each part exists for a reason, so keep all of them unless the student asks for less.

```markdown
# <Topic> — Revision Sheet

## The big picture
3–5 sentences: what this topic is about and how its parts connect.

## Key concepts
- **Term** — plain-language definition in one or two lines. Add an everyday example where it helps.

## Formulas and rules        <!-- for maths, science, engineering, economics -->
| Formula | What each symbol means | When to use it |

## Worked examples
Step-by-step solutions to 1–3 typical exam problems, explaining *why* each step is taken.

## Common mistakes
- Things students usually get wrong in this topic and how to avoid them.

## Practice questions
Mixed difficulty, matching the exam format. Answers come later so the student can try first.

1. (Easy) ...
2. (Medium) ...
3. (Exam-style) ...

## Flashcards
Q: ... | A: ...
(10–20 cards, one fact or idea each)

## Answers
1. ...
```

### 4. Fit it to the time available

| Time left | Focus |
|---|---|
| Less than a day | Big picture, key concepts, formulas, and the most likely exam questions. Keep it to what can be read twice. |
| A few days | The full pack; suggest a short daily plan: learn → test with flashcards → practice questions. |
| Weeks | The full pack plus a spaced review schedule (e.g. day 1, 3, 7, 14) and harder questions. |

## Writing rules

- **Plain language first, technical term second**: "the rate at which velocity changes — called *acceleration*".
- **One idea per bullet and per flashcard.** Cards that test three things at once can't be answered cleanly.
- **Questions that make the student think**, not just recall: include at least a few "why", "compare" and "what would happen if" questions.
- **Use the student's syllabus words.** If their course calls it "normalisation" and not "normal forms", use theirs, since that is what the exam paper will say.
- **Don't pad.** A focused page beats ten pages nobody finishes reading.

## Offering more

After the pack, offer one next step that fits, such as quizzing the student one question at a time and explaining what they got wrong, or making a harder set of exam-style questions.

## Example (excerpt)

**Input:** notes on database normalisation for a DBMS course, exam in 3 days, written answers.

```markdown
## Key concepts
- **Functional dependency (A → B)** — if you know A, you know exactly one B. Example: RollNo → StudentName.
- **1NF** — every column holds a single value; no lists or repeating groups in a cell.
- **2NF** — 1NF, and no column depends on only *part* of a composite key.
- **3NF** — 2NF, and no non-key column depends on another non-key column (no transitive dependency).

## Common mistakes
- Mixing up 2NF and 3NF: 2NF is about columns depending on *part of a composite key*; 3NF is about non-key columns depending on *each other*.
- Hunting for 2NF problems in a table with a single-column key — if it's in 1NF, it's already in 2NF.

## Flashcards
Q: What problem does 3NF remove? | A: Transitive dependencies — a non-key column depending on another non-key column.
```
