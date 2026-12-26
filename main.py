import os

LINE = (
    "2026 was a student film with no budget: I spent it begging AI "
    "subscriptions to make me rich, and the plot twist is I now need "
    "a $2 bounty to afford them."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
