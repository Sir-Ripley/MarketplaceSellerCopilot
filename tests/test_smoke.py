#!/usr/bin/env python3
"""Smoke test: intent classification, no commitments in drafts."""
import subprocess, sys, pathlib
script = pathlib.Path(__file__).parent.parent / "scripts" / "draft_reply.py"
out = subprocess.run([sys.executable, str(script), "--item", "Pool", "--price", "400",
                      "--buyer-msg", "Would you take 300?"], capture_output=True, text=True).stdout
assert "Intent: offer" in out and "approval required" in out
assert "300" not in out.split("Draft")[1].split("Guardrails")[0]
print("PASS marketplace-seller-copilot")
