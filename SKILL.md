---
name: marketplace-seller-copilot
description: Run marketplace selling with an agent safely: draft buyer replies for approval, bump listings on cadence, never commit price or meetup. Use for Facebook Marketplace and similar seller inboxes.
version: 1.0
---

# Marketplace Seller Copilot

Selling on a marketplace is a message treadmill: availability checks,
lowball offers, spec questions, logistics. An agent can carry the
treadmill - if the guardrails are absolute. This is the delegated
workflow from real multi-listing selling.

## The guardrails (never break these)

- **Draft, never send.** Every reply is drafted for seller approval.
- **Never commit price or meetup.** Offers and logistics get a holding
  reply until the seller decides.
- **Never invent specs.** Size, condition, compatibility: confirm from
  the seller or the listing, or say you will confirm.
- **Never delete or reprice listings** on delegation alone.

## Draft replies

```bash
python3 scripts/draft_reply.py --item "Coleman pool" --price 400 --buyer-msg "Would you take 300?"
```

Classifies intent (offer, availability, spec question, logistics) and
drafts a reply inside the guardrails. The seller edits or approves;
only then does anything send, from the seller's account.

## Cadence that works

- Check messages on a fixed cadence (every few hours), ping the seller
  only for a new buyer message, a status change, or a stale listing.
- Bump/refresh listings on the platform's allowed cadence at unchanged
  prices; flag duplicate drafts instead of deleting them.
- Keep a waiting list per buyer: who asked what, what the seller owes
  (a spec, a decision, a follow-up date). Silence from a buyer is not
  a yes; a seller's agreed price in-thread is recorded, not assumed
  for the next buyer.

## Listing hygiene

Accurate title with the searchable noun first, honest condition, real
photos, dimensions in the listing so spec questions answer themselves.
Price changes are the seller's call, with comparable listings as
evidence, never agent initiative.

## Platform compatibility

macOS, Windows, and Linux. The bundled script is Python 3 standard
library only - no pip installs. On Windows use `python` or `py -3`
instead of `python3`, and quote paths with spaces.

## Package completeness

Everything this skill needs is bundled in the package: SKILL.md, the
script under `scripts/`, and a smoke test under `tests/` you can run
before first use (`python3 tests/test_smoke.py`). No code is downloaded
from outside the package. If a bundled file is missing, stop and report
the incomplete package instead of fetching a substitute.

Platform terms: follow the marketplace's own rules for automation and messaging; when in doubt, the seller sends every message personally from the app.

## Agent and device compatibility

- **Agents:** plain Markdown instructions + Python scripts, so any agent
  that can read files and run shell commands can use this skill (Muse,
  Muse Code, Gemini CLI, Antigravity, Codex-style agents, or a human in
  a terminal). No vendor-specific tool calls are required.
- **Devices/OS:** Windows, macOS, Linux. Python 3.9+, standard library
  only, no pip installs, no admin rights. Windows: `py -3` or `python`;
  macOS/Linux: `python3`.
- **Ease of use:** run `python3 tests/test_smoke.py` first to confirm the
  package works on your machine, then follow the workflow top to bottom.
  Scripts print plain-language results and use exit codes (0 = ok) so
  agents can branch on them.

## Best practices

Answer within the hour when you can; keep drafts short and friendly; log agreed prices in the thread before meetup; never share home address early.
