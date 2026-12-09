import os

LINE = "Your session expired. Everything since your last save is now hearsay."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
