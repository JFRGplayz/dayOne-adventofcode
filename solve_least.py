from collections import Counter
from pathlib import Path
from math import prod

ids = [int(x) for x in Path(__file__).parent.joinpath("input.txt").read_text().split()]
ranked = Counter(ids).most_common();

bottom_three = sorted(ranked, key=lambda x: x[1])[:3]

for number, frequency in bottom_three:
    print(f"{number}: {frequency}");

numbers = [number for number, frequency in bottom_three]

print("Bottom three:", numbers);
print("Product:", prod(numbers));
