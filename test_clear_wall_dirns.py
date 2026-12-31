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