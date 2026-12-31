from ft_garden_analytics import (Plant, Flower, Tree, Vegetable, Seed, 
show_plant_stats)

# Test plant class static method - age older than a year
def test_one_yr_old() -> None:
    assert Plant.one_yr_old(365) == True
    assert Plant.one_yr_old(366) == True
    assert Plant.one_yr_old(30) == False
    assert Plant.one_yr_old(400) == True

# Test class method for anon plant
def test_class_method_anon() -> None:
    anon_plant = Plant.init_anon()
    assert anon_plant.name == "Unknown plant"
    assert anon_plant.height == 0.0
    assert anon_plant.age_curr == 0

# Test seed class. Inherits fr flower, holds # of seeds after blooming
# Test show
# If flower hasn't bloomed, shouldn't have seeds
# Skip testing height as 0dp and many dp
def test_seed(capsys) -> None:
    seed = Seed("moon flower", 65.7, 20, "light blue")
    seed.show()
    output = capsys.readouterr()
    assert output.out == ("Moon flower: 65.7cm, 20 days old\n"
                          "Color: light blue\n"
                          "Moon flower has not bloomed yet\n"
                          "Seeds: 0\n")

    # test bloom and show
    seed.bloom(50000)
    seed.show()
    output = capsys.readouterr()
    assert output.out == ("Moon flower: 65.7cm, 20 days old\n"
                          "Color: light blue\n"
                          "Moon flower is blooming beautifully!\n"
                          "Seeds: 50000\n")

# Test each plant has nested class
# Test each nested class tracks grow, age and show calls
def test_flower_seed_anon_stats(capsys):
    # Test seed
    seed2 = Seed("starry flower", 15, 5, "black")
    seed2.grow(5, 1.2)
    seed2.age(2)
    seed2.age(3)

    # Test correct no of age, grow, show calls
    assert seed2._stats._age_calls == 2
    assert seed2._stats._grow_calls == 1
    assert seed2._stats._show_calls == 0

    # Extra - test correct age and height
    assert seed2.height == 21
    assert seed2.age_curr == 10

    # Test display fx
    seed2.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Starry flower]\n"
                          "Stats: 1 grow, 2 age, 0 show\n")

    # Test encapsulation - skipped, already encapsulated

    # test anon plant (works as generic Plant)
    anon_plant_2 = Plant.init_anon()
    anon_plant_2.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Unknown plant]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")

    # test flower (duplicates main). seed tested in main
    flower2 = Flower("marigold", 5, 1, "orange")
    flower2.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Marigold]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")

# Test tree stats - # of produce shade calls
def test_tree_stats(capsys):
    
    # Test tree stats exists, has prod shade calls, and it's 0
    tree1 = Tree("mahogany", 600, 700, 80)
    assert tree1._stats._prod_shade_calls == 0

    # Test output of produce shade call
    tree1.produce_shade()
    output = capsys.readouterr()
    assert output.out == ("Tree Mahogany now produces a shade of 600.0cm long "
                          "and 80.0cm wide.\n")

    # Test that stats correctly reflects calls to produce shade
    tree1.produce_shade()
    tree1.produce_shade()
    assert tree1._stats._prod_shade_calls == 3
    output = capsys.readouterr() # Not checking, it's to get rid of text fr 2 calls

    # Test # of age grow show calls also correct
    assert tree1._stats._age_calls == 0
    assert tree1._stats._grow_calls == 0
    assert tree1._stats._show_calls == 0

    # Test display fxs
    tree1.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Mahogany]\n"
                            "Stats: 0 grow, 0 age, 0 show\n"
                            "3 shade\n")

    # test tree
    tree_2 = Tree("Whomping Willow", 450, 10000, 200)
    tree_2.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Whomping willow]\n"
                          "Stats: 0 grow, 0 age, 0 show\n"
                          "0 shade\n")

    # Basic: test init, show, produce shade calls...skip?
    # tree1.show()
    # output = capsys.readouterr()
    # assert output.out == ("Tree Mahogany now produces")

# Test veg stats
def test_veg_stats(capsys):
    veg2 = Vegetable("sweet potato", 0, 5, "December")
    veg2.display_stats()
    output = capsys.readouterr()
    assert output.out == ("[statistics for Sweet potato]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")

# Test outside 'display stats' fx
def test_plant_stats(capsys):
    # test anon plant (works as generic Plant)
    anon_plant_2 = Plant.init_anon()
    show_plant_stats(anon_plant_2)
    output = capsys.readouterr()
    assert output.out == ("[statistics for Unknown plant]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")

    # test flower (duplicates main). seed tested in main
    flower2 = Flower("marigold", 5, 1, "orange")
    show_plant_stats(flower2)
    output = capsys.readouterr()
    assert output.out == ("[statistics for Marigold]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")

    # test tree
    tree_2 = Tree("Whomping Willow", 450, 10000, 200)
    show_plant_stats(tree_2)
    output = capsys.readouterr()
    assert output.out == ("[statistics for Whomping willow]\n"
                          "Stats: 0 grow, 0 age, 0 show\n"
                          "0 shade\n")

    # test veg
    veg2 = Vegetable("sweet potato", 0, 5, "December")
    show_plant_stats(veg2)
    output = capsys.readouterr()
    assert output.out == ("[statistics for Sweet potato]\n"
                          "Stats: 0 grow, 0 age, 0 show\n")