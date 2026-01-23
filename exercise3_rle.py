#!/usr/bin/env python3

"""
exercise3_rle

This exercise provides utilities for compressing and decompressing text input using a basic RLE scheme where alphabitic characters are encoded
as <char><count>
"""


import argparse

def compress_rle(text: str = '') -> str:
    """
    Compress text using run-length encoding(RLE).

    
    Parameters
    ----------
    text: str
        input string to compress. Must not contain ASCII digits.
    
    Returns
    -------
    str
        RLE-compressed string.
    """
    
    rle: list[str]= []
    current: str= ''
    count: int= 0

    for c in text:
        if c.isdigit():
            raise ValueError('Malformed Input: compress_rle must not contain digits')
        if c == current:
            count += 1
        else:
            rle.append(current)
            if count:
                rle.append(str(count + 1))
            count = 0
            current = c

    rle.append(current)
    if count:
        rle.append(str(count + 1))

    return ''.join(rle)

def count_number(string_list: list) -> int:
    """
    Pop and pars a leading decimal number from a list of single-character strings.
    

    Parameters
    ----------
    string_list: list
        Mutable list of single-character strings. The list is modified in-place
    
    Returns
    -------
    int
        Parsed integer value and 0 if no leading digits.
    """
    number_str: str= ""

    while string_list and string_list[0].isdigit():
        number_str += string_list.pop(0)

    return int(number_str) if number_str else 0

def decompress_rle(text: str = "") -> str:
    """
    Decompress a string encoded with with the compress_rle format.


    Parametres
    ----------    
    text: str
        RLE-encoded input. A leading digit is consedered malformed.

    Returns
    -------
    str
        The compressed original string.
    """
    rle: str= ""
    temp_list: list= list(text)
    
    if not text:
        return ""

    if temp_list[0].isdigit():
        raise ValueError('Malformed Input: digit without leading character')

    while temp_list:
        char = temp_list.pop(0)

        if temp_list and temp_list[0].isdigit():
            rle += char * count_number(temp_list)
        else:
            rle += char
    return rle


def main() -> int:
    
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description='Run Length Encoding (RLE) utility')
    group: argparse._MutuallyExclusiveGroup = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-c', '--compress', type=str, help='Text to compress (alphabetic only)')
    group.add_argument('-d', '--decompress', type=str, help='RLE text to decompress')
    args = parser.parse_args()

    if args.compress is not None:
        try:
            print(compress_rle(args.compress))
        except ValueError as err:
            print('Error: ', err)
            return 1
    else:
        try:
            print(decompress_rle(args.decompress))
        except ValueError as err:
            print('Error: ', err)
            return 1
    return 0


if __name__ == '__main__':
    main()

