#!/usr/bin/env python3
"""Finite shell counts for the even and odd honeycomb cylinders."""

import argparse
from collections import deque
from pathlib import Path


def shell_formula(width, distance):
    if distance == 0:
        return 1
    if distance < width:
        return 3 * distance
    if distance == width:
        return 3 * width - width // 2 - 1
    return 2 * width


def count_shells(width, max_radius):
    first_step, second_step = (width + 1) // 2, width // 2

    def vertex(label, first, second):
        translate, remainder = divmod(first, first_step)
        return label, remainder, second - translate * second_step

    origin = (0, 0, 0)
    queue = deque([(origin, 0)])
    visited = {origin}
    counts = [0] * (max_radius + 1)
    while queue:
        (label, first, second), radius = queue.popleft()
        counts[radius] += 1
        if radius == max_radius:
            continue
        step = 2 * label - 1
        for neighbor in (
            vertex(1 - label, first, second),
            vertex(1 - label, first + step, second),
            vertex(1 - label, first, second + step),
        ):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, radius + 1))
    return counts


def check_bfile(path, first_width):
    values = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            _, value = map(int, line.split())
            values.append(value)
    if not values:
        raise ValueError(f'No values in {path}')
    diagonal = 0
    offset = 0
    while offset < len(values):
        for radius in range(diagonal + 1):
            if offset == len(values):
                break
            width = first_width + 2 * (diagonal - radius)
            count = count_shells(width, radius)[radius]
            if count != values[offset]:
                raise ValueError((offset, width, radius, count, values[offset]))
            offset += 1
        diagonal += 1
    return len(values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--even-bfile', type=Path)
    parser.add_argument('--odd-bfile', type=Path)
    args = parser.parse_args()
    maximum_width, maximum_radius = 64, 128
    for width in range(1, maximum_width + 1):
        for radius, count in enumerate(count_shells(width, maximum_radius)):
            expected = shell_formula(width, radius)
            if count != expected:
                raise ValueError((width, radius, count, expected))
    print('Origin A(0,0): shell formula matches BFS for 8,256 pairs, '
          'widths 1–64 and radii 0–128.')
    for path, width, source in ((args.even_bfile, 2, 'A329512'),
                                (args.odd_bfile, 1, 'A329515')):
        if path is not None:
            print(f'{source}: {check_bfile(path, width)} tabulated terms match BFS.')


if __name__ == '__main__':
    main()
