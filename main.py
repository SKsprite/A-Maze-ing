from random import Random

# Why is this defined twice? Inside and outside the class

CARD: dict[str, int] = {
    "N": 0,
    "E": 1,
    "S": 2,
    "W": 3
}

# Why does MazeGEn inherit from object?
class MazeGen(object):
    CARD: dict[str, int] = {
        "N": 0,
        "E": 1,
        "S": 2,
        "W": 3
    }

    def __init__(self, rows: int, columns: int, seed: int=None) -> None:
        self.random: Random = Random(seed)  # How do these 2 lines of code work? Randomly supply a seed if none given, otherwise use the given seed?
        if seed:
            self.random.seed(seed)
        self.rows: int = rows
        self.columns: int = columns
        self.grid: list[list[int]] = [[15 for _ in range(columns)] for _ in range(rows)]


    def no_wall(self, row: int, col: int, dir: str) -> bool:

        if dir not in self.CARD:
            return False
        bit: int = self.CARD[dir]

        self.grid[row][col] &= ~(1 << bit)

        match dir: # to look up how match works
            case "N":
                row -= 1
                dir = "S"
            case "E":
                col += 1
                dir = "W"
            case "S":
                row += 1
                dir = "N"
            case "W":
                col -= 1
                dir = "E"

        bit = self.CARD[dir] # why is this declared twice? to do opp dir? 
        self.grid[row][col] &= ~(1 << bit)
        return True

    def show(self):
        num: int = 0
        for row in range(self.rows):
            for col in range(self.columns):
                num = self.grid[row][col]  #index by col/row instead?
                print(f"{num:X}", end="")
            print() # why empty print statement?


c: str = ""

# for i in range(ROWS):
#     for j in range(COLUMNS):
#         if not (i % (ROWS - 1) and j % (COLUMNS - 1)):
#             c = "x"
#         else:
#             c = " "
#         print(c, end="")
#     print()

def main() -> None:
	a: MazeGen = MazeGen(15, 15)
	b: MazeGen = MazeGen(3, 3, 4)

	b.no_wall(1, 1, "W")
	b.show()



# 0 1 2
# 3 4 5
# 6 7 8


if __name__ == "__main__":
     main()