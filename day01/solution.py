""" --- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1"""

import math
import sys
from pathlib import Path


def get_data(filename):
    """
    Read and return the content of a file.

    Parameters:
    filename (str): The path to the file to be read.

    Returns:
    list: The entire content of the file as a list of integers.
    """
    with open(Path(__file__).parent / filename, "r") as file:
        file_content = file.read()
        list_of_lines = file_content.split("\n")
        data = []
        for line in list_of_lines:
            item = int(line.strip())
            data.append(item)
        return data


def get_answer(input_data):
    """
    Calculate the answers for AoC tasks.

    Parameters:
    input_data (str): Multiline string data to be processed.

    Returns:
    tuple: A tuple of two elements - answers for part 1 and part 2.
    """
    all_keys = {}
    top_keys = []
    rare_keys = []
    for item in input_data:
        if item in all_keys:
            all_keys[item] += 1
        else:
            all_keys[item] = 1
    inverse = [(v, k) for k, v in all_keys.items()]
    # part 1
    for n in range(1, 4):
        max_val = max(inverse, key=lambda x: x[0])
        top_keys.append(max_val[1])
        inverse.remove(max_val)
    answer1 = math.prod(top_keys)
    # part 2 - using the same inverse list as for part 1, it's already been modified by removing the top 3 values
    for n in range(1, 4):
        min_val = min(inverse, key=lambda x: x[0])
        rare_keys.append(min_val[1])
        inverse.remove(min_val)
    answer2 = math.prod(rare_keys)
    return answer1, answer2


if __name__ == "__main__":
    filename = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1]:
        filename = f"{sys.argv[1]}.txt"
    data = get_data(filename)
    answer = get_answer(data)
    print(f"The answer for the 1st task is: {answer[0]}")
    print(f"The answer for the 2nd task is: {answer[1]}")
