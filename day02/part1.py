import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')


def compute(s: str) -> int:
    
    waypoints = list('roygbv')
    pos_lst: list[str] = list(s.strip())

    p = {c: i for i, c in enumerate(waypoints)}
   
    cur = p['r']
    n = len(waypoints)
    ttl = 0

    for m in pos_lst:
        target = p[m]
        ttl += (target - cur) % n or n
        cur = target

    # TODO: implement solution here!
    return ttl


INPUT_S = '''\
vbgyor
'''
EXPECTED = 30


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
