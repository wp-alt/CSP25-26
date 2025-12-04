# Allows User To Input Grid Size and allowed that number of words

import random

while True:
    #Repeat until valid input is given
    try:
        # Ask the user how large the grid should be and how many words to include
        size = int(input("How large do you want the grid to be? Please enter one number with the side of one side of the square (e.g., 15): "))
        words = int(input("How many words do you want to input? "))
        # If valid break out of loop
        break
    except:
        #If not valid ask again
        print("Please enter a valid number.")
        continue

# Generate a list of placeholder words
wordlist = []
# Loop through each row to fill blank cells with letters
for i in range(words):
    word = ""
    for i in range(size):
        word = word + "aa"
    while len(word) > size:
        word = input(f"Enter a word under {str(size)} letters: ").upper()
        if len(word) > size:
            print(f"Please enter a word UNDER {str(size)} letters.")
    wordlist.append(word)

# Simple debug output to confirm startup
print("Generating word search...")

while True:
    restart = False
    # Build a blank character grid 
    grid = []
    for i in range(size):
        grid.append([])
    # Fill each row of the grid with empty spaces
    for i in grid:
        for i in range(size):
            grid[i].append(" ")

    # Try placing each word onto the grid either horizontally or vertically
    for i in wordlist:
        attempts = 0
        while True:
            attempts += 1
            if attempts > 100:
                print("Could not place all words. Trying again...")
                restart = True
                break
            if random.randint(0,1):  # Horizontal placement
                start = size
                while len(i) > size-start:  # ensure the word fits
                    line = random.randint(0, size - 1)
                    start = random.randint(0, size - 1)

                x = 0
                taken = False
                overlap = 0

                # Validate placement - check for conflicts
                for char in i:
                    existing = grid[line][start + x] #First index is for y, second is for x
                    if existing != " ":
                        taken = True
                    elif existing == char:
                        if overlap == len(i)-1:  # Don't allow full overlap
                            taken = True
                        overlap += 1 # Don't allow entire word to overlap - if two letters in a row than it is likely that the word is the same word + that would make it very hard to read
                    x += 1

                if taken:
                    continue

                # Place the word
                x = 0
                for char in i:
                    grid[line][start + x] = char
                    x += 1
                break

            else:  # Vertical placement
                start = size
                while len(i) > size-start:
                    column = random.randint(0, size - 1)
                    start = random.randint(0, size - 1)

                x = 0
                taken = False
                overlap = 0

                # Validate placement - check for conflicts
                for char in i:
                    existing = grid[start + x][column]
                    if existing != " ":
                        taken = True
                    elif existing == char:
                        if overlap == len(i)-1:  # Don't allow full overlap
                            taken = True
                        overlap += 1 # Don't allow entire word to overlap - if two letters in a row than it is likely that the word is the same word + that would make it very hard to read

                    x += 1

                if taken:
                    continue

                # Place the word
                x = 0
                for char in i:
                    grid[start + x][column] = char
                    x += 1
                break
    #End loop if not restarted
    if restart:
        continue
    else:
        break

# Replace all empty spaces with random letters to complete the puzzle 
for i in range(size):
    for x in range(size):
        if grid[i][x] == " ":
            grid[i][x] = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

# Output the completed grid to a text file
f = open("search.txt", "w")
text = ""
for i in grid:
    for char in i:
        text += str(char) + " "
    text += "\n"

f.write(text)
print(text)
f.close()


