import random

# Generate a list of placeholder words
wordlist = []
# Loop through each row to fill blank cells with letters
for i in range(10):
    word = "ABCDEFGHIJKLM"
    while len(word) > 10:
        word = input("Enter a word under 10 letters: ").upper()
        if len(word) > 10:
            print("Please enter a word UNDER 10 letters.")
    wordlist.append(word)

# Simple debug output to confirm startup
print("Generating word search...")

# Build a blank 10x10 character grid 
grid = []
for i in range(10):
    grid.append([])
# Fill each row of the grid with empty spaces
for i in grid:
    for i in range(10):
        grid[i].append(" ")

# Try placing each word onto the grid either horizontally or vertically
for i in wordlist:
    while True:
        if random.randint(0,1):  # Horizontal placement
            start = 9
            while len(i) > 9-start:  # ensure the word fits
                line = random.randint(0, 9)
                start = random.randint(0, 9)
            print(start)

            x = 0
            taken = False
            oneoverlap = False

            # Validate placement
            for char in i:
                existing = grid[line][start + x] #First index is for y, second is for x
                if existing != " ":
                    taken = True
                elif existing == char:
                    if oneoverlap:
                        taken = True
                    oneoverlap = True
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
            start = 9
            while len(i) > 9-start:
                column = random.randint(0, 9)
                start = random.randint(0, 9)
            print(start)

            x = 0
            taken = False
            oneoverlap = False

            # Validate placement
            for char in i:
                existing = grid[start + x][column]
                if existing != " ":
                    taken = True
                elif existing == char:
                    if oneoverlap:
                        taken = True
                    oneoverlap = True
                x += 1

            if taken:
                continue

            # Place the word
            x = 0
            for char in i:
                grid[start + x][column] = char
                x += 1
            break

# Replace all empty spaces with random letters to complete the puzzle 
for i in range(10):
    for x in range(10):
        if grid[i][x] == " ":
            grid[i][x] = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

print(grid)

# Output the completed grid to a text file
f = open("search.txt", "w")
for i in grid:
    for char in i:
        f.write(str(char) + " ")
    f.write("\n")

f.close()


