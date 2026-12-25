import pygame as pg

boards = [
    (3, [0, 2, 3, 8]),
    (3, [2, 6, 4]),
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


# Tests

first = levels[0]

answer = [divmod(i, 3) for i in [0, 1, 2, 5, 4, 3, 6, 7, 8]]

assert is_adjacent((0, 0), (0, 1))
assert not is_adjacent((0, 0), (1, 1))
assert not is_adjacent((0, 0), (0, 0))

assert can_move([], (0, 0), first)
assert not can_move([], (0, 1), first)
assert not can_move([(0, 0)], (1, 0), first)

assert is_solved(answer, first)
assert not is_solved(answer[:-1], first)
assert not is_solved(answer[::-1], first)


# Game Screen

pg.init()

screen = pg.display.set_mode((480, 560))
pg.display.set_caption("ROTA")

font = pg.font.Font(None, 32)
clock = pg.time.Clock()

index = 0
path = []
running = True


def center(cell):
    r, c = cell
    return (c * side + side // 2, r * side + side // 2 + 60)


while running:

    level = levels[index]
    n, numbers = level
    side = 480 // n

    for event in pg.event.get():

        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN and event.key == pg.K_r:
            path.clear()

        click = event.type == pg.MOUSEBUTTONDOWN and event.button == 1

        drag = event.type == pg.MOUSEMOTION and event.buttons[0]

        if (click or drag) and not is_solved(path, level):

            x, y = event.pos
            cell = ((y - 60) // side, x // side)

            if len(path) > 1 and cell == path[-2]:
                path.pop()

            elif can_move(path, cell, level):
                path.append(cell)

    screen.fill("#14243B")

    done = is_solved(path, level)

    title = "Solved!" if done else f"ROTA   {index+1}/10     R: restart"

    screen.blit(font.render(title, True, "white"), (20, 19))

    for r in range(n):
        for c in range(n):

            box = pg.Rect(c*side, 60+r*side, side-2, side-2)

            pg.draw.rect(screen, "#FFF9EB", box, border_radius=6)

    for a, b in zip(path, path[1:]):

        pg.draw.line(screen, "#31C5A2", center(a), center(b), 16)

    for cell in path:

        pg.draw.circle(screen, "#31C5A2", center(cell), 9)

    for i, cell in enumerate(numbers, 1):

        color = "#087A68" if cell in path else "#14243B"

        pg.draw.circle(screen, color, center(cell), 23)

        text = font.render(str(i), True, "white")

        screen.blit(text, text.get_rect(center=center(cell)))

    pg.display.flip()

    if done:

        pg.time.wait(1300)

        index = (index + 1) % len(levels)

        path.clear()

    clock.tick(60)

pg.quit()
