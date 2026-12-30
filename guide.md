
# A-Maze-ing — Learning Guide (no code, just the thinking)

Goal: understand every part well enough that you can write it yourself and rewrite it during evaluation. Each section ends with **"Try it yourself"** tasks you can do before you write any code.

---

## 0. The mental model: a maze is a grid and a graph

**The grid view.** The maze is a grid with WIDTH × HEIGHT cells. Each cell has 4 walls. The subject stores them as 4 bits:

| Bit | Value | Direction | Step (dx, dy) | Opposite |
|---|---|---|---|---|
| 0 | 1 | North | (0, -1) | South |
| 1 | 2 | East | (+1, 0) | West |
| 2 | 4 | South | (0, +1) | North |
| 3 | 8 | West | (-1, 0) | East |

- `F` (15 = 1111) means all walls are closed. Every cell starts this way, and the "42" cells stay this way.
- `0` means all 4 walls are open.
- x is the column and y is the row. y grows **downward**, so North is y − 1.

**The coherence rule.** A wall is shared by two cells. When you "carve" between A and B, you must clear A's bit for that direction **and** B's bit for the opposite direction, in one operation. Put this in a single function and always call it. Never clear one bit by hand. This one habit prevents the most common bug in this project.

**The graph view.** Think of each cell as a node and each open wall as an edge between two nodes. Almost everything in this project becomes simple graph theory:

| Maze concept | Graph concept |
|---|---|
| Fully connected maze | Connected graph |
| Perfect maze (exactly one path between any two cells) | **Spanning tree**: E = V − 1 and connected |
| Dead end | A node with degree 1 (exactly 1 open wall, 3 closed) |
| Number of independent loops | **E − V + 1** (the cyclomatic number) |
| Shortest path | BFS |

Keep that table in your head. It's also how you'll write your tests.

**Try it yourself**

- On paper, draw a 3×3 grid. What is the hex value of a cell whose only open wall is North? Answer: 14 (E), because E + S + W = 2 + 4 + 8.
- Why must every corner tile of the outer border stay closed? Re-read "there must be walls at the external borders".

---

## 1. Maze generation algorithms

All three classic algorithms build a **spanning tree** over the cells. That's why they produce perfect mazes. They differ in the *texture* of the result.

### 1a. Recursive backtracker (randomised DFS). Start with this one.

The idea: walk randomly, knock down walls as you go, and back up when you're stuck.

1. Every cell starts with all walls closed and is marked "unvisited".
2. Pick a starting cell. Mark it visited and push it onto a stack.
3. Loop while the stack is not empty:
   - Look at the cell on top of the stack.
   - Collect its neighbours that are inside the grid **and** unvisited.
   - If there are any: pick one at random, carve the wall between them, mark it visited, and push it.
   - If there are none: pop. This is the "backtrack".
4. When the stack is empty, every reachable cell has been visited exactly once, by exactly one carved edge. That gives you a tree.

Why it's a tree: each cell is entered only once, through a single carved wall. Count it: V cells and V − 1 carved walls.

The texture: long, winding corridors and relatively few dead ends. It looks nice.

**Python trap:** don't write this as a recursive function. A 100×100 maze would need 10,000 levels of recursion, and Python's default limit is about 1,000. Use an explicit list as your stack.

### 1a-bis. Worked example: DFS by hand on a 3×3 grid

Label the cells like this. Every cell starts with all 4 walls closed:

```
A B C
D E F
G H I
```

You need a stack (a pile where you only touch the top) and a record of visited cells. At each step, look at the cell on top of the stack:

- **If it has unvisited neighbours:** pick one at random, carve the wall between them, mark the neighbour visited, and push it.
- **If it doesn't:** pop it off the stack. This is the backtrack.

Here's one run. The "random" picks were chosen so you can see a backtrack happen:

| Step | Top of stack | Unvisited neighbours | Action | Stack after |
|---|---|---|---|---|
| 1 | A | B, D | carve A–B | A B |
| 2 | B | C, E | carve B–E | A B E |
| 3 | E | D, F, H | carve E–F | A B E F |
| 4 | F | C, I | carve F–C | A B E F C |
| 5 | C | none (B and F visited) | **pop** | A B E F |
| 6 | F | I | carve F–I | A B E F I |
| 7 | I | H | carve I–H | … I H |
| 8 | H | G (E is visited) | carve H–G | … H G |
| 9 | G | D | carve G–D | … G D |
| 10+ | D, then each cell below it | none | pop, pop, pop… | empty, done |

