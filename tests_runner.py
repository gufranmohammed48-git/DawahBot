import sys
import os

sys.path.append('.')

from core.llm_client import generate_dawah_response
from core.rag_engine import get_retrieved_context

print("[1/3] Testing RAG Engine...")
ctx = get_retrieved_context("Is the Quran preserved?")
print(f"    RAG Context Keys: {list(ctx.keys())}")

print("[2/3] Testing Seeker Mode LLM response...")
res_seeker = generate_dawah_response("Is the Quran textually preserved?", ctx['context_text'], mode='seeker')
assert "Bismillah" in res_seeker or "Preservation" in res_seeker, "Seeker response invalid"
print("    [OK] Seeker Mode Test Passed!")

print("[3/3] Testing Dawah Simulator Mode LLM response...")
res_sim = generate_dawah_response("Act as a skeptic asking about morality", "", mode='simulator')
assert "Dawah Simulator" in res_sim or "perspective" in res_sim, "Simulator response invalid"
print("    [OK] Dawah Simulator Test Passed!")

print("\n[SUCCESS] All unit & integration tests passed cleanly!")
