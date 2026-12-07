
input_file = "./Advent_of_Code_2026/Advent_of_Code_2026_Day_1/input.txt"

counts = {}

def add_or_append(d, s):
    if s in d:
        d[s] += 1
    else:
        d[s] = 1

with open(input_file, "r") as file:
    for s in file.readlines():
        s = s.strip()
        if not s: 
            continue
        
        add_or_append(counts, s)

def main():
    flatten = [(key, val) for key, val in counts.items()]
    flatten.sort(key = lambda x: x[1], reverse=True)

    mc = 1
    for x in flatten[:3]:
        mc *= int(x[0])
        
    flatten.sort(key = lambda x: x[1])
        
    lc = 1
    for x in flatten[:3]:
        lc *= int(x[0])

    print(f"Most commone IDS (Part 1): {mc}")
    print(f"Least common IDS (Part 2): {lc}")

main()