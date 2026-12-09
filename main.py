import os

LINE = "I snoozed my 7 a.m. alarm nine times, then emailed my boss from bed blaming traffic I hadn't even stood up to meet yet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
