from random import Random
from enum import IntEnum

class Directions(IntEnum):
    N = 0
    E = 1
    S = 2
    W = 3

    def find_opp_dir(self) -> "Directions": # fw ref
        return ((self.value + 2) % 4)

    def find_adj_cell_coords(self, coords: tuple[int, int]) -> tuple[int, int]:
        x, y = coords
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

    def __init__(self, rows: int, columns: int, entry: tuple[int, int], 
                 exit: tuple[int, int], seed: int=None) -> None:
        self._random: Random = Random(seed)  # How do these 2 lines of code work? Randomly supply a seed if none given, otherwise use the given seed? How do we use self.random in future?
        # if seed:
        #     self.random.seed(seed)  # Gemini says these 2 lines are redundant, KIV
        self._rows: int = rows
        self._columns: int = columns
        self._grid: list[list[int]] = [[15 for _ in range(columns)] for _ in range(rows)]
        self._path: list[tuple[int, int]] = []
        self._visited: set[tuple[int, int]] = set()
        # self._entry = entry
        # self._exit = exit

    # Not checking for valid x, y values (data type)
    # Check entry and exit values too
    
    def cell_within_grid(self, coords: tuple[int, int]) -> bool:
        x, y = coords  # is this how to do unpacking?
        if x < 0 or x >= self._columns or y < 0 or y >= self._rows:
            return False
        return True

    def clear_wall(self, coords: tuple[int, int], dirn: Directions) -> bool:
        if not isinstance(dirn, Directions):
            return False
        adj_cell_coords: tuple[int, int] = dirn.find_adj_cell_coords(coords)
        if (
            not self.cell_within_grid(coords)
            or not self.cell_within_grid((adj_cell_coords))  # overlaps with invalid dir 
        ):
            return False
        x, y = coords
        adj_x, adj_y = adj_cell_coords
        self._grid[y][x] &= ~(1 << dirn)
        self._grid[adj_y][adj_x] &= ~(1 << dirn.find_opp_dir())
        return True

    def show(self) -> None:
        num: int = 0
        for row in range(self._rows):
            for col in range(self._columns):
                num = self._grid[row][col]
                print(f"{num}", end="")  # removed :X
            print() # why empty print statement?

    # def open_valid_adj_cell(self, x: int, y: int) -> tuple[int, int]: # KIV return value
    #     valid_dirns = [dirn for dirn in Directions
    #                    if self.cell_within_grid(
    #                        dirn.find_adj_cell_coords(x, y)
    #                        )]
    #     clear_wall(x, y, self.random.choice(valid_dirns))
        
    def find_valid_dir(self, coords: tuple[int, int]) -> list[Directions]:
        valid_dirns = [dirn for dirn in Directions
                       if self.cell_within_grid(
                           dirn.find_adj_cell_coords(coords)
                           )]
        return valid_dirns

    def create_maze(self) -> None:
        self._visited.add(self._entry)
        self._path.append(self._entry)
        
        while self._path:
            curr_cell = self._path[-1]
            valid_dirns: list[Directions] = self.find_valid_dir(curr_cell)
            if not valid_dirns:
                self._path.pop[-1]
                continue
            chosen_dir = self.random.choice(valid_dirns)
            adj_cell = chosen_dir.find_adj_cell_coords(coords)
            self.clear_wall(curr_cell, chosen_dir)
            self._visited.add(adj_cell)
            self._path.append(adj_cell)


def main() -> None:
    a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1))
    b: MazeGen = MazeGen(3, 3, (0, 0), (0, 1))

    # Check IDing of valid directions. Visual check - works
    # Middle cell, corner cell
    # assert a.open_valid_adj_cell(0, 0) == [Directions.E, Directions.S]
    # assert a.open_valid_adj_cell(1, 1) == [Directions.N, Directions.E, Directions.S, Directions.W]

    # Check 'cell within grid' method
    # Changed to take a tuple
    # assert b.cell_within_grid(0, 0) == True
    # assert b.cell_within_grid(2, 2) == True
    # assert b.cell_within_grid(0, 10) == False
    # assert b.cell_within_grid(-1, 2) == False

    # Test 'find opp dir' method of Directions class
    assert Directions.N.find_opp_dir() == Directions.S
    assert Directions.E.find_opp_dir() == Directions.W
    assert Directions.W.find_opp_dir() == Directions.E
    assert Directions.S.find_opp_dir() == Directions.N

    # Test 'find adj cell coords' method - tests cell within grid
    assert Directions.N.find_adj_cell_coords((1, 1)) == (1, 0)
    assert Directions.E.find_adj_cell_coords((1, 1)) == (2, 1)
    assert Directions.W.find_adj_cell_coords((1, 1)) == (0, 1)
    assert Directions.S.find_adj_cell_coords((1, 1)) == (1, 2)

    # Check 'clear cell' method fails for cells outside grid
    # Check both starting cell, adj cell outside grid
    # PRint grid to visually check no cells changed - KIV using a for loop and assert
    assert b.clear_wall((10, 0), Directions.N) == False
    assert b.clear_wall((0, 0), Directions.W) == False
    b.show()
    
    # Check that it works for valid inputs and clears both cells' correct walls. Test each dir
    # Print grid to visually check no other cells changed
    b.clear_wall((1, 1), Directions.E)
    assert b._grid[1][1] == 13
    assert b._grid[1][2] == 7
    b.show()
    
    a.clear_wall((14, 14), Directions.W)
    assert a._grid[14][14] == 7
    assert a._grid[14][13] == 13
    
    assert a.clear_wall((13, 14), Directions.N) == True
    assert a._grid[14][13] == 12
    assert a._grid[13][13] == 11

    assert a.clear_wall((13, 12), Directions.S) == True
    assert a._grid[12][13] == 11
    assert a._grid[13][13] == 10
    
    a.show()


# Review code to use tuples rather than int pairs

# Visual output
# c: str = ""
# for i in range(ROWS):
#     for j in range(COLUMNS):
#         if not (i % (ROWS - 1) and j % (COLUMNS - 1)):
#             c = "x"
#         else:
#             c = " "
#         print(c, end="")
#     print()



if __name__ == "__main__":
     main()