import os

ENTRY = "The robots moved in, labelled my fridge 'low battery', and sleep standing up in the hallway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
