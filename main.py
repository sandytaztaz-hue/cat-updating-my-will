import os

line = "Sorry, boss, I can't come in: I woke up with a fever, chills, and a cough so dramatic my neighbor sent flowers and my cat is updating my will."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
