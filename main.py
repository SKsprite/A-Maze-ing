from random import Random
from enum import IntEnum
from math import floor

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

    def __init__(self, columns: int, rows: int, entry: tuple[int, int], 
                 exit: tuple[int, int], seed: int=None) -> None:
        self._random: Random = Random(seed)  # How do these 2 lines of code work? Randomly supply a seed if none given, otherwise use the given seed? How do we use self.random in future?
        # if seed:
        #     self.random.seed(seed)  # Gemini says these 2 lines are redundant, KIV
        self._rows: int = rows
        self._columns: int = columns
        self._grid: list[list[int]] = [[15 for _ in range(columns)] for _ in range(rows)]
        self._path: list[tuple[int, int]] = []
        self._visited: set[tuple[int, int]] = set()
        self._entry: tuple[int, int] = entry
        self._exit: tuple[int, int] = exit
        self._42_pattern: list[tuple[int, int]] = []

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
            print()
        
    def find_valid_dir(self, coords: tuple[int, int]) -> list[Directions]:
        valid_dirns = []
        for dirn in Directions:
            pot_adj_cell = dirn.find_adj_cell_coords(coords)
            if (
                self.cell_within_grid(pot_adj_cell)
                and pot_adj_cell not in self._visited  # right way to do it?
            ):
                valid_dirns.append(dirn)
        return valid_dirns

    def create_maze(self) -> None:
        try:
            self.add_42_stamp()
        except ValueError as err:
            print(err)
            exit()
        self._visited.add(self._entry)
        self._path.append(self._entry)
        
        while self._path:
            curr_cell = self._path[-1]
            valid_dirns: list[Directions] = self.find_valid_dir(curr_cell)
            if not valid_dirns:
                self._path.pop(-1)
                continue
            chosen_dir = self._random.choice(valid_dirns)
            adj_cell = chosen_dir.find_adj_cell_coords(curr_cell)
            self.clear_wall(curr_cell, chosen_dir)
            self._visited.add(adj_cell)
            self._path.append(adj_cell)

    def add_42_stamp(self) -> None:
        pattern_width = 7
        pattern_height = 5
        if self._columns < pattern_width or self._rows < pattern_height:
            raise ValueError("Maze too small to create '42' pattern")  # kiv error type
        # Code the offsets from top left corner
        PATTERN_42 = [
            (0, 0),
            (0, 1),
            (0, 2), (1, 2), (2, 2),
                            (2, 3),
                            (2, 4),
            (4, 0), (5, 0), (6, 0),
                            (6, 1),
            (4, 2), (5, 2), (6, 2),
            (4, 3),
            (4, 4), (5, 4), (6, 4),
            ]
        # Translate into actual maze size, incl odd-number diffs. Align left and up
        width_offset: int = floor((self._columns - pattern_width) / 2)
        height_offset: int = floor((self._rows - pattern_height) / 2)
        for x, y in PATTERN_42:
            pattern_cell_coords: tuple[int, int] = (
                x + width_offset,
                y + height_offset
            )
            if pattern_cell_coords == self._entry:
                raise ValueError("Entry is inside '42' pattern") # No need to clear '42 pattern' or 'visited' because caller has to regen maze. KIV
            if pattern_cell_coords == self._exit:
                raise ValueError("Exit is inside '42' pattern")
            self._42_pattern.append(pattern_cell_coords)
            self._visited.add(pattern_cell_coords)

        # Caller must handle potential ValueError

    # Caller to check for flag
    # Centre must be an open corridor? Knock down the corners first? 
    # Locate the dead ends and knock down a wall, preferably towards another dead-end? 
    def make_imperfect(self) -> None:
        pass
        # Find all dead-end cells in maze, shuffle
        # Find all adjacent ones? Knock down that wall
        # How do I first check that no 3x3 area is created?
        # Do a E and V check...? Prob no need

    def check_3x3_created(self, coords: tuple[int, int],
                          dirn: Directions) -> bool:
        # Must I repeat the check for adj cell within grid? You already have the check within 'clear wall'
        adj_cell_coords: tuple[int, int] = dirn.find_adj_cell_coords(coords)

        # Find which of the 2 cells is leftmost, which is higher. Simple comparing of coordinates
        nearer_top_left = min(coords, adj_cell_coords)
        # Code offsets from the top and the leftmost cell, representing all 3x3 grids containing both cells. 6 combis
        if coords[0] == adj_cell_coords[0]:
            OFFSET_LIST = TOP_LEFT_OFFSETS_VERTIC_ADJ_CELL
        else:
            OFFSET_LIST = TOP_LEFT_OFFSETS_HORIZ_ADJ_CELL
        TOP_LEFT_OFFSETS_HORIZ_ADJ_CELL = [
            [0, 0], [-1, 0],
            [0, -1], [-1, -1],
            [0, -2], [-1, -2]
        ]
        # x is -1 to 0, y is 0 to -2
        TOP_LEFT_OFFSETS_VERTIC_ADJ_CELL = [
            [0, 0], [-1, 0], [-2, 0],
            [0, -1], [-1, -1], [-2, -1]
        ]
        # count S and E walls. Do 'subtract', otherwise I have to split into which walls to check...
        # Gemini suggests checking S and E separately
        x, y = coords
        # for offset_coords in OFFSET_LIST: # each grid
        #     self._check_3x3_grid(coords, offset_coords)

    def _check_3x3_grid_created(
            self,
            coords: tuple[int, int],
            offset_coords: tuple[int, int]
            ) -> bool:
        x, y = coords
        offset_x, offset_y = offset_coords
        grid_top_left: tuple[int, int] = x + offset_x, y + offset_y # does this packing work w arithmetic?
        grid_bot_right: tuple[int, int] = (
            grid_top_left[0] + 2, grid_top_left[1] + 2
            )
        if (
            not self.cell_within_grid(grid_top_left) 
            or not self.cell_within_grid(grid_bot_right)
        ):
            return False
        for col in range(grid_top_left[0], grid_top_left[0] + 3): # must specify start pt!
            for row in range(grid_top_left[1], grid_top_left[1] + 3):
                cell = self._grid[row][col]
                if (
                    row < (grid_top_left[1] + 2)
                    and (cell >> Directions.S & 1) #non-zero. cfm if htis works
                ):
                    return False
                if (
                    col < (grid_top_left[0] + 2)
                    and (cell >> Directions.E & 1)
                ):
                    return False
        return True


        # for each grid
            # for cells in target grid in first 2 cols
            #     if (cell >> Directions.E & 1):  # will this detect last bit 1? Or must put & 1?
            #         break # move to next grid, not next cell
            # # for cells in target grid in first 2 rows
            #     if (cell >> Directions.S & 1):
            #         break
            # how do I make this pretend that the target wall was knocked down? 
                    
        # If any part of the grid is out of bounds, skip checking the whole grid
        # If you find any valid internal wall, stop checking grid and move on
        # Adjust the 2 cells such that hypothetically the wall was knocked down



