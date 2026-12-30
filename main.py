from random import Random
from enum import IntEnum

class Directions(IntEnum):
    N = 0
    E = 1
    S = 2
    W = 3

    def find_opp_dir(self) -> "Directions": # fw ref
        return ((self.value + 2) % 4)

    def find_adj_cell_coords(self, x: int, y: int) -> tuple[int, int]:
        if self == Directions.N:
            return x, y - 1
        elif self == Directions.E:
            return x + 1, y
        elif self == Directions.S:
            return x, y + 1
        elif self == Directions.W:
            return x - 1, y

    
class MazeGen():
    CARD: dict[str, int] = {
        "N": 0,
        "E": 1,
        "S": 2,
        "W": 3
    }

    def __init__(self, rows: int, columns: int, seed: int=None) -> None:
        self._random: Random = Random(seed)  # How do these 2 lines of code work? Randomly supply a seed if none given, otherwise use the given seed? How do we use self.random in future?
        # if seed:
        #     self.random.seed(seed)  # Gemini says these 2 lines are redundant, KIV
        self._rows: int = rows
        self._columns: int = columns
        self._grid: list[list[int]] = [[15 for _ in range(columns)] for _ in range(rows)]

    # Not checking for valid x, y values (data type)
    # Check entry and exit values too
    def cell_within_grid(self, x: int, y: int) -> bool:
        if x < 0 or x >= self._columns or y < 0 or y >= self._rows:
            return False
        return True

    def clear_wall(self, col: int, row: int, dirn: str) -> bool:

        if dirn not in self.CARD:
            return False
        if not self.cell_within_grid(col, row): # defensive programming, unlikely to happen
            return False
        bit: int = self.CARD[dirn]

        # must check that BOTH cells are inside before clearing walls
        

        self._grid[row][col] &= ~(1 << bit)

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

        bit = self.CARD[dirn] # why is this declared twice? to do opp dir? KIV streamlining in future
        self._grid[row][col] &= ~(1 << bit)
        return True

    def show(self):
        num: int = 0
        for row in range(self._rows):
            for col in range(self._columns):
                num = self._grid[row][col]  #index by col/row instead?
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

    b.clear_wall(1, 1, "W")
    b.show()

    # Check 'cell within grid' method
    assert b.cell_within_grid(0, 0) == True
    assert b.cell_within_grid(2, 2) == True
    assert b.cell_within_grid(0, 10) == False
    assert b.cell_within_grid(-1, 2) == False

    # Check 'clear cell' method fails for cells outside grid
    assert b.clear_wall(10, 0, "N") == False

    # Test 'find opp dir' method of Directions class
    assert Directions.N.find_opp_dir() == Directions.S
    assert Directions.E.find_opp_dir() == Directions.W
    assert Directions.W.find_opp_dir() == Directions.E
    assert Directions.S.find_opp_dir() == Directions.N

    # Test 'find adj cell coords' method
    assert Directions.N.find_adj_cell_coords(1, 1) == (1, 0)
    assert Directions.E.find_adj_cell_coords(1, 1) == (2, 1)
    assert Directions.W.find_adj_cell_coords(1, 1) == (0, 1)
    assert Directions.S.find_adj_cell_coords(1, 1) == (1, 2)

# 0 1 2
# 3 4 5
# 6 7 8


if __name__ == "__main__":
     main()