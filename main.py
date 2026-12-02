import os

TEXT = "You pressed snooze 11 times and called me lazy. I am a clock, not your mother."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
