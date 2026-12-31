from main import Directions, MazeGen

def test_dir_methods() -> None:
    # Test 'find opp dir' method of Directions class
    assert Directions.N.find_opp_dir() == Directions.S
    assert Directions.E.find_opp_dir() == Directions.W
    assert Directions.W.find_opp_dir() == Directions.E
    assert Directions.S.find_opp_dir() == Directions.N

    # Test 'find adj cell coords' method
    assert Directions.N.find_adj_cell_coords((1, 1)) == (1, 0)
    assert Directions.E.find_adj_cell_coords((1, 1)) == (2, 1)
    assert Directions.W.find_adj_cell_coords((1, 1)) == (0, 1)
    assert Directions.S.find_adj_cell_coords((1, 1)) == (1, 2)

def test_maze_clear_wall()-> None:
    a: MazeGen = MazeGen(15, 15, (0, 0), (0, 1))
    b: MazeGen = MazeGen(3, 3, (0, 0), (0, 1))

    # Check 'cell within grid' method
    assert b.cell_within_grid((0, 0)) == True
    assert b.cell_within_grid((2, 2)) == True
    assert b.cell_within_grid((0, 10)) == False
    assert b.cell_within_grid((-1, 2)) == False

    # Check 'clear cell' method fails for cells outside grid, and no changes made
    # Starting cell outside, adj cell outside
    assert b.clear_wall((10, 0), Directions.N) == False
    assert b.clear_wall((0, 0), Directions.W) == False
    assert sum(1 for row in b._grid for cell in row if cell == 15) == 9
    
    # # Check that it works for valid inputs and clears both cells' correct walls. Test each dir
    # check no other cells changed
    b.clear_wall((1, 1), Directions.E)
    assert b._grid[1][1] == 13
    assert b._grid[1][2] == 7
    assert sum(1 for row in b._grid for cell in row if cell == 15) == 7
    # b.show()
    
    a.clear_wall((14, 14), Directions.W)
    assert a._grid[14][14] == 7
    assert a._grid[14][13] == 13
    assert sum(1 for row in a._grid for cell in row if cell == 15) == 223
    
    assert a.clear_wall((13, 14), Directions.N) == True
    assert a._grid[14][13] == 12
    assert a._grid[13][13] == 11
    assert sum(1 for row in a._grid for cell in row if cell == 15) == 222

    assert a.clear_wall((13, 12), Directions.S) == True
    assert a._grid[12][13] == 11
    assert a._grid[13][13] == 10
    assert sum(1 for row in a._grid for cell in row if cell == 15) == 221
    
    # a.show()

    # Check IDing of valid directions. Visual check - works. This is now mazegen
    # Middle cell, corner cell
    # assert a.open_valid_adj_cell(0, 0) == [Directions.E, Directions.S]
    # assert a.open_valid_adj_cell(1, 1) == [Directions.N, Directions.E, Directions.S, Directions.W]