# BIC_LAB

This folder contains a small set of Python scripts for solving introductory bioinformatics problems. Each file focuses on a simple task and can be run directly from the terminal.

## Files

- [Counting_DNA.py](Counting_DNA.py) — Counts the number of adenine (A), cytosine (C), guanine (G), and thymine (T) nucleotides in a DNA string.
- [counting_point.py](counting_point.py) — Calculates the Hamming distance between two equal-length DNA strings.
- [DNA_INTO_RNA.py](DNA_INTO_RNA.py) — Converts a DNA sequence into RNA by replacing every T with U.
- [finding_a_motif.py](finding_a_motif.py) — Finds all positions where a motif appears as a substring in a DNA string.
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