The result:

```
+---+---+---+
| A   B | C |
+---+   +   +
| D | E   F |
+   +---+   +
| G   H   I |
+---+---+---+
```

From A to I there's exactly one route: A→B→E→F→I.

**Why E = V − 1 here.** Count the carves: A–B, B–E, E–F, F–C, F–I, I–H, H–G, G–D. That's 8 walls for 9 cells.

- The starting cell (A) gets in for free, with no carve.
- Every other cell gets in **exactly once**, the moment DFS carves into it. After that it's visited, so it's never carved into again.
- So each of the other 8 cells costs exactly one carve: E = V − 1.

That's also why there are no loops. A loop would need a wall opened between two cells that are *already* connected. DFS only ever opens a wall toward an *unvisited* cell, so it can never do that. Think of a family tree: everyone except the first ancestor has exactly one link to a parent, so the number of links is the number of people minus one.

**Try it yourself**

- Repeat on paper, rolling a die for each random pick. Check that you always get 8 carves and no loops.
- Cell A above has only its East wall open. What hex digit does it get? (N=1, E=2, S=4, W=8.)
- Which cells in the result are dead ends?

### 1b. Randomised Prim's

1. Start from one cell and mark it "in".
2. Keep a **frontier**: the cells that are not "in" but touch an "in" cell.
3. Repeatedly pick a **random** frontier cell. Connect it to one random "in" neighbour, mark it "in", and add its own new neighbours to the frontier.

The texture: lots of short branches and many dead ends. It's a good second algorithm for the "multiple algorithms" bonus.

### 1c. Randomised Kruskal's

1. Make a list of every interior wall and shuffle it.
2. Each cell starts in its own "set". The data structure for this is called **union-find** (disjoint sets).
3. For each wall: if the two cells it separates are in **different** sets, remove the wall and merge the sets. If they're in the same set, removing the wall would create a loop, so skip it.

The texture: very uniform-looking. It also teaches you union-find, which is useful in many later projects.

### Randomness and seeds (mandatory)

- Create **your own** random generator object from the `random` module's `Random` class, seeded with the config value. Don't use the global functions. That way, the same seed always gives the same maze, and nothing else in your program can disturb the sequence.
- Every random choice (picking a neighbour, shuffling) must go through that object.
- Iterate over things in a deterministic order: lists, or ranges over x and y. Avoid relying on the order of a set or dict that you built in a random way.
- If no seed is given, generate one and print it. That way any interesting maze can be reproduced.

**Try it yourself**

- Explain to a peer why DFS can never create a loop.

---

## 2. The "42" pattern

The 42 is a set of cells that are **fully closed (F)** and that the generator must never enter.

