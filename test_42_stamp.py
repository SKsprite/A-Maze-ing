from main import Directions, MazeGen, print_maze

# This was bfore create maze called add 42 stamp

def test_42_stamp(capsys) -> None:
    a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1))
    b: MazeGen = MazeGen(3, 3, (0, 0), (0, 1))

    # Maze gen goes to all cells, no more closed
    b.create_maze()
    assert sum(1 for row in b._grid for cell in row if cell == 15) == 0

    # Test valid 42 stamp in centre
    a.add_42_stamp()
    a.create_maze()
    print_maze(a._grid)

    # Test correct offset on odd no - visually checked, correct
    c = MazeGen(8, 6, (1, 0), (1, 1))
    c.add_42_stamp()
    c.create_maze()
    print_maze(c._grid)
    captured = capsys.readouterr()

    # Check 42 stamp on too-small maze - checked
    d = MazeGen(6, 8, (1, 0), (1, 1))
    try:
        d.add_42_stamp()
    except ValueError as err:
        print(err)
    captured = capsys.readouterr()
    assert captured.out == "Maze too small to create '42' pattern\n"

    # Entry/exit clash - checked
    entry_error = MazeGen(8, 6, (0, 0), (1, 1))
    try:
        entry_error.add_42_stamp()
    except ValueError as err:
        print(err)
    captured = capsys.readouterr()
    assert captured.out == "Entry is inside '42' pattern\n"

    exit_error = MazeGen(8, 6, (1, 0), (0, 1))
    try:
        exit_error.add_42_stamp()
    except ValueError as err:
        print(err)
    captured = capsys.readouterr()
    assert captured.out == "Exit is inside '42' pattern\n"