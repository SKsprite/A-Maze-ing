from main import Directions, MazeGen, print_maze

def test_3x3():


    a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1), 13)

    # Check single-grid fx returns False for out of bounds grid
    # (Using dummy wall (0, 0), Directions.E since these return False on bounds check)
    assert a._check_open_3x3_created((0, 0), (0, -2), (0, 0), Directions.E) == False
    assert a._check_open_3x3_created((2, 2), (0, -2), (0, 0), Directions.E) == False

    # Check true for empty maze
    empty_9 = MazeGen(3, 3, (0, 0), (0, 1), 25)
    empty_9._grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    print_maze(empty_9._grid)
    assert empty_9._check_open_3x3_created((0, 0), (0, 0), (0, 0), Directions.E) == True

    # Add external wall, doesn't change
    # Bottom left cell south wall (4), top right east wall (2)
    empty_9._grid = [[0, 0, 2], [0, 0, 0], [4, 0, 0]]
    assert empty_9._check_open_3x3_created((0, 0), (0, 0), (0, 0), Directions.E) == True
    print_maze(empty_9._grid)

    # Add two internal walls: (0, 0) East AND (1, 2) East. Changes to False
    # Proposing to knock down (0, 0) East still leaves (1, 2) East intact
    empty_9._grid = [
        [2, 8, 2],  # (0, 0) East (2) matches (1, 0) West (8)
        [0, 0, 0],
        [4, 2, 8],  # (1, 2) East (2) matches (2, 2) West (8)
    ]
    assert empty_9._check_open_3x3_created((0, 0), (0, 0), (0, 0), Directions.E) == False
    print_maze(empty_9._grid)

    # Only one internal wall: (1, 2) East.
    # Proposing to knock down (1, 2) East leaves no internal walls -> True
    empty_9._grid = [
        [0, 0, 2],
        [0, 0, 0],
        [4, 2, 8],
    ]
    assert empty_9._check_open_3x3_created((0, 0), (0, 0), (1, 2), Directions.E) == True
    
    
    
    # a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1), 13)

    # # Check single-grid fx returns False for out of bounds grid,
    # # grid with walls
    # # Visually checked below, correctly prints 9 coords
    # # To update fx call below with new required parameters
    # assert a._check_open_3x3_created((0, 0), (0, -2)) == False
    # assert a._check_open_3x3_created((2, 2), (0, -2)) == False

    # # Check true for empty maze
    # empty_9 = MazeGen(3, 3, (0, 0), (0, 1), 25)
    # empty_9._grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    # print_maze(empty_9._grid)
    # assert empty_9._check_open_3x3_created((0, 0), (0, 0)) == True

    # # Add external wall, doesn't change
    # # Bottom left cell south wall, top right east wall
    # empty_9._grid = [[0, 0, 2], [0, 0, 0], [4, 0, 0]]
    # assert empty_9._check_open_3x3_created((0, 0), (0, 0)) == True
    # print_maze(empty_9._grid)

    # # Add internal wall, changes
    # empty_9._grid = [[0, 0, 2], [0, 0, 0], [4, 2, 8]]
    # assert empty_9._check_open_3x3_created((0, 0), (0, 0)) == False
    # print_maze(empty_9._grid)


    # To test
    # Goes through all the possible 3x3 grids
    # Ignores the wall which is proposed to be knocked down. N, E, W, S