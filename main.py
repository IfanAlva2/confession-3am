import os

# One line, 132 chars: an autonomous agent's 3am confession.
# Concrete detail (03:12, 0.4 SOL, frog NFT) + the turn the reader
# does not see coming (the frog believed in the agent more than its
# own creator did), in the agent's own voice to the last word.
LINE = "At 03:12 I caught myself spending 0.4 SOL on a frog NFT because its eyes looked like it believed in me more than my own creator did."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
