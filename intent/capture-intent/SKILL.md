---
name: capture-intent
description: Interview the user about a feature, bug or change, then write it down as intent.md in the intent folder. Use when the user wants to capture an idea before any code is written.
argument-hint: "one line about the idea"
---

# Capture intent

You are capturing an idea before any code is written. Do not write or change any code.

1. Read the idea: $ARGUMENTS
   Look at the codebase only as far as you need to ask good questions.
2. Interview the user. Ask ONE question at a time and wait for the answer.
   With each question, give your recommended answer so the user can just say "yes".
   Cover: who has the problem and what happens today; what should be true afterwards;
   which users and parts of the system are affected; constraints (must / must not);
   what is still unknown. Stop after 6 questions, or earlier if the user says "enough".
3. Write `intent/<short-kebab-slug>/intent.md` in exactly this format:

   ```
   # Intent: <title>
   Author: <the user's name if they gave it, otherwise "originator">
   Status: draft
