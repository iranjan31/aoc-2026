'''
Solution code for day 2 of the Advent of Code 2026 challenge.

This will cover solutions for the following 2 problems.

Problem 1: Total distance traveled based on a a programming scheme

Problem 2: 
'''

import utils
from collections import Counter



# Base STR is ROYGBV
# With R1, O2, Y3
BASE_STR = 'roygbv'


# Distance dictionary - given a letter direct as a first key
# How far does it take to get to that key given the letter you 
# are currently at
DST_DICT = {
    'r':{
        'r': 6,
        'o': 5,
        'y': 4,
        'g': 3,
        'b': 2,
        'v': 1
    },
    'o':{
        'r': 1,
        'o': 6,
        'y': 5,
        'g': 4,
        'b': 3,
        'v': 2
    },
    'y':{
        'r': 2,
        'o': 1,
        'y': 6,
        'g': 5,
        'b': 4,
        'v': 3
    },
    'g':{
        'r': 3,
        'o': 2,
        'y': 1,
        'g': 6,
        'b': 5,
        'v': 4
    },
    'b':{
        'r': 4,
        'o': 3,
        'y': 2,
        'g': 1,
        'b': 6,
        'v': 5
    },
    'v':{
        'r': 5,
        'o': 4,
        'y': 3,
        'g': 2,
        'b': 1,
        'v': 6
    },
}


def problem_one(input_str: str) -> int:

    '''
    Solution code for problem 1
    '''

    # The input is a list of directions as a string
    input_list = list(input_str)

    # Iterate over the directions to calculate the total distance
    total_dist = 0

    # Char index that we will store dynamically and update
    current_char = 'r'

    for input_direc in input_list:
        
        total_dist += DST_DICT[input_direc][current_char]
        current_char = input_direc

    return total_dist


def problem_two(input_str: str) -> int:

    '''
    Solution Code for problem 2
    '''

    input_list = list(input_str)

    # Get a dict of all the frequencies of all of the
    # direction codes
    character_freqs = Counter(input_list)
    print(character_freqs)

    # Get a set of all of the given directions
    character_set = set(input_list)

    total_dist = 0
    current_char = 'r' # to be updated

    for i in range(len(input_list)):

        distances = {}
        for available_char in character_freqs.keys():
            distances[available_char] = DST_DICT[available_char][current_char]

        longest_distance = max(distances, key=distances.get)


    return total_dist




def main():

    file_input = utils.read_file('./inputs/day2.txt')
    total_dist = problem_one(file_input[0])
    print(total_dist)

    total_dist_rearr = problem_two(file_input[0])



if __name__ == '__main__':
    main()