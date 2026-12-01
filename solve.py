from collections import Counter
from pathlib import Path
from math import prod

ids = [int(x) for x in Path(__file__).parent.joinpath("input.txt").read_text().split()]
ranked = Counter(ids).most_common()

for number, frequency in ranked[:10]:
    print(f"{number}: {frequency}")

top_three = [number for number, frequency in ranked[:3]]

print("Top three:", top_three)
print("Product:", prod(top_three))
