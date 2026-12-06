import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> int:
    
    waypoints = list('roygbv')
    pos_lst: list[str] = list(s.strip())

    p = {c: i for i, c in enumerate(waypoints)}
    cnts = {c: s.count(c) for c in "roygbv" if c in s} 
    cur = 'r'
    ttl = 0

    while cnts:
        nxt = max(cnts, key=lambda c: (p[c] - p[cur]) % 6 or 6) 
        ttl += ((p[nxt] - p[cur]) % 6 or 6)
        ttl += (cnts[nxt] - 1) * 6

        cur = nxt
        del cnts[nxt]

    # TODO: implement solution here!
    return ttl


INPUT_S = '''\
vrvbvg
'''
EXPECTED = 33

INPUT_T = '''\
roygbvroygbvroygbv
'''

EXPECTED_T = 103


@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S, EXPECTED),
        (INPUT_T, EXPECTED_T),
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
