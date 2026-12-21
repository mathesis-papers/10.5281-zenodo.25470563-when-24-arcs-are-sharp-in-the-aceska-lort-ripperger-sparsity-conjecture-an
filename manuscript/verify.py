"""Check the two orientation certificates in Table 1 of note.tex."""

from collections import deque
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(vertices, targets, displayed_sums, expected):
    arcs = [(tail, head) for tail, row in targets.items() for head in row]
    arc_set = set(arcs)
    require(len(arcs) == len(arc_set) == expected, 'wrong number of distinct arcs')
    require(all(tail != head and head in vertices and (head, tail) not in arc_set
                for tail, head in arcs), 'not a simple orientation on labels 1 through 14')
    incoming = {label: [] for label in vertices}
    for tail, head in arcs:
        incoming[head].append(tail)
    for label in vertices:
        require(sum(incoming[label]) == sum(targets[label]) == displayed_sums[label],
                f'neighbor sums do not agree at label {label}')
    queue = deque([1])
    reached = {1}
    while queue:
        label = queue.popleft()
        for neighbor in (*incoming[label], *targets[label]):
            if neighbor not in reached:
                reached.add(neighbor)
                queue.append(neighbor)
    require(reached == vertices, 'underlying graph is disconnected')
    print(f'{expected} arcs: connected orientation; labels 1 through 14; all weights zero.')


def main():
    text = Path(__file__).with_name('note.tex').read_text(encoding='utf-8')
    rows = re.findall(r'^([0-9]+) & ([0-9, ]+) & ([0-9]+) & ([0-9, ]+) & ([0-9]+)\\\\$',
                      text, re.MULTILINE)
    vertices = set(range(1, 15))
    require(len(rows) == 14 and {int(row[0]) for row in rows} == vertices, 'wrong vertex labels')
    for expected, column in ((23, 1), (22, 3)):
        targets = {int(row[0]): [int(value) for value in row[column].split(',')] for row in rows}
        shown = {int(row[0]): int(row[column + 1]) for row in rows}
        check(vertices, targets, shown, expected)


if __name__ == '__main__':
    main()
