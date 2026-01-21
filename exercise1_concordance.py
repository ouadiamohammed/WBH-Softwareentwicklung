#!/usr/bin/env python3

"""
Concordance Genertor

This exercise reads a text file and creat a concordance:
a maping from words to their occurences in the text, including line numbers and the surrounding context.

it can be customized by the minimum word lenght and context size using the command line arguments.

 Example usage:
                python3 exercise1_concordance.py textfile.txt
                python3 exercise1_concordance.py textfile.txt -w 4 -c 2    
"""

import re
import argparse as argparser

def print_concordance(concordance: dict[str, list[tuple[int, str]]], out_stream: str | None= None) -> None:
    """
    Print a concordance to the standard output or to a file. Each word is printed in the alphabitic order,
    followed by the line numbers and the context strings where the word occurs.
    
    Parameters
    ----------
    concordance : dict[str, list[tuple[int, str]]]
        A dictionary mapping words to a list of tuples. Each tuple contains a line number and a context string.
    out_stream : str, None
        Path to an output file. If None, output is written to the stdout stream.
    """

    if out_stream:
        out_stream = open(out_stream, 'w', encoding='utf-8')
    for word in sorted(concordance.keys()):
        print(f'{word}:', file= out_stream)
        for (line_number, context) in concordance[word]:
            print(f'    Zeile {line_number}: {context}', file=out_stream)
    if out_stream is not None:
        out_stream.close()

def tokenize(string: str) -> list[str]:
    """
    Tokenize a string into lowercase words. 
    
    Parameters
    ----------
    string : str
        the input string to tokenize.
    
    Returns
    -------
    list[str]
        A list of lowercase word tokens.
    """

    return list[str](re.findall(r'\w+', string.lower(), re.UNICODE))

def create_concordance(file_path: str, min_word_length: int= 3, context_size: int= 1) -> dict[str, list[tuple[int, str]]]:
    """
    Create a concordence from a text file. The concordance maps each word to a list of occurence.
    Each occurence consists of the line number and a string context containing neighboring words. 
    
    Parameters
    ----------
    :param file_path: str
        Path to the input text file.
    :param min_word_length: int
        Minimum lenght of words to include(Defaults to 3).
    :param context_size: int
        Number of word before and after the target word to include in the context(Defaults to 1).

    Returns
    -------
    dict[str, list[tuple[int, str]]]
        A dictionary mapping words to a list of (line_number, context) tuple.
    """

    concordance: dict[str, list[tuple[int, str]]]= {}
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader: list[str]= file.readlines()
            for lin_number, line in enumerate(reader, start=1):
                tokens = tokenize(line)
                for index, token in enumerate(tokens):
                    if len(token) >= min_word_length:
                        start: int= max(0, index - context_size)
                        end: int= min(len(tokens), index + context_size + 1)
                        context: str= ' '.join(tokens[start:end])
                        if token not in concordance:
                            concordance[token] = []
                        concordance[token].append((lin_number, context))
    except Exception as err:
        print(err)
    
    return concordance



def main() -> int:
    parser: argparser.ArgumentParser= argparser.ArgumentParser(
        description='Create a concordance from a text file.',
        epilog="""
            Example usage:
                python3 exercise1_concordance.py textfile.txt
                python3 exercise1_concordance.py textfile.txt -w 4 -c 2                
            """,
    )
    parser.add_argument('file_path', type=str, help='Path to the input text file.')
    parser.add_argument('-w', '--min-word-length', type=int, default=3, help='Minimum word length to include in the concordance (default: 3).')
    parser.add_argument('-c', '--context-size', type=int, default=1, help='Number of words to include before and after the target word in the context (default: 1).')

    args = parser.parse_args()

    concordance = create_concordance(
        args.file_path,
        min_word_length=args.min_word_length,
        context_size=args.context_size
    )

    print_concordance(concordance)

    return 0

if __name__ == '__main__':
    main()