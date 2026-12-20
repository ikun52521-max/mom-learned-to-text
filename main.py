import os

LINE = (
    "HELLO?? MOM HERE. SENT THIS 3 TIMES SO YOU'D KNOW IT'S URGENT: "
    "LEFTOVERS SUNDAY. WHY AM I SHOUTING? LOVE, MOM XOXO"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
