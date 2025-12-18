from collections import defaultdict
import sys
import os

# Load the romaji conversion table
def load_romaji_table(path):
    table = defaultdict(list)
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            romaji, kana = line.strip().split()
            table[kana].append(romaji)
    return table


# Dynamic Programming to find minimum keystroke romaji sequence
def kana_to_romaji_dp(kana_text, table):
    n = len(kana_text)
    dp = [[] for _ in range(n + 1)]
    dp[0] = [([], 0)]  # empty list of segments

    for i in range(n):
        for romaji_list, cost in dp[i]:
            for j in range(1, 4):  # check up to 3-char kana parts
                if i + j <= n:
                    part = kana_text[i:i+j]
                    if part in table:
                        for romaji in table[part]:
                            new_list = romaji_list + [romaji]
                            new_cost = cost + len(romaji)

                            if not dp[i + j]:
                                dp[i + j] = [(new_list, new_cost)]
                            else:
                                current_min = dp[i + j][0][1]
                                if new_cost < current_min:
                                    dp[i + j] = [(new_list, new_cost)]
                                elif new_cost == current_min:
                                    dp[i + j].append((new_list, new_cost))

    return dp[n]

table_path = os.environ.get("ROMAN_TABLE_PATH")
if not table_path:
    print("❌ Environment variable 'ROMAN_TABLE_PATH' is not set.")
    sys.exit(1)

table = load_romaji_table(table_path)

while True:
    print("====================")
    #print(f"Original String: {kana_text}")
    kana_text=input("Original String: ")
    if kana_text=='exit':
        break
    results = kana_to_romaji_dp(kana_text, table)
    for r_list, c in results:
        print(f"✅ {' '.join(r_list)}  (keystrokes: {c})")
