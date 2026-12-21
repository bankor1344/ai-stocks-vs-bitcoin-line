import os

ENTRY = "AI stocks beat Bitcoin over the next year: hyperscalers turn capex into earnings every quarter, while Bitcoin needs new buyers just to defend its price."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
