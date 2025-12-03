import random

wordlist = []
for i in range(10):
    word = "ABCDEFGHIJKLM"
    while len(word) > 10:
        word = input("Enter a word under 10 letters: ").upper()
        if len(word) > 10:
            print("Please enter a word UNDER 10 letters.")
    wordlist.append(word)

print("hello")
grid = []
for i in range(10):
    grid.append([])
for i in grid:
    for i in range(10):
        grid[i].append(" ")


for i in wordlist:
    while True:
        if random.randint(0,1):
            # Horizontal
            start = 9
            while len(i) > 9-start:
                line = random.randint(0, 9)
                start = random.randint(0, 9)
            print(start)
            x = 0
            taken = False
            oneoverlap = False
            for char in i:
                existing = grid[line][start + x]
                if existing != " ":
                    taken = True
                
                elif existing == char:
                    if oneoverlap == True:
                        taken = True
                    oneoverlap = True
                x += 1
            if taken:
                continue
            x = 0
            for char in i:
                grid[line][start + x] = char
                x += 1
            break
        else:
            # Vertical
            start = 9
            while len(i) > 9-start:
                column = random.randint(0, 9)
                start = random.randint(0, 9)
            print(start)
            x = 0
            taken = False
            oneoverlap = False
            for char in i:
                existing = grid[start + x][column]
                if existing != " ":
                    taken = True
                
                elif existing == char:
                    if oneoverlap == True:
                        taken = True
                    oneoverlap = True
                x += 1
            if taken:
                continue
            x = 0
            for char in i:
                grid[start + x][column] = char
                x += 1
            break

for i in range(10):
    for x in range(10):
        if grid[i][x] == " ":
            grid[i][x] = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

print(grid)

f = open("search.txt", "w")
for i in grid:
    for char in i:
        f.write(str(char) + " ")
    f.write("\n")

f.close()