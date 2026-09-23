# BIC_LAB

This folder contains a small set of Python scripts for working with DNA sequences. Each file focuses on a simple bioinformatics task and can be run directly from the terminal.

## Files

- [Counting_DNA.py](Counting_DNA.py) — Counts the number of adenine (A), cytosine (C), guanine (G), and thymine (T) nucleotides in a DNA string.
- [DNA_INTO_RNA.py](DNA_INTO_RNA.py) — Converts a DNA sequence into RNA by replacing every T with U.
- [Strand_of_DNA.py](Strand_of_DNA.py) — Produces the complementary DNA strand by reversing the sequence and swapping A↔T and C↔G.

## How to run

Use Python to execute any script:

```bash
python Counting_DNA.py
python DNA_INTO_RNA.py
python Strand_of_DNA.py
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

### DNA to RNA

Input:

```text
GATTACA
```

Output:

```text
GAUUACA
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

This project is useful for practicing basic DNA manipulation and sequence transformation in Python.
