from sys import stdin

barcode = "".join([line.strip() for line in stdin.read().splitlines()])

instructions = 0

for i in range(len(barcode)):
    prefix = list(barcode[:i+1])
    suffix = list(barcode[i+1:])

    for idx, s_code in enumerate(suffix):
        p_code = prefix[idx%len(prefix)]
        if s_code == "?":
            continue
        if p_code == "?":
            prefix[idx%len(prefix)] = s_code
            continue
        if p_code == s_code:
            continue
        break
    else:
        instructions+=len(prefix)
        break

print(instructions)
