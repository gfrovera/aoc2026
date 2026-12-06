import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> int:
    grid = s.splitlines()

    count = 0
    t_pos = set()
    rows = len(grid)
    cols = len(grid[0])

    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == '#':
                t_pos.add((r,c))

    for r, c in t_pos:
        max_side = min(rows - r - 1, cols - c - 1)

        for side in range(1, max_side + 1):
    
            if all(
                corner in t_pos for corner in (
                    (r, c + side),
                    (r + side, c),
                    (r + side, c + side),
                )
            ):
                count += 1


    # TODO: implement solution here!
    return count


INPUT_S = '''\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
'''
EXPECTED = 2


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
    ),
)
def test(input_s: str, expected: int) -> None:
    assert compute(input_s) == expected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('data_file', nargs='?', default=INPUT_TXT)
    args = parser.parse_args()

    with open(args.data_file) as f, support.timing():
        print(compute(f.read()))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
