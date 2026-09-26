first = input().strip()
second = input().strip()

distance = sum(base_one != base_two for base_one, base_two in zip(first, second))
print(distance)
