---
name: write-spec
description: Turn an approved intent.md into spec.md in the same folder. Use when an intent is approved and needs a requirements and design spec.
argument-hint: "path to intent.md"
---

# Write spec

Read the attached intent.md: $ARGUMENTS

Produce a requirements and design spec for integrating it into our existing codebase.
Apply the skills and project rules (CLAUDE.md) available to you so the spec conforms to them.
Document the spec fully as `spec.md` in the same folder as the intent.md, ready to hand to the engineering team.
Describe clearly any areas of concern, especially where you cannot satisfy contradicting policies.

Number every requirement (R1, R2, ...) so the plan and the tests can point to them.
Do not write or change any code.
