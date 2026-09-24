import sys


lines = []
for raw_line in sys.stdin:
	line = raw_line.strip()
	if not line:
		break
	lines.append(line)

records = []
current_id = None
current_sequence = []

for line in lines:
	if line.startswith(">"):
		if current_id is not None:
			records.append((current_id, "".join(current_sequence)))
		current_id = line[1:]
		current_sequence = []
	else:
		current_sequence.append(line)

if current_id is not None:
	records.append((current_id, "".join(current_sequence)))

best_id, best_gc = records[0][0], -1.0

for record_id, sequence in records:
	gc_content = 100 * (sequence.count("G") + sequence.count("C")) / len(sequence)
	if gc_content > best_gc:
		best_id, best_gc = record_id, gc_content

print(best_id)
print(f"{best_gc:.6f}")
