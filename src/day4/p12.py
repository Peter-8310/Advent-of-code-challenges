def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for length in range(1, n + 1):
        valid = True
        for offset in range(length):
            seen = None
            for i in range(offset, n, length):
                char = barcode[i]
                if char != '?':
                    if seen is None:
                        seen = char
                    elif seen != char:
                        valid = False
                        break
            if not valid:
                break
        if valid:
            return length
    return n


samples = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
with open('day4input.txt') as f:
    samples = list(map(lambda x:x.strip(), f.readlines()))

print("Part 1 sample sum:", sum(min_instructions(b) for b in samples))  # 3 + 2 + 5 + 4 + 1 + 1 = 16
print("Part 2 sample:", min_instructions("".join(samples)))