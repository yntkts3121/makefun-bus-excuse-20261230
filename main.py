import os

ENTRY = "Darling, I saw you waving in my wing mirror\u2014I just assumed it was applause, because my timetable doesn't leave room to stop for gestures that small."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
