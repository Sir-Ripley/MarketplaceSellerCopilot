#!/usr/bin/env python3
"""Draft a marketplace buyer reply for seller approval. Never sends.
Usage: draft_reply.py --item "Coleman pool" --price 400 --buyer-msg "Would you take 300?"
Classifies intent and drafts a reply that never commits price or meetup."""
import argparse, re

def classify(msg):
    m = msg.lower()
    if re.search(r"\$\s?\d+|take \d+|offer", m): return "offer"
    if re.search(r"still available|is this available", m): return "availability"
    if re.search(r"size|dimension|measure|how big|condition|work", m): return "spec_question"
    if re.search(r"deliver|ship|meet|pick ?up|where", m): return "logistics"
    return "general"

DRAFTS = {
 "offer": "Thanks for the offer on the {item}. Let me think it over and get back to you shortly.",
 "availability": "Hi! Yes, the {item} is still available at ${price}. Let me know if you'd like more details or photos.",
 "spec_question": "Good question on the {item} - let me confirm the exact details and reply with specifics rather than guess.",
 "logistics": "Thanks for asking about the {item}. Let me confirm pickup options and timing and get back to you.",
 "general": "Thanks for your interest in the {item} (${price}). Happy to answer questions - what would you like to know?",
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--item", required=True)
    ap.add_argument("--price", required=True)
    ap.add_argument("--buyer-msg", required=True)
    a = ap.parse_args()
    kind = classify(a.buyer_msg)
    print(f"Intent: {kind}")
    print("Draft (seller approval required before sending):")
    print(DRAFTS[kind].format(item=a.item, price=a.price))
    print("Guardrails: no price commitment, no meetup commitment, no invented specs.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
