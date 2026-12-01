from collections import Counter
from functools import reduce


def solve(input_text: str) -> int | str:
    c = Counter([int(line) for line in input_text.strip().splitlines()])
    return reduce(lambda x, y: x * y, [count[0] for count in c.most_common()[-1:-4:-1]])
