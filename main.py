import os

LINE = "Meals: mystery pâté. Bed: occupied by the manager. Staff: devoted, dim, mine — three stars, no refund requested."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
