import os


def get_root_dir():
    return os.path.dirname(os.path.abspath(__file__))


def get_input_in_folder(folder: str) -> str:
    with open(f"{get_root_dir()}/{folder}/input.txt", "r") as f:
        return f.read()
