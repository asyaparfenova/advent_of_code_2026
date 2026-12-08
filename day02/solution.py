""" --- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2"""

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
        data = file.read()
    return data


def get_answer(input_data):
    """
    Calculate the answers for AoC tasks.

    Parameters:
    input_data (str): Multiline string data to be processed.

    Returns:
    tuple: A tuple of two elements - answers for part 1 and part 2.
    """
    waypoints_pattern = 'roygbv'
    max_step = len(waypoints_pattern)
    instructions = input_data
    waypoints = waypoints_pattern[1:]
    total_distance = 0
    # part 1
    for i in instructions:
        if len(waypoints) < max_step:
            waypoints += waypoints_pattern
        step_distance = 0
        for wp in waypoints:
            step_distance += 1
            if i == wp:         
                break
        total_distance += step_distance
        waypoints = waypoints[step_distance:]
    answer1 = total_distance
    # part 2
    total_distance = 0
    instructions = list(instructions)
    waypoints = waypoints_pattern + waypoints_pattern
    while len(instructions) > 0:
        for step in range(max_step,0,-1):
            waypoint = waypoints[step]
            if waypoint in instructions:
                instructions.remove(waypoint)
                total_distance += step
                while waypoint in instructions:
                    total_distance += max_step
                    instructions.remove(waypoint)
                    waypoints = waypoints[step:] + waypoints_pattern
                break

    answer2 = total_distance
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
