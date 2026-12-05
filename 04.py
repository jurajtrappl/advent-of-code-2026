from collections import Counter
from itertools import batched, zip_longest

with open("04.in", "r") as f:
    barcodes = [line.strip() for line in f.readlines()]
    
def fits(positions):
    counts = Counter(positions)
    if len(counts) == 1:
        # either all ? or all the same letter
        return True
    elif len(counts) > 2:
        # atleast two letters
        return False
    
    # now we have only length 2
    if "?" not in counts:
        # two different letters and no ?
        return False
    
    # there is a letter and ? which is fine
    return True
    
def find_barcode_reprint(barcode):
    solved, k = False, 1
    while not solved:
        partitions = batched(barcode, k)
        ok_by_positions = True
        for ith_positions in zip_longest(*partitions, fillvalue="?"):
            if not fits(ith_positions):
                ok_by_positions = False
        
        if ok_by_positions:
            solved = True
            break
        
        k += 1
    return k
    
min_instructions_to_reprint = sum([find_barcode_reprint(barcode) for barcode in barcodes])
print(min_instructions_to_reprint)

print(find_barcode_reprint("".join(barcodes)))