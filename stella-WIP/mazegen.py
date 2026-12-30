from enum import IntEnum

class Directions(IntEnum):
	NORTH = 0
	EAST = 1
	SOUTH = 2
	WEST = 3


class MazeGenerator():

    # need to check that W and H are valid values. Try-except elsewhere
    # not -ve or 0, not floats or other data types
    def __init__(self, width: int, height: int):
        self._width = width
        self._height = height
        self._grid = []

    def create_grid(self) -> None:
        for _ in range(self._height):
            row: list[int] = [15 for _ in range(self._width)]
            self._grid.append(row)
    
    # AI that it shouldn't be an instance method?
    # Not checking for valid x, y values (data type)
    # Check entry and exit values too
    def cell_within_grid(self, x: int, y: int) -> bool:
        if x < 0 or x >= self._width or y < 0 or y >= self._height:
            return False
        return True
    
    def open_cell_wall(self, x: int, y: int, direction: Directions):  # what should it return? can't open that dir

        if not isinstance(direction, Directions):
            raise ValueError("Invalid 'direction' value")
        # if cell < 0 or cell > 15:
        #     raise ValueError("Invalid cell value")  # Defensive programming, unlikely to happen
        if not self.cell_within_grid(x, y):
             return  # error msg?
        
        # for target cell
        mask = 1 << direction
        self._grid[y][x] &= ~mask
        # print(f"{cell:04b}")

    # add bounds check for neighbour cell

    # parameters are wrong. need the adjacent cell too
    
    # north, 4 digit no inspect last digit
    # east, >> 1, inspect last digit
    # south, >> 2
    # west, >> 3



     


def main() -> None:
    
    # Testing 'clear cell wall'
    # Invalid input raises ValueError
    # open_cell_wall(0)
    
    # Correct shifting - passing 15 (fully closed) and open each dir
    # open_cell_wall(15, Directions.NORTH)
    # open_cell_wall(15, Directions.EAST)
    # open_cell_wall(15, Directions.SOUTH)
    # open_cell_wall(15, Directions.WEST)

    # Testing 'in grid' fx, mazegen instantiation works - yes
    maze_generator = MazeGenerator(5, 3)
    # assert maze_generator.cell_within_grid(0, 0) == True
    # assert maze_generator.cell_within_grid(4, 9) == True
    # assert maze_generator.cell_within_grid(0, 10) == False
    # assert maze_generator.cell_within_grid(-1, 9) == False
    
    # Testing row list compre, plus height, as isolated methods
    # for _ in range(maze_generator._height):
    #     row: list[int] = [15 for _ in range (maze_generator._width)]
    #     print(row)

    # Test create grid method
    maze_generator.create_grid()
    print(maze_generator._grid)

    # Test that updated 'open wall' fx opens correct cell. Expect 14 - yes
    maze_generator.open_cell_wall(4, 1, Directions.NORTH)
    print(maze_generator._grid)

if __name__ == "__main__":
     main()