def main() -> None:
    a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1), 13)
    b: MazeGen = MazeGen(3, 3, (0, 0), (0, 1), 25)

    # Test valid 42 stamp in centre
    a.create_maze()
    print_maze(a._grid)

    # Test 'generate offset grid'. Top left cell starting, offset so that it's the bottom left cell. 
    # Visually checked below, correctly prints 9 coords
    # Test False for 'out of bounds' grid, False for grid with walls
    assert a._check_3x3_grid_created((0, 0), (0, -2)) == False
    assert a._check_3x3_grid_created((2, 2), (0, -2)) == False

    # Check true for empty maze
    empty_9 = MazeGen(3, 3, (0, 0), (0, 1), 25)
    empty_9._grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    print_maze(empty_9._grid)
    assert empty_9._check_3x3_grid_created((0, 0), (0, 0)) == True

    # Add external wall, doesn't change
    # Bottom left cell south wall, top right east wall
    empty_9._grid = [[0, 0, 2], [0, 0, 0], [4, 0, 0]]
    assert empty_9._check_3x3_grid_created((0, 0), (0, 0)) == True
    print_maze(empty_9._grid)

    # Add internal wall, changes
    empty_9._grid = [[0, 0, 2], [0, 0, 0], [4, 2, 8]]
    assert empty_9._check_3x3_grid_created((0, 0), (0, 0)) == False
    print_maze(empty_9._grid)

    # Test too small amaze without my own try-except. Does NOT print the maze!
    d = MazeGen(6, 8, (1, 0), (1, 1))
    d.create_maze()
    print_maze(d._grid)

    # Where should add 42 stamp be done?
    # Check for entry == exit? Not done



# AI fx for testing only
def print_maze(
    grid: list[list[int]],
    entry: tuple[int, int] | None = None,
    exit_pos: tuple[int, int] | None = None,
) -> None:
    """Print an ASCII representation of a maze grid to the terminal."""
    rows: int = len(grid)
    cols: int = len(grid[0]) if rows else 0

    for y in range(rows):
        # 1. Print top (North) walls for this row
        top_line: list[str] = []
        for x in range(cols):
            has_north = bool(grid[y][x] & (1 << 0))  # N = bit 0
            top_line.append("+---" if has_north else "+   ")
        print("".join(top_line) + "+")

        # 2. Print West walls and cell interiors (with E/X/42 markers)
        mid_line: list[str] = []
        for x in range(cols):
            cell = grid[y][x]
            has_west = bool(cell & (1 << 3))  # W = bit 3
            wall = "|" if has_west else " "

            if (x, y) == entry:
                interior = " E "
            elif (x, y) == exit_pos:
                interior = " X "
            elif cell == 15:  # All 4 walls closed (0xF -> '42' pattern)
                interior = "###"
            else:
                interior = "   "

            mid_line.append(wall + interior)

        # Close the far-right (East) border of the row
        last_has_east = bool(grid[y][cols - 1] & (1 << 1))  # E = bit 1
        print("".join(mid_line) + ("|" if last_has_east else " "))

    # 3. Print bottom (South) border of the final row
    bottom_line: list[str] = []
    for x in range(cols):
        has_south = bool(grid[rows - 1][x] & (1 << 2))  # S = bit 2
        bottom_line.append("+---" if has_south else "+   ")
    print("".join(bottom_line) + "+")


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