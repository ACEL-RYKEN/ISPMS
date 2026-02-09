def generate_slots(frame_width, frame_height):
    """
    Perspective-aware slot generation.
    Each row has its own size.
    """

    slots = []

    # -------- CONFIGURE ROWS MANUALLY (ONCE) --------
    rows = [
        # (y, slot_width, slot_height, x_start, x_end, gap)
        (90,  90, 180,  40, frame_width - 200, 15),   # FAR row
        (180, 100, 200, 40, frame_width - 200, 18),
        (280, 120, 230, 40, frame_width - 200, 20),
        (390, 140, 260, 40, frame_width - 200, 22),  # NEAR row
    ]

    for y, sw, sh, x_start, x_end, gap in rows:
        x = x_start
        while x + sw < x_end:
            slots.append((x, y, sw, sh))
            x += sw + gap

    return slots
