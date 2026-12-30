from random import Random


class MazeGen():
    CARD: dict[str, int] = {
        "N": 0,
        "E": 1,
        "S": 2,
        "W": 3
    }

    def __init__(self, rows: int, columns: int, seed: int=None) -> None:
        self.random: Random = Random(seed)  # How do these 2 lines of code work? Randomly supply a seed if none given, otherwise use the given seed? How do we use self.random in future?
        # if seed:
        #     self.random.seed(seed)  # Gemini says these 2 lines are redundant, KIV
        self.rows: int = rows
        self.columns: int = columns
        self.grid: list[list[int]] = [[15 for _ in range(columns)] for _ in range(rows)]


    def no_wall(self, row: int, col: int, dirn: str) -> bool:

        if dirn not in self.CARD:
            return False
        bit: int = self.CARD[dirn]

        self.grid[row][col] &= ~(1 << bit)

        match dirn: # to look up how match works
            case "N":
                row -= 1
                dirn = "S"
            case "E":
                col += 1
                dirn = "W"
            case "S":
                row += 1
                dirn = "N"
            case "W":
                col -= 1
                dirn = "E"

        bit = self.CARD[dirn] # why is this declared twice? to do opp dir? 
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