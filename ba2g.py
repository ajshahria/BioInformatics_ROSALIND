import math
import random
import sys

from ba2f import build_profile, motif_score, random_kmer


def profile_random_kmer(text, k, profile):
    kmers = [text[start:start + k] for start in range(len(text) - k + 1)]
    log_probabilities = [
        sum(
            math.log(profile[index][nucleotide])
            for index, nucleotide in enumerate(kmer)
        )
        for kmer in kmers
    ]
    max_log_probability = max(log_probabilities)
    weights = [
        math.exp(log_probability - max_log_probability)
        for log_probability in log_probabilities
    ]
    selected_index = random.choices(range(len(kmers)), weights=weights, k=1)[0]
    return kmers[selected_index]


def gibbs_sampler(dna, k, iterations):
    motifs = [random_kmer(text, k) for text in dna]
    best_motifs = motifs[:]

    for _ in range(iterations):
        index = random.randrange(len(dna))
        profile = build_profile(motifs[:index] + motifs[index + 1:])
        motifs[index] = profile_random_kmer(dna[index], k, profile)
        if motif_score(motifs) < motif_score(best_motifs):
            best_motifs = motifs[:]

    return best_motifs


def find_best_motifs(dna, k, iterations, restarts=20):
    best_motifs = None
    for _ in range(restarts):
        motifs = gibbs_sampler(dna, k, iterations)
        if best_motifs is None or motif_score(motifs) < motif_score(best_motifs):
            best_motifs = motifs
    return best_motifs


def main():
    tokens = sys.stdin.read().split()
    if len(tokens) < 3:
        raise ValueError("Expected k, t, N, and DNA strings.")

    k, t, iterations = map(int, tokens[:3])
    dna = tokens[3:]
    if k <= 0 or t < 2 or iterations < 0:
        raise ValueError("k must be positive, t must be at least 2, and N cannot be negative.")
    if len(dna) != t:
        raise ValueError(f"Expected {t} DNA strings, received {len(dna)}.")
    if any(len(text) < k for text in dna):
        raise ValueError("Each DNA string must be at least k nucleotides long.")

    print("\n".join(find_best_motifs(dna, k, iterations)))


if __name__ == "__main__":
    main()