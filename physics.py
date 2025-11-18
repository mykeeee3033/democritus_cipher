from math import *
char = [ ' ', '.', 
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
        'U', 'V', 'W', 'X', 'Y', 'Z',
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
M = len(char)

# test a char with 49 to see if it wraps correctly
def index_of(c): # give you the index of the character
    return char.index(c)

def index_pos(pos_i): # index of the character at position_i
    return char[pos_i % M]

while True: # method to run a loop to test each character at a given index
    test = input("Enter a character to test: ")
    test = test.upper() #capitalize the string
    if test == '/': # function to cancel the loop
        break
    print('index_of', index_of(test)) # uses the above functions to run for (test)
