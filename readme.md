# BIC_LAB

This folder contains a small set of Python scripts for solving introductory bioinformatics problems. Each file focuses on a simple task and can be run directly from the terminal.

## Files

- [Counting_DNA.py](Counting_DNA.py) — Counts the number of adenine (A), cytosine (C), guanine (G), and thymine (T) nucleotides in a DNA string.
- [counting_point.py](counting_point.py) — Calculates the Hamming distance between two equal-length DNA strings.
- [DNA_INTO_RNA.py](DNA_INTO_RNA.py) — Converts a DNA sequence into RNA by replacing every T with U.
- [finding_a_motif.py](finding_a_motif.py) — Finds all positions where a motif appears as a substring in a DNA string.
- [ba2h.py](ba2h.py) — Computes the distance between a DNA pattern and a collection of DNA strings.
- [ba2f.py](ba2f.py) — Searches for motifs using randomized motif search.
- [ba2g.py](ba2g.py) — Searches for motifs using Gibbs sampling.
- [ba3a.py](ba3a.py) — Generates the lexicographically sorted k-mer composition of a DNA string.
- [ba3b.py](ba3b.py) — Reconstructs the string spelled by an ordered genome path.
- [ba3c.py](ba3c.py) — Constructs the overlap graph of a collection of k-mers.
- [ba3d.py](ba3d.py) — Constructs the de Bruijn graph of a string.
- [ba3e.py](ba3e.py) — Constructs the de Bruijn graph of k-mers, preserving repeated edges.
- [ba3f.py](ba3f.py) — Finds an Eulerian cycle in a directed graph.
- [ba3g.py](ba3g.py) — Finds an Eulerian path in a directed graph.
- [ba3h.py](ba3h.py) — Reconstructs a string from its k-mer composition using ba3e.py and ba3g.py.
- [ba3i.py](ba3i.py) — Generates a k-universal circular binary string using ba3e.py and ba3g.py.
- [translating_RNA.py](translating_RNA.py) — Translates an RNA sequence into a protein string using the RNA codon table.
- [Strand_of_DNA.py](Strand_of_DNA.py) — Produces the reverse complement of a DNA sequence by reversing it and swapping A↔T and C↔G.
- [identifying_DNA.py](identifying_DNA.py) — Finds the labeled FASTA sequence with the highest GC-content.
- [mendels_first_low.py](mendels_first_low.py) — Calculates the probability that two selected organisms produce offspring with the dominant phenotype.
- [rabbits_relations.py](rabbits_relations.py) — Calculates the rabbit population after a specified number of months.

## How to run

Use Python to execute any script from this folder:

```bash
python Counting_DNA.py
python counting_point.py
python DNA_INTO_RNA.py
python finding_a_motif.py
python ba2h.py
python ba2f.py
python ba2g.py
python ba3a.py
python ba3b.py
python ba3c.py
python ba3d.py
python ba3e.py
python ba3f.py
python ba3g.py
python ba3h.py
python ba3i.py
python translating_RNA.py
python Strand_of_DNA.py
python identifying_DNA.py
python mendels_first_low.py
python rabbits_relations.py
```

## Examples

### Counting DNA

Input:

```text
ACGT
```

Output:

```text
1 1 1 1
```

### Hamming distance

Input:

```text
GAGCCTACTAACGGGAT
CATCGTAATGACGGCCT
```

Output:

```text
7
```

### DNA to RNA

Input:

```text
GATTACA
```

Output:

```text
GAUUACA
```

### Finding a motif

Input:

```text
GATATATGCATATACTT
ATAT
```

Output:

```text
2 4 10
```

### Translating RNA

Input:

```text
AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA
```

Output:

```text
MAMAPRTEINSTRING
```

### Complementary DNA strand

Input:

```text
ACGT
```

Output:

```text
ACGT
```

> The reverse-complement logic transforms the strand in the opposite direction while preserving the base pairing rule.

### Identifying DNA by GC-content

Input FASTA records into `identifying_DNA.py`. Finish interactive input with a blank line, or redirect input from a file.

Output:

```text
Rosalind_0808
60.919540
```

### Rabbit relations

Input:

```text
5 3
```

Output:

```text
19
```

### Mendel's First Law

Input:

```text
2 2 2
```

Output:

```text
0.78333
```

This project is useful for practicing basic DNA manipulation and sequence transformation in Python.
