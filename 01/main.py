import math
import pandas as pd

from utils import get_input_in_folder


if __name__ == "__main__":
    input = get_input_in_folder("01")

    df = pd.DataFrame(input.split('\n'), columns=["value"])

    top_3 = df.value.value_counts()[:3].index.astype(int).to_list()
    lower_3 = df.value.value_counts()[-3:].index.astype(int).to_list()

    prod_top_code = math.prod(top_3)
    prod_lower_code = math.prod(lower_3)

    print(f'top code: {prod_top_code}')
    print(f'lower code: {prod_lower_code}')
