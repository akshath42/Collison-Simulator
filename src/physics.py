def detect_collision(a, b):
    return a.rect.colliderect(b.rect)


def resolve_wall_collision(block, left_bound, right_bound):
    if block.x < left_bound and block.velocity < 0:
        block.x = left_bound
        block.velocity = -block.velocity
    elif block.x + block.width > right_bound and block.velocity > 0:
        block.x = right_bound - block.width
        block.velocity = -block.velocity


def resolve_collision(a, b):
    left, right = (a, b) if a.x <= b.x else (b, a)

    if left.velocity - right.velocity <= 0:
        return

    m1, u1 = a.mass, a.velocity
    m2, u2 = b.mass, b.velocity
    total_m = m1 + m2
    a.velocity = ((m1 - m2) * u1 + 2 * m2 * u2) / total_m
    b.velocity = ((m2 - m1) * u2 + 2 * m1 * u1) / total_m

    overlap = (left.x + left.width) - right.x
    if overlap > 0:
        left.x -= overlap * (right.mass / total_m)
        right.x += overlap * (left.mass / total_m)
