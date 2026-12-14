'''
Utils file that contains reusable function
implementations for the advent of code challenge 2026.

This is strictly for operations such as file reading, 
basic mathemetical or statistical operations, etc.

This will only be written using basic python
'''

import os
import sys
import json
import csv


def read_file(filepath):

    '''
    Simple helper that reads a file and returns
    the output as a list of lines
    '''

    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f]