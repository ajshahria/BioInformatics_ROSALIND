import math
import random
import sys


NUCLEOTIDES = "ACGT"


def build_profile(motifs):
    k = len(motifs[0])
    profile = [{nucleotide: 1 for nucleotide in NUCLEOTIDES} for _ in range(k)]

    for motif in motifs:
        for index, nucleotide in enumerate(motif):
            profile[index][nucleotide] += 1

    denominator = len(motifs) + len(NUCLEOTIDES)
    return [
        {nucleotide: count / denominator for nucleotide, count in column.items()}
        for column in profile
    ]


def most_probable_kmer(text, k, profile):
    best_kmer = text[:k]
    best_log_probability = float("-inf")

    for start in range(len(text) - k + 1):
        kmer = text[start:start + k]
        log_probability = sum(
            math.log(profile[index][nucleotide])
            for index, nucleotide in enumerate(kmer)
        )
        if log_probability > best_log_probability:
            best_kmer = kmer
            best_log_probability = log_probability

    return best_kmer


def motif_score(motifs):
    score = 0
    for column in zip(*motifs):
        score += len(motifs) - max(column.count(nucleotide) for nucleotide in NUCLEOTIDES)
    return score


def random_kmer(text, k):
    start = random.randrange(len(text) - k + 1)
    return text[start:start + k]


def randomized_motif_search(dna, k):
    motifs = [random_kmer(text, k) for text in dna]
    best_motifs = motifs[:]

    while True:
        profile = build_profile(motifs)
        motifs = [most_probable_kmer(text, k, profile) for text in dna]
        if motif_score(motifs) < motif_score(best_motifs):
            best_motifs = motifs[:]
        else:
            return best_motifs


def find_best_motifs(dna, k, restarts=1000):
    best_motifs = None
    for _ in range(restarts):
        motifs = randomized_motif_search(dna, k)
        if best_motifs is None or motif_score(motifs) < motif_score(best_motifs):
            best_motifs = motifs
    return best_motifs


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) < 2:
        raise ValueError("Expected k, t, and DNA strings.")

    k, t = map(int, tokens[:2])
    dna = tokens[2:]
    if k <= 0 or t <= 0:
        raise ValueError("k and t must be positive integers.")
    if len(dna) != t:
        raise ValueError(f"Expected {t} DNA strings, received {len(dna)}.")
    if any(len(text) < k for text in dna):
        raise ValueError("Each DNA string must be at least k nucleotides long.")

    print("\n".join(find_best_motifs(dna, k)))


if __name__ == "__main__":
    main()