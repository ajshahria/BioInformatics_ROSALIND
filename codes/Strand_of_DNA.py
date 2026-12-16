sequence = input().strip()

print(sequence[::-1].translate(str.maketrans("ACGT", "TGCA")))
