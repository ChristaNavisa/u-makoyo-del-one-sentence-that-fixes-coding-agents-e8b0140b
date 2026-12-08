import os

# One system prompt line for AI coding agents: close the verification loop.
# No claim of "done" before the tests pass; anything unverifiable is stated.
SENTENCE = "Never claim a task is done until the tests pass; if you cannot run them, say exactly what you could not verify."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
