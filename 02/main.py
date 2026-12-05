import pandas as pd

from collections import Counter
from typing import List, Tuple
from utils import get_input_in_folder


def build_dist_map(seq):
    dists = pd.DataFrame(index=seq, columns=seq)
    dists = pd.Series(
        dists.stack().index.map(
            lambda coord:
                (
                    abs(seq.index(coord[0]) - seq.index(coord[1]))
                    if seq.index(coord[0]) < seq.index(coord[1])
                    else 6 - abs(seq.index(coord[0]) - seq.index(coord[1]))
                )
                if coord[0] != coord[1]
                else 6
        ),
        index= dists.stack().index
    ).unstack()

    return dists


def make_step_list(path: str) -> List[Tuple]:
    step_list = []
    path = 'r' + path
    for pos in range(len(path) - 1):
        step_list.append((path[pos], path[pos + 1]))

    return step_list


def maximize_path(path: str) -> str:
    point_count = dict(Counter(path))

    max_path = ''
    current_point = 'r'
    while len(point_count) > 0:
        dist_row = DIST_MAP[point_count.keys()].to_dict("index")[current_point]
        max_dist_point = max(dist_row, key=dist_row.get)

        max_path = max_path + max_dist_point * point_count[max_dist_point]
        point_count.pop(max_dist_point)

        current_point = max_dist_point

    return max_path



SEQ = ['r', 'o', 'y', 'g', 'b', 'v']
DIST_MAP = build_dist_map(SEQ)

if __name__ == '__main__':
    input_txt = get_input_in_folder('02').replace('\n', '')

    # step_list = make_step_list(input_txt)
    #
    # dist_steps = [DIST_MAP.at[step[0], step[1]].item() for step in step_list]
    #
    # print(DIST_MAP)
    # print(dist_steps)
    # print(sum(dist_steps))

    max_path = maximize_path(input_txt)

    step_list = make_step_list(max_path)
    dist_steps = [DIST_MAP.at[step[0], step[1]].item() for step in step_list]

    print(DIST_MAP)
    print(input_txt)
    print(max_path)
    print(dist_steps)
    print(sum(dist_steps))
