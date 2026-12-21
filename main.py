import os

ENTRY = "AI stocks win in a year: hyperscalers turn capex into earnings every quarter, while Bitcoin must find new buyers just to defend its price."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
