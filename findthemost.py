from collections import Counter


text = input().strip()
k = int(input())

kmer_counts = Counter(
    text[start:start + k]
    for start in range(len(text) - k + 1)
)

if kmer_counts:
    highest_count = max(kmer_counts.values())
    most_frequent = [
        kmer for kmer, count in kmer_counts.items()
        if count == highest_count
    ]
print(" ".join(most_frequent))