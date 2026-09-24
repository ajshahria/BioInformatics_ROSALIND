months, litter_size = map(int, input().split())

previous_two = 1
previous_one = 1

for _ in range(3, months + 1):
	current = previous_one + litter_size * previous_two
	previous_two, previous_one = previous_one, current

print(previous_one if months > 1 else previous_two)
