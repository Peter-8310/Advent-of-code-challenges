from collections import Counter

l = []
with open("day1input.txt", "r") as f:
    l = f.readlines()

counts = dict(Counter(map(lambda x: int(x.strip()), l)))

hmap = dict(sorted(counts.items(), key=lambda items: items[1]))

print(list(hmap.keys())[:3])
j = 1
for i in list(hmap.keys())[:3]:
    j *= i

print(j)