sequence = input().strip()

print(*(sequence.count(nucleotide) for nucleotide in "ACGT"))
