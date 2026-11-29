# Part F: memory and multiplies exact search needs as the corpus grows.

for n in (7_838, 1_000_000, 100_000_000):
    gb = n * 3072 * 4 / 1e9
    print(f"{n:>11,} chunks {gb:7.1f} GB {n * 3072:>16,} multiplies")
