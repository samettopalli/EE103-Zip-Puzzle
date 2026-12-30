route = [5, 2, 3, 6, 9, 8, 7, 4, 1]


def choose_pins(route):
    return [route[0], route[4], route[8]]


boards = [
    (3, [0, 2, 3, 8]),
    (3, [square - 1 for square in choose_pins(route)]),
    (4, [15, 3, 5, 14, 8, 1]),
    (4, [2, 15, 5, 12, 1]),
    (5, [8, 3, 19, 18, 22, 15, 1, 16]),
    (5, [4, 5, 20, 12, 13, 22]),
    (6, [11, 2, 9, 23, 28, 34, 30, 6, 13, 25]),
    (6, [2, 3, 16, 27, 33, 25, 12, 13]),
    (7, [36, 15, 10, 6, 19, 26, 39, 46, 42, 7, 2]),
    (8, [2, 10, 9, 24, 35, 41, 49, 52, 55, 38, 31, 28, 13, 5])
]
levels = [(n, [divmod(i, n) for i in nums]) for n, nums in boards]


def is_adjacent(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def can_move(path, cell, level):
    n, numbers = level
    r, c = cell
    if not (0 <= r < n and 0 <= c < n):
        return False
    if not path:
        return cell == numbers[0]
    if cell in path or not is_adjacent(path[-1], cell):
        return False
    if cell == numbers[-1] and len(path) != n*n - 1:
        return False
    if cell in numbers:
        for target in numbers:
            if target not in path:
                return cell == target
    return True


def is_solved(path, level):
    n, numbers = level
    if len(path) != n*n:
        return False
    for i, cell in enumerate(path):
        if not can_move(path[:i], cell, level):
            return False
    return path[-1] == numbers[-1]


def cut_off_cells(path, level):
    n, numbers = level
    free = {(r, c) for r in range(n) for c in range(n)} - set(path)
    if numbers[-1] not in free:
        return free
    stack = [numbers[-1]]
    free.remove(numbers[-1])
    while stack:
        r, c = stack.pop()
        for cell in [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]:
            if cell in free:
                free.remove(cell)
                stack.append(cell)
    return free


def run_tests():
    first = levels[0]
    answer = [divmod(i, 3) for i in [0, 1, 2, 5, 4, 3, 6, 7, 8]]
    assert is_adjacent((0, 0), (0, 1))
    assert not is_adjacent((0, 0), (1, 1))
    assert not is_adjacent((0, 0), (0, 0))

    assert can_move([], (0, 0), first)
    assert not can_move([], (0, 1), first)
    assert not can_move([(0, 0)], (1, 0), first)
    assert not can_move(answer[:4], (2, 2), first)
    assert can_move(answer[:-1], (2, 2), first)

    assert is_solved(answer, first)
    assert not is_solved(answer[:-1], first)
    assert not is_solved(answer[::-1], first)
    assert is_solved([divmod(i-1, 3) for i in route], levels[1])

    wall = [(0, 0), (0, 1), (1, 1), (2, 1)]
    assert cut_off_cells(wall, first) == {(1, 0), (2, 0)}
    assert cut_off_cells(wall[:-1], first) == set()
    assert cut_off_cells(answer, first) == set()


def play():
    import pygame as pg

    pg.init()
    screen = pg.display.set_mode((500, 636))
    pg.display.set_caption("ROTA | EE 103")
    clock = pg.time.Clock()
    small = pg.font.Font(None, 23)
    normal = pg.font.Font(None, 29)
    title = pg.font.Font(None, 44)
    ink, paper = (16, 45, 50), (246, 245, 233)
    mint, gold = (87, 223, 182), (255, 193, 92)
    index = 0
    path = []
    checking = False
    running = True

    def label(text, font, color, center):
        image = font.render(text, True, color)
        screen.blit(image, image.get_rect(center=center))

    def center(cell):
        r, c = cell
        return left + c * side + side // 2, top + r * side + side // 2

    while running:
        level = levels[index]
        n, numbers = level
        side = 456 // n
        left = (500 - n * side) // 2
        top = 96
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_r:
                    path.clear()
                    checking = False
                if event.key == pg.K_c:
                    checking = not checking

            click = event.type == pg.MOUSEBUTTONDOWN and event.button == 1
            drag = event.type == pg.MOUSEMOTION and event.buttons[0]
            if (click or drag) and not is_solved(path, level):
                x, y = event.pos
                cell = ((y - top) // side, (x - left) // side)
                if len(path) > 1 and cell == path[-2]:
                    path.pop()
                elif can_move(path, cell, level):
                    path.append(cell)

        done = is_solved(path, level)
        isolated = cut_off_cells(path, level) if checking else set()
        next_pin = 1
        for cell in numbers:
            if cell not in path:
                break
            next_pin += 1

        screen.fill(ink)
        label("ROTA", title, paper, (68, 37))
        label(f"LEVEL  {index+1:02} / {len(levels)}", small, mint, (416, 37))
        for i in range(len(levels)):
            color = mint if i < index else gold if i == index else (54, 87, 90)
            pg.draw.rect(screen, color, (22 + 46*i, 69, 42, 5), border_radius=2)

        for r in range(n):
            for c in range(n):
                box = pg.Rect(left + c*side, top + r*side, side-2, side-2)
                blocked = (r, c) in isolated
                pg.draw.rect(screen, (255, 181, 163) if blocked else paper, box, border_radius=6)
                if blocked:
                    label("X", small, (130, 47, 32), (box.right-11, box.top+12))
                else:
                    pg.draw.circle(screen, (194, 206, 191), center((r, c)), 4)

        radius = min(32, side // 3)
        for a, b in zip(path, path[1:]):
            pg.draw.line(screen, (23, 173, 135), center(a), center(b), 14)
        for cell in path:
            pg.draw.circle(screen, (23, 173, 135), center(cell), 7)
        for i, cell in enumerate(numbers, 1):
            color = (8, 116, 95) if cell in path else ink
            if i == next_pin:
                pg.draw.circle(screen, gold, center(cell), radius + 5)
            pg.draw.circle(screen, color, center(cell), radius)
            label(str(i), normal, paper, center(cell))
        if path:
            ring = radius + 4 if path[-1] in numbers else 11
            pg.draw.circle(screen, ink, center(path[-1]), ring, 2)

        message = "Start at 1" if not path else f"Next pin  {next_pin}"
        if checking:
            message = "Free cells connected"
        if isolated:
            message = f"Cut off: {len(isolated)}   /   Undo a step"
        if done:
            message = "Solved!"
        label(message, normal, (255, 181, 163) if isolated else mint, (250, 578))
        mode = "ON" if checking else "OFF"
        label(f"C   Continuity {mode}         R   Restart         {len(path)}/{n*n} cells",
              small, paper, (250, 611))
        pg.display.flip()
        if done:
            pg.time.wait(1300)
            index = (index + 1) % len(levels)
            checking = False
            path.clear()
        clock.tick(60)
    pg.quit()


if __name__ == "__main__":
    run_tests()
    play()
