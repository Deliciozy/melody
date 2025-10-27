# Normal melody
melody = ["C", "D", "E", "F", "G"]
print("The melody is:", " ".join(melody))

# Combine several melody
melody1 = ["C", "D", "E"]
melody2 = ["F", "G", "A"]
melody3 = ["B", "C"]

all_melodies = [melody1, melody2, melody3]

# flatten
all_notes = []
for m in all_melodies:
    all_notes.extend(m)

print("Flattened melody:", all_notes)