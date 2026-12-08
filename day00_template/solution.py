""" --- Day N: ??? ---
https://adventofcode.com/2026/day/N"""

import sys
from pathlib import Path


def get_data(filename):
    """
    Read and return the content of a file.

    Parameters:
    filename (str): The path to the file to be read.

    Returns:
    str: The entire content of the file as a string.
    """
    with open(Path(__file__).parent / filename, "r") as file:
        return file.read()


def read_data(input_data):
    """
    Split the input data into a list of lines.

    Parameters:
    input_data (str): A string containing the data to be split into lines.

    Returns:
    list: A list of strings, where each string is a line from the input data.
    """
    return [line for line in input_data.split("\n") if line]


def get_answer(input_data):
    """
    Calculate the answers for AoC tasks.

    Parameters:
    input_data (str): Multiline string data to be processed.

    Returns:
    tuple: A tuple of two elements - answers for part 1 and part 2.
    """
    data = read_data(input_data)
    answer1 = None
    answer2 = None
    return answer1, answer2


if __name__ == "__main__":
    filename = "input.txt"
    if len(sys.argv) > 1:
        if sys.argv[1]:
            filename = f"{sys.argv[1]}.txt"
    data = get_data(filename)
    answer = get_answer(data)
    print(f"The answer for the 1st task is: {answer[0]}")
    print(f"The answer for the 2nd task is: {answer[1]}")
