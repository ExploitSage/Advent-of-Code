from sys import stdin

barcodes = [line.strip() for line in stdin.read().splitlines()]

def get_num_instructions(barcodes):
    instructions = 0

    for barcode in barcodes:
        for i in range(len(barcode)):
            prefix = list(barcode[:i+1])
            suffix = list(barcode[i+1:])

            can_repeat = True
            for idx, s_code in enumerate(suffix):
                p_code = prefix[idx%len(prefix)]
                if s_code == "?":
                    continue
                if p_code == "?":
                    prefix[idx%len(prefix)] = s_code
                    continue
                if p_code == s_code:
                    continue
                can_repeat = False
                break
            
            if can_repeat:
                instructions+=len(prefix)
                break
    return instructions

print(get_num_instructions(barcodes))
print(get_num_instructions(["".join(barcodes)]))
