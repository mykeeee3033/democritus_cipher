from math import *
char = [ ' ', '.', 
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
        'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
        'U', 'V', 'W', 'X', 'Y', 'Z',
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
new_indices = []
new_char = []
new_index = []
final_char = []
M = len(char) # should be 38 for mod. operations

def index_of(c): # give you the index of the character
    return char.index(c)

def index_pos(pos_i): # index of the character at position_i
    return char[pos_i % M]

def shift_1(char_i, pos_i): # char_i is the index of the character within the char[] list and pos_i is the location of the character in the password starting from 1
    # formula = s_i = round((char_i + pos_i) pi^2) mod M
    initial_shift = round((char_i + pos_i) * pi**2)
    return initial_shift % M


"""
while True: # method to run a loop to test each character at a given index
    test = input("Enter a character to test: ")
    test = test.upper() #capitalize the string
    if test == '/': # function to cancel the loop
        break
    print('index_of', index_of(test)) # uses the above functions to run for (test)
"""

# enter password
while True:
    password = input("Enter phrase/word you want to encrypt: ").upper()

    for pos_i, c in enumerate(password, start=1):
        char_i = index_of(c)

        new_index = shift_1(char_i, pos_i)
        new_indices.append(new_index)

        new_char.append(index_pos(new_index))

        #print(f"char:{c} index:{char_i} pos:{pos_i}")
        #print(f"{new_indices}")
        new_indices.append(new_index)
        
        # we need to add the new index values to the original values of the password
#grab original index + new index and apply modulo M
        final_index = char_i + new_index 
        final_index = final_index % M
#find the character of that new index
        final_char = index_pos(final_index)
        print(f'{final_char} {char_i} + {new_index} = {final_index}') # shows the calculation for steps 1 and 2
        print(final_char, end='' ) # prints the final encrypted character without new line
    break

