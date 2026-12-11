# file: isinstance.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌

import logging
import pandas as pd
import numpy as np
from pathlib import Path
from icecream import ic

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


sample_input: str = "Just a random phrase"
ic(sample_input)

# integer check
check_if_integer: bool = isinstance(sample_input, int)
check_if_not_integer: bool = not isinstance(sample_input, int)
ic(check_if_integer, check_if_not_integer)

# float check
check_if_float: bool = isinstance(sample_input, float)
check_if_not_float: bool = not isinstance(sample_input, float)
ic(check_if_float, check_if_not_float)

# List check
check_if_list: bool = isinstance(sample_input, list)
check_if_not_list: bool = not isinstance(sample_input, list)
ic(check_if_list, check_if_not_list)

# numpy array check
check_if_nparray: bool = isinstance(sample_input, np.ndarray)
check_if_not_nparray: bool = not isinstance(sample_input, np.ndarray)
ic(check_if_nparray, check_if_not_nparray)

# numeric check (integer or float)
check_if_numeric: bool = isinstance(sample_input,(int, float))
check_if_not_numeric: bool =  not isinstance(sample_input,(int, float))
ic(check_if_numeric, check_if_not_numeric)

# List or numpy array 
check_if_list_or_array: bool = isinstance(sample_input,(list, np.ndarray))
check_if_not_list_or_array: bool = not isinstance(sample_input,(list, np.ndarray))
ic(check_if_list_or_array, check_if_not_list_or_array)

# pandas dataframe check
check_if_df: bool = isinstance(sample_input, pd.DataFrame)
check_if_not_df: bool = not isinstance(sample_input, pd.DataFrame)
ic(check_if_df, check_if_not_df)

# Path check
check_if_Path: bool = isinstance(sample_input, Path)
check_if_not_Path: bool = not isinstance(sample_input, Path)
ic(check_if_Path, check_if_not_Path)