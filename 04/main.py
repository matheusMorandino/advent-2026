import itertools
import math
from typing import List, Set, Dict

from tqdm import tqdm

from utils import get_input_in_folder


def barcodes_list(input: str) -> List[str]:
    return input.splitlines()


def decompose_barcode(barcode: str) -> Set[str]:
    return set(list(barcode))


def barcode_markers(barcode: str) -> Dict[str, int]:
    return {
        pos: marker
        for pos, marker
        in enumerate(barcode)
        if marker != '?'
    }


def make_permutations(itens: List[str], n: int) -> List[str]:
    perms = [
        ''.join(p)
        for p in itertools.product(itens, repeat=n)
        if decompose_barcode(p) == set(itens)
    ]

    return perms


def check_sequence(barcode: str, seq: str) -> bool:
    bar_test = seq * (math.ceil(len(barcode) / len(seq)))
    bar_test = bar_test[:len(barcode)]

    return all([bar_test[pos] == val for pos, val in barcode_markers(barcode).items()])


def min_generator_sequence(barcode: str) -> str:
    """
    Returns the minimum sequence that can generate the given barcode, considering the '?' as a wildcard character.
    """
    items = sorted(set(barcode) - {"?"})
    if not items:
        return "?"

    for size in range(len(items), len(barcode) + 1):
        sequence = ["?"] * size

        for pos, char in enumerate(barcode):
            if char == "?":
                continue

            index = pos % size
            if sequence[index] not in ("?", char):
                break

            sequence[index] = char
        else:
            return "".join(char if char != "?" else items[0] for char in sequence)

    return ""


if __name__ == '__main__':
    input_data = get_input_in_folder('04').replace('\n', '')

    seqs = []
    for barcode in tqdm(barcodes_list(input_data), desc="Processing barcodes", unit="barcode"):
        seq = min_generator_sequence(barcode)
        seqs.append(seq)
        tqdm.write(f"{barcode} / {seq} / {len(seq)}")

    print(f">> {sum([len(seq) for seq in seqs])}")
