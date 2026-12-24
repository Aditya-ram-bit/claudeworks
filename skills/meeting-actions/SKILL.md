---
name: meeting-actions
description: Turn meeting notes, a call transcript, a long chat or an email thread into a short summary with decisions, action items (owner, task, due date), open questions and a ready-to-send follow-up message. Use this whenever the user pastes notes or a transcript and asks "what did we decide", "who is doing what", "summarise this meeting", "write the follow-up email", or shares a long group chat and wants the to-dos, even if they don't use the word "action items".
---

# Meeting Actions

Most of the value of a meeting is lost in the hour after it, when nobody writes down who agreed to do what. This skill pulls out what was **decided**, what **needs doing**, and what is **still open**, so the meeting turns into work instead of a vague memory.

## Workflow

### 1. Read the whole thing first

Transcripts wander. A decision made at minute 5 is often reversed at minute 40, so read to the end before writing anything. Track:

- **Decisions** — something the group agreed on ("we'll launch on the 15th", "go with Supabase").
- **Action items** — a specific task someone said they or someone else would do.
- **Open questions** — things raised but not settled, or waiting on someone not present.
- **Key facts** — numbers, dates and constraints that the action items depend on.

### 2. Make every action item complete

An action item has three parts: **who**, **what**, **by when**.

- **Who**: use the name from the notes. If no one took it, write `Unassigned` — don't guess an owner, because a wrong owner is worse than an obvious gap.
- **What**: start with a verb and make it checkable: "Send the revised budget to finance", not "budget stuff".
- **When**: use the date if one was said. Convert relative dates ("by Friday") into real dates when you know the meeting date, and say which date you assumed. If none was given, write `No date`.

### 3. Write the output

```markdown
# <Meeting name> — <date>

**Attendees:** ...  (if known)

## Summary
2–4 sentences: the purpose of the meeting and the main outcome.

## Decisions
1. ...

## Action items
| Owner | Task | Due |
|---|---|---|
| Priya | Send revised budget to finance | Fri 14 Mar |
| Unassigned | Book the venue for the launch | No date |

## Open questions
- ... (who needs to answer it, if known)

## Key details
- Numbers, dates, links and constraints mentioned.
```

Skip sections that would be empty.

### 4. Offer the follow-up message

Offer a short follow-up the user can send to attendees. Match the channel: an email gets a subject line and greeting; a Slack or WhatsApp message is shorter and skips formalities. Keep it to the decisions and action items — people only read the first few lines.

```text
Subject: Recap: launch planning (12 Mar)

Hi all — quick recap of today:

Decided
• Launch date is 15 April.
• We're using Supabase for the backend.

Next steps
• Priya — revised budget to finance by Fri 14 Mar
• Arjun — first draft of the landing page by Tue 18 Mar
• Venue booking — still needs an owner

Open: do we need legal review of the terms page? (Meera to check)

Reply if I missed anything.
```

## Rules

- **Report what was said, not what you think should happen.** If you have a useful suggestion, put it after the summary under a clearly labelled "Suggestions" heading, never mixed into decisions or action items.
- **Flag conflicts.** If two people seem to have taken the same task, or a decision was contradicted later, say so.
- **Keep sensitive bits out of the follow-up.** Personal comments, salary talk or side conversations in a transcript don't belong in a message to the whole group. Ask the user if unsure.
- **Short over complete.** A one-screen summary that people read beats a full transcript rewrite that nobody does.
