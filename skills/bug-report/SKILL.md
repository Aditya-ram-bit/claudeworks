---
name: bug-report
description: Turn messy bug notes, error logs, screenshots or a user complaint into a clear, reproducible bug report or GitHub issue — title, steps to reproduce, expected vs actual, environment, logs and severity. Use this whenever the user says "something is broken", pastes a stack trace and wants to file it, asks to write an issue, needs to report a bug to another team or an open-source project, or forwards a customer complaint that needs triage, even if they don't say "bug report".
---

# Bug Report

A bug that can't be reproduced usually doesn't get fixed. The goal of a report is to let someone who has never seen the problem **make it happen on their own machine in a few minutes**. Everything else — severity, logs, guesses about the cause — supports that goal.

## Workflow

### 1. Extract what is known

From the user's notes, logs, screenshots and conversation, pull out:

- What the user was trying to do.
- The exact steps, in order. Turn vague phrases ("I clicked around in settings") into concrete steps, and mark any step you had to guess.
- What happened (actual) and what should have happened (expected).
- Error messages and stack traces, copied exactly.
- Environment: app version or commit, OS, browser, device, account type, network conditions.
- When it started, and whether it happens every time or sometimes.

### 2. Find the gaps

A report is missing something important if you can't answer: *could a stranger reproduce this?* Ask the user for the single most important missing piece (often the exact steps or the version). If they're not around, leave a clear `**Unknown:**` line instead of inventing details.

### 3. Narrow it down if you can

If you have access to the code or can run it, spend a few minutes making the report stronger:

- Reproduce it yourself and note the minimal steps.
- Find where the error is thrown (search the codebase for the error message).
- Check whether it happens on the latest version.

Report what you **observed** separately from what you **suspect**. A wrong guess stated as fact sends the fixer in the wrong direction.

### 4. Write the report

Check first if the repository has an issue template (`.github/ISSUE_TEMPLATE/`). If it does, fill that in. Otherwise use this:

````markdown
**Title:** <Component>: <what goes wrong> when <trigger>

## Summary
One or two sentences.

## Steps to reproduce
1. ...
2. ...
3. ...

## Expected behaviour
...

## Actual behaviour
...

## Frequency
Every time / about 1 in 5 tries / once so far

## Environment
- Version / commit:
- OS:
- Browser / device:
- Other relevant setup (account role, feature flags, data size):

## Logs and screenshots
```text
<exact error output, trimmed to the relevant part>
```

## Notes
- Observed: ...
- Suspected cause (unconfirmed): ...
- Workaround, if any: ...

## Severity
<Critical | High | Medium | Low> — one line on why
````

### Severity guide

| Level | Meaning |
|---|---|
| Critical | Data loss, security problem, payments broken, or the whole app unusable for many users |
| High | A core feature is broken with no reasonable workaround |
| Medium | A feature is broken but there is a workaround, or few users are affected |
| Low | Cosmetic issue, typo, or minor annoyance |

## Writing rules

- **Title says component + symptom + trigger**: `Checkout: "Pay" button does nothing after applying a coupon on Safari`. Not "Payment bug" or "URGENT!!!".
- **One bug per report.** Two different problems get two reports, so they can be fixed and closed separately.
- **Trim logs, don't paraphrase them.** Keep the error line and the stack frames from the project's own code; drop the hundreds of framework lines in between with `...`.
- **Remove secrets and personal data** — API keys, passwords, tokens, customer emails and phone numbers — before the report goes anywhere. Replace them with `<redacted>`.
- **Neutral tone.** When forwarding a frustrated customer's message, keep the facts and the impact, and drop the anger; it doesn't help anyone reproduce the bug.

## Example

**Input:** "app keeps logging me out?? happens on my phone, not laptop. started after the update yesterday I think. error in console said something about token"

**Output:**

```markdown
**Title:** Auth: mobile users logged out after a few minutes since v2.4.0

## Summary
On mobile, users are signed out after a short time and sent back to the login page. Desktop is not affected.

## Steps to reproduce
1. Sign in on a phone (reported on Android Chrome).
2. Use the app normally for about 5 minutes.
3. Navigate to any page.

## Expected behaviour
The session stays active (sessions are meant to last 7 days).

## Actual behaviour
The user is redirected to /login and has to sign in again.

## Frequency
Every session on mobile, according to the reporter.

## Environment
- Version: started after the update on <date> — **Unknown:** exact version, probably v2.4.0
- Device: Android phone, Chrome — **Unknown:** model and OS version
- Desktop: not affected

## Logs and screenshots
Reporter mentions a console error about a token. **Unknown:** exact text — ask for a screenshot of the console or the network tab.

## Notes
- Observed: only mobile, only since the latest update.
- Suspected (unconfirmed): token refresh fails on mobile, e.g. a cookie setting that mobile browsers block.

## Severity
High — users can still use the app but must sign in again repeatedly.
```