1. Design the digits as a small bitmap. For example, each digit is 3 wide × 5 tall, with a 1-column gap between them, so 7 × 5 in total. Write down which (dx, dy) offsets are "on".
2. Choose an anchor position so the pattern sits roughly in the middle.
3. **Before** generation, mark those cells as "visited/blocked". The generator then skips them automatically, because they look already visited.
4. If the grid is too small (pattern plus some margin doesn't fit), skip the pattern and **print an error message**, as the subject requires.
5. Validate that ENTRY and EXIT don't land on a pattern cell. If they do, report a clear error.

Things to watch out for:

- **The non-perfect mode requires the centre cell to be an open corridor.** If you centre the 42, the exact centre might fall on a digit. Place it so the centre lands in the gap column between the "4" and the "2", or shift it. Think about how odd and even widths change this.
- Check that your digit shapes don't **enclose** a region. A closed "4" or an "8" would trap cells, and those cells would become isolated. A blocky 4 drawn as an open top, like `X.X / X.X / XXX / ..X / ..X`, doesn't trap anything.
- After generating, run a BFS from the entry and confirm it reaches every non-42 cell. Your tests should do this too.

---

## 3. Perfect mode (PERFECT=True)

Good news: any of the three algorithms already produces a spanning tree over the non-42 cells. So:

- There is exactly one path between entry and exit (in fact between *any* two cells).
- The "no 3×3 open area" rule is automatically satisfied. Even a 2×2 open block would contain a loop, and a tree has none.

You only need to verify it. Check that the graph is connected and that E = V − 1, counting only non-42 cells.

---

## 4. Non-perfect "Pac-Man" mode (the default): braiding

The requirements, translated into graph language:

| Requirement | Graph meaning |
|---|---|
| Every corridor reachable | Connected |
| Four corners and centre are corridors | Those cells are not part of the 42 |
| At least two independent routes | **E − V + 1 ≥ 2**. A tree with only one wall removed gives exactly 1, which is not enough. |
| Dead ends rare (or zero for the bonus) | Few or no nodes with degree 1 |
| No 3×3 open area | A local geometric check |

**Strategy: generate a perfect maze, then "braid" it.**

1. Generate a perfect maze as usual.
2. Find every dead end: a non-42 cell with exactly 3 closed walls.
3. For each dead end, choose one of its closed walls to open:
   - Never pick a border wall or a wall that touches a 42 cell.
   - Prefer opening toward a neighbour that is **also** a dead end. That one removal fixes two dead ends at once.
   - **Before** opening, run your "would this create a 3×3 open area?" check. If it would, try a different wall.
4. Opening a wall changes the degree of two cells. Because of that, either re-scan after a full pass or update as you go. Repeat until nothing more can be fixed.
5. Decide your policy:
   - **Full braid** (bonus): try to remove *all* dead ends.
   - **Partial braid**: remove a percentage of them. This is a good extra config key, for example `BRAID=1.0`.
6. Afterwards, verify E − V + 1 ≥ 2. On a tiny maze it might not hold. If so, open a few extra random interior walls (still checking the 3×3 rule) or report that the size is impossible.

**The 3×3 check, in words:** a 3×3 block of cells is "open" when all 12 walls *inside* the block are open. (Count them yourself: 6 horizontal-neighbour walls and 6 vertical ones.) When you want to open one wall between A and B, only the 3×3 windows that contain **both** A and B can change. Enumerate those few windows and test each one. Write this as its own small function, because you'll reuse it in tests.

**Why braiding works:** opening a wall between two cells that were already connected adds an edge to a connected graph, which adds exactly one loop. Every dead end you remove adds one loop, so you'll easily pass the "≥ 2 routes" rule.

**Try it yourself**

- On paper, take your hand-made 3×3 DFS maze and braid it. How many dead ends could you remove? What is E − V + 1 afterwards?
- Sketch a case where opening a wall would create a 3×3 open block.

---

## 5. Solving: the shortest path (BFS)

The output file needs the shortest path, and the display needs it too.

1. Put the entry in a queue and record it as "seen".
2. Pop the front cell. For each direction whose wall is **open**, if the neighbour hasn't been seen, record `parent[neighbour] = (current cell, direction)` and enqueue the neighbour.
3. Stop when you reach the exit.
4. Walk backwards from the exit through the parents, collecting the direction letters, then reverse the list. That gives you a string like `EESSWS…`.

### Why BFS and not DFS

BFS explores in "rings" of distance: everything 1 step away, then everything 2 steps away, and so on. So the first time it touches the exit, it got there by a shortest route. That's guaranteed, not luck.

DFS commits to one direction and goes as deep as it can before trying anything else, so it gives you *a* path, not necessarily the shortest.

- **In a perfect maze they give the same answer,** because only one path exists.
- **In braided mode they don't.** For example, suppose A and B are neighbours with the wall between them open, and there's also a long way round A→D→G→H→E→B. If DFS happens to try South first from A, it reports the 5-step route instead of the 1-step one.

So: **DFS for making the maze** (long winding corridors), **BFS for solving it**.

### Data structures you need (no tree object required)

You don't build a separate tree object. The grid already *is* the graph: a cell's neighbours are found from its open wall bits.

| Algorithm | Container | Operations | Python tool |
|---|---|---|---|
| DFS generation | **Stack** (last in, first out) | add to end, look at end, remove from end | a plain `list`: `append`, `[-1]`, `pop()` |
| BFS solving | **Queue** (first in, first out) | add to end, remove from front | `collections.deque`: `append`, `popleft()` |
| Both | Visited / seen record | "have I been here?" | a `set` of (x, y), or a 2D list of booleans |
| BFS | Parent record | "how did I reach this cell?" | a `dict` from cell to (previous cell, direction) |

Notes:

- **There is no `collections.stack` and no `collections.queue`.** The `collections` module gives you `deque`, which can act as either. For a stack, a plain list is the normal choice, because adding and removing at the end of a list is fast.
- Don't use popping from the front of a list (`pop(0)`) for BFS. It shifts every element and gets slow on big mazes. `deque.popleft()` doesn't.
- The standard library's `queue` module (`queue.Queue`) is for passing data between **threads**. It works but is slower and meant for a different job, so don't use it here.
- The parent dict *is* a tree, called the "BFS tree". You get it for free, and it's what lets you walk back from the exit to the entry.

### What about Dijkstra and A*?

These are two different algorithms, and neither finds a *shorter* path than BFS in this maze:

- **Dijkstra** finds shortest paths when edges have different costs (weights), for example roads of different lengths. It uses a priority queue (`heapq`) to always expand the cheapest cell next. In your maze every step costs 1, so Dijkstra explores in exactly the same rings as BFS and gives the same answer. It just does extra work.
- **A\*** is Dijkstra plus a "hint" (heuristic) that estimates the remaining distance to the exit. In a grid that's the Manhattan distance: |x1 − x2| + |y1 − y2|. The hint steers the search toward the exit, so it usually **looks at fewer cells**. The path length is the same shortest length as BFS. It's faster to find, not better.

For this project, BFS is the simplest correct choice. A* is a nice optional extra if you want to learn priority queues, and it could be shown as a visual comparison ("cells explored by BFS vs A*").

**Try it yourself**

- On your hand-made 3×3 maze, run BFS from A to I on paper. Write down the queue after each step and the parent of each cell.
- Open one extra wall (for example D–E) and run BFS again. Did the path change?

---

## 6. Output file format

1. One line per row. Each line has one hex digit per cell (`0`–`F`), with no separators. Decide uppercase vs lowercase, and check what `maze_analyzer.py` accepts.
2. An empty line.
3. The entry as `x,y`.
4. The exit as `x,y`.
5. The path letters.
6. Every line ends with `\n`, including the last one.

Run the provided `maze_analyzer.py` on your output constantly. It's a free checker for coherence and for the mode.

---

## 7. Config parsing and error handling

Steps:

1. Open the file with a context manager (`with`) and catch the error for a missing file or missing permissions.
2. For each line: strip it, skip empty lines and lines starting with `#`, then split on the **first** `=` only.
3. Store the result in a dict, uppercasing keys if you want to be lenient.
4. Check that all 6 mandatory keys exist.
5. Convert values: ints for WIDTH and HEIGHT, `x,y` pairs for ENTRY and EXIT, and a bool for PERFECT. Accept `True`/`False` and decide whether to be case-insensitive.
6. Validate the meaning: sizes > 0 (and a sensible maximum), entry and exit in bounds, entry ≠ exit, neither on the 42, and the output filename not empty.

Design tip: define your own exception class, for example a config error, and raise it with a clear message. Have your main file catch it once, print the message, and exit cleanly. That covers the "never crash" rule without scattering prints everywhere.

---

## 8. Project structure (reusability is graded)

The rule: **the generator knows nothing about files, configs, or screens.** It takes parameters and exposes data.

```
repo/
├── a_maze_ing.py          # main: parse config → generate → write → display loop
├── config.txt             # default config (mandatory)
├── mazegen/               # the reusable package
│   ├── __init__.py        # exposes MazeGenerator
│   └── generator.py       # MazeGenerator class: generate, solve, access grid
├── app/                   # not part of the package
│   ├── config.py          # parsing + validation + ConfigError
│   ├── writer.py          # hex output file
│   ├── render_ascii.py
│   └── render_mlx.py      # only if you do MLX
├── tests/
├── pyproject.toml         # build config for the mazegen package
├── Makefile, README.md, LICENSE.md, .gitignore
└── mazegen-1.0.0-py3-none-any.whl   # built artifact at the repo root
```

What the `MazeGenerator` class should offer:

- A constructor that takes width, height, seed, perfect, and optionally entry/exit/algorithm.
- A method that generates the maze.
- A way to read the grid (for example, a list of lists of ints, or a method returning the walls of cell (x, y)).
- A method that returns a shortest path between two cells.
- Ideally, a way to know which cells belong to the 42.

Packaging: `pyproject.toml` describes the package (name `mazegen`, version, which folder to include). Then `pip install build` followed by `python -m build` produces the `.whl` and `.tar.gz` in `dist/`, and you copy the wheel to the repo root. The evaluator will rebuild it, so practise doing this in a fresh venv.

**LICENSE.md:** MIT is the common choice. It's short and explicitly allows reuse and redistribution. Read it and be ready to explain why you picked it.

---

## 9. Terminal ASCII rendering

### 9a. From cells to characters: the "tile grid"

Wall bits are awkward to draw directly. Instead, convert the maze into a bigger grid of **tiles** that is (2·HEIGHT + 1) rows by (2·WIDTH + 1) columns:

- Tile (2y+1, 2x+1) is the **inside** of cell (x, y). It's always floor, except for 42 cells.
- The tile right of a cell, (2y+1, 2x+2), is its **East wall**. It's a wall if the East bit is set.
- The tile below a cell, (2y+2, 2x+1), is its **South wall**.
- Tiles where both coordinates are even are **corner posts**. Draw them as walls.
- Row 0 and column 0 are the North and West borders.

A 2×2 maze in this style looks like:

```
+--+--+
|     |
+  +--+
|     |
+--+--+
```

The trick that makes it look good: draw **each tile as 2 characters wide**, because terminal characters are about twice as tall as they are wide. With full blocks (`██`) for walls and two spaces for floor, you get square-looking cells.

### 9b. Colours with ANSI escape codes

Terminals understand special character sequences that start with the ESC character (written `\033` or `\x1b` in a Python string), followed by `[`, some numbers, and `m`. Examples:

| Sequence | Effect |
|---|---|
| ESC`[0m` | Reset everything. Always print this after coloured text. |
| ESC`[31m` … ESC`[37m` | Foreground: red, green, yellow, blue, magenta, cyan, white |
| ESC`[41m` … ESC`[47m` | Background colours (same order) |
| ESC`[90m`–`97m` / `100m`–`107m` | Bright foreground / background |
| ESC`[38;5;Nm` / ESC`[48;5;Nm` | 256-colour palette (N = 0–255) |
| ESC`[38;2;R;G;Bm` | True colour, if the terminal supports it |
| ESC`[2J` then ESC`[H` | Clear the screen and move the cursor to the top-left |

A clean technique: give each **tile type** a role (wall, floor, path, entry, exit, pattern42), then map each role to a background colour. Print two **spaces** with that background. You don't even need block characters, because coloured spaces make solid squares.

### 9c. Drawing the solution path

Convert the path letters back into a list of cells by starting at the entry and stepping. Then mark as "path":

- the inside tile of every cell on the path, **and**
- the wall tile *between* each consecutive pair of cells. It's open, so it's floor, and colouring it connects the line.

Entry and exit get their own roles, so they get their own colours.

### 9d. The interaction loop

Keep the program's **state** in one object: the current maze, a "show path" flag, the current palette index, and the seed.

1. Clear the screen and render from the state.
2. Print a menu: `1) regenerate  2) show/hide path  3) change wall colour  4) colour the 42  5) quit`.
3. Read a choice with `input()` and update the state:
   - Regenerate: new seed, new maze, new path.
   - Toggle: flip the flag.
   - Colour: move to the next entry in a list of palettes.
4. Go back to step 1.

Handle Ctrl-C and Ctrl-D (`KeyboardInterrupt`, `EOFError`) so they quit cleanly instead of showing a traceback.

---

## 10. MiniLibX (MLX) graphical display

MLX is 42's small graphics library, originally in C. 42 provides a Python binding for this project. Check the intra and project resources for the exact package and its function list, because names and signatures can differ between versions. Conceptually it always works like this:

1. **Init:** create the MLX connection, then a window with a width, height in pixels, and title.
2. **Image buffer:** create an image the size of the window and ask MLX for its raw pixel memory. You get a byte buffer plus "bits per pixel", "size_line" (bytes per row), and endianness. A pixel at (px, py) lives at byte offset `py * size_line + px * (bpp / 8)`. Usually that's 4 bytes in B, G, R, A order. Writing pixels into this buffer and then pushing the whole image to the window once is **much** faster than drawing pixel by pixel to the window.
3. **Drawing:** choose a cell size in pixels, for example 20. Reuse the **same tile grid** from the ASCII renderer, where each tile becomes a filled rectangle of pixels. You only need one primitive: "fill rectangle with colour".
4. **Show:** put the image to the window.
5. **Events:** register a key hook, a callback that receives a keycode, and a hook for the window close button. Then start the MLX loop. It blocks forever and calls your hooks. On Linux, keycodes are X11 keysyms (for example, Escape is 65307). Print the keycodes you receive to discover the others.
6. **Redraw on change:** in your key callback, update the state (same state object as the ASCII version!), redraw into the image, and put it to the window again.
7. **Cleanup:** destroy the image and window when quitting.

**Recommendation:** the subject only requires **one** of the two displays. Do ASCII first, because it's simpler and easier to debug. Only add MLX once everything else works. If both renderers consume the same tile grid and the same state, MLX is mostly "draw rectangles instead of characters".

---

## 11. Unit testing with pytest

### The basics

- Install it in your venv with `pip install pytest`.
- pytest finds files named `test_*.py` (put them in `tests/`) and runs every function in them whose name starts with `test_`.
- Inside a test you use a plain `assert`. If the assertion is false, pytest shows you exactly which values differed.
- Run tests with `pytest`. Useful flags: `-v` (verbose), `-x` (stop at the first failure), `-k regen` (only tests whose name contains "regen"), `--lf` (rerun the last failures).
- Structure each test as **Arrange → Act → Assert**: set up inputs, call one thing, check the result.

### Features you'll want

| Feature | What it does | Use it for |
|---|---|---|
| `pytest.raises(SomeError)` used as a `with` block | The test passes only if the block raises that error | Bad configs must raise your config error |
| The `tmp_path` fixture (add it as a test parameter) | pytest gives you a fresh temporary folder | Writing test config files and output files |
| `@pytest.mark.parametrize` | Runs the same test with many inputs | Run every maze test on 50 seeds and several sizes |
| Your own fixtures (`@pytest.fixture`) | A function that builds something reusable, injected by parameter name | A "small perfect maze" shared by many tests |

### What to test: properties, not pictures

Your mazes are random, so you can't compare against a fixed expected maze. Instead, test **invariants** that must hold for *every* seed. This is called property-based testing, and it's the most valuable idea in this section.

Generator tests:

1. **Coherence:** for every pair of neighbours, A's East bit equals B's West bit, and A's South bit equals the North bit of the cell below.
2. **Borders closed:** every edge cell has its outward wall set.
3. **Reproducibility:** the same seed gives an identical grid twice. Different seeds usually give different grids.
4. **42 pattern:** every pattern cell equals 15. When the grid is too small, there's no pattern and no crash.
5. **Connectivity:** a BFS from the entry reaches every non-42 cell.
6. **Perfect mode:** counting only non-42 cells, open edges = cells − 1.
7. **Braided mode:** E − V + 1 ≥ 2. Dead ends ≤ your threshold (0 for the bonus). Corners and centre are not 42 cells.
8. **No 3×3 open block** anywhere.
9. **Path validity:** start at the entry and apply each letter. Every step must go through an open wall and stay in bounds, and you must end at the exit. The path length must equal the BFS distance.

Config tests (each with `tmp_path` plus `pytest.raises`): file not found, missing key, `WIDTH=abc`, negative size, entry out of bounds, entry == exit, comments and blank lines ignored, a valid file parses correctly.

Writer test: write a maze, read the file back, and check the number of lines, the hex characters, the empty line, and the last three lines.

Tip: write small **helper functions** in your test module ("count open edges", "count dead ends", "bfs reachable cells"). Notice that they're the same ideas as the table in section 0.

Add a `test` rule to your Makefile, and keep tests passing flake8 and mypy too.

---

## 12. Suggested order of work

1. Grid plus the carve function plus a dumb ASCII printer (no colours). Check coherence by eye.
2. DFS generation with a seed. Write the coherence/border/reproducibility tests now.
3. BFS solver plus the output file. Run `maze_analyzer.py`.
4. Config parser plus error handling plus `a_maze_ing.py` wiring.
5. The 42 pattern (mind the centre cell).
6. Braiding plus the 3×3 check. Write the braided-mode tests.
7. Colours, path toggle, interaction loop.
8. Package (`pyproject.toml`, build, wheel at root), LICENSE, README, Makefile, flake8/mypy clean.
9. Bonuses: zero dead ends, Prim's/Kruskal's, animation (re-render after each carve step), MLX.

## 13. Questions to be ready for at evaluation

- Why does DFS generation always produce a perfect maze?
- What does E − V + 1 tell you, and why is it 0 for a perfect maze?
- Why BFS for the shortest path instead of DFS?
- Why don't you need Dijkstra or A* here, and what would A* change?
- Why a list for the DFS stack but a deque for the BFS queue?
- If I asked you to add a 5th "wall state" or show visited cells in another colour, where in your code would that change go?
- How would you change the cell size or swap the colours in your renderer?
