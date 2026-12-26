'''
Solution code for day 1 of the Advent of Code 2026 challenge.

This will cover solutions for the following 2 problems.

Problem 1: Find the product of the 3 most common IDs in a given list

Problem 2: Find the product of the 3 least common IDs in a given list
'''

import utils
import math
from collections import Counter


def problem_one(file_lines: list[str]) -> int:

    # Refine the input into integers so we can do multiplication
    # on these
    refined_input = [int(x) for x in file_lines]

    # Get the frequency of each number using counter and filter the top 3
    number_freqs = Counter(refined_input)
    top_3_freqs = [key for key, val in Counter(number_freqs).most_common(3)]
    print(top_3_freqs)

    # Get the product and return
    product = math.prod(top_3_freqs)
    return product


def problem_two(file_lines: list[str]) -> int:

    # Refine the input into integers so we can do multiplication
    # on these
    refined_input = [int(x) for x in file_lines]

    # Get the frequency of each number using counter and filter the bottom 3
    number_freqs = Counter(refined_input)
    bottom_3_freqs = [key for key, val in Counter(number_freqs).most_common()[:-4:-1]]
    print(bottom_3_freqs)

    # Get the product and return
    product = math.prod(bottom_3_freqs)
    return product


def main():

    '''
    Main method
    '''

    file_input = utils.read_file('./inputs/day1.txt')
    problem1_answer = problem_one(file_input)
    print(f'The Answer to Problem 1 on Day 1 is: {problem1_answer}')

    problem2_answer = problem_two(file_input)
    print(f'The Answer to Problem 2 on Day 1 is: {problem2_answer}')


if __name__ == '__main__':
    main()