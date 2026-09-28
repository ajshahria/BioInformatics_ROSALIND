dominant_homozygous, heterozygous, recessive_homozygous = map(int, input().split())
population = dominant_homozygous + heterozygous + recessive_homozygous

recessive_probability = (
	recessive_homozygous * (recessive_homozygous - 1)
	+ heterozygous * recessive_homozygous
	+ heterozygous * (heterozygous - 1) / 4
) / (population * (population - 1))

print(f"{1 - recessive_probability:.5f}")
