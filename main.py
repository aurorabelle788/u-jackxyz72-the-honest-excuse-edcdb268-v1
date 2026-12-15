import os

LINE = "Sorry, I said I'd start after lunch on Monday, then kept it open in a tab for three days like that counted as working on it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
