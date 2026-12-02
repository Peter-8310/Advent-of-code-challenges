with open('day2input.txt', 'r') as f:
    k:str = f.read()

hmap:dict = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6
}

k = "r" + k
c = 0
# 1, 3, 6, 1, 5
for i in range(len(k)- 1):
    d = ((hmap[k[i+1]] - hmap[k[i]] - 1) % 6) + 1
    if d == 0:
        d += 6
    c += d

    
print(c)