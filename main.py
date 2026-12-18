import os

ENTRY = "At midnight I open the fridge and negotiate with the leftover rice like a hostage negotiator, knowing full well I'll eat it standing up in the dark while telling myself this is meal prep."

os.makedirs("/output", exist_ok=True)
with open("/output/line.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
