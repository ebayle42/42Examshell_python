DIRECTIONS = [  # (drow, dcol)
    ((0, 1), "H"), ((0, -1), "H-"),
    ((1, 0), "V"), ((-1, 0), "V-"),
    ((1, 1), "D1"), ((-1, -1), "D1-"),
    ((1, -1), "D2"), ((-1, 1), "D2-"),
]


def prism_detector(grid: list[str], pattern: str):
    if not grid or not pattern:
        return []
    found = []
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            for (dr, dc), code in DIRECTIONS:
                ok = True
                for k, char in enumerate(pattern):
                    r, c = row + dr * k, col + dc * k
                    if not (0 <= r < len(grid) and 0 <= c < len(grid[r])) or grid[r][c] != char:
                        ok = False
                        break
                if ok:
                    found.append((row, col, code))
    return found
