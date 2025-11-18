from math import *
char = [ ' ', '.', 
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
        'U', 'V', 'W', 'X', 'Y', 'Z',
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
#ascii short hand for alphabet and numbers : ALPHABET = [' '] + ['.'] + [chr(i) for i in range(65, 91)] + [str(i) for i in range(0, 10)]

M = len(char) # should be 38 for later modulo operations

# grabs the index of a char in the char list: ie A = 2, "remember starts from 0"
def index_of(ch):
    return char.index(ch)

# grabs the char at whatever index i is and applys modulo M to wrap
def char_at(i):
    return char[i % M]


