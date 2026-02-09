def normalize_slots(slots):
    """
    Accepts slots in either:
    1) dict format: {id, x, y, w, h}
    2) list format: [x, y, w, h]

    Returns normalized list of dicts with IDs
    """
    normalized = []
    for i, s in enumerate(slots):
        if isinstance(s, dict):
            normalized.append(s)
        else:
            normalized.append({
                "id": i + 1,
                "x": s[0],
                "y": s[1],
                "w": s[2],
                "h": s[3]
            })
    return normalized


def overlap_area(slot, vehicle):
    sx, sy, sw, sh = slot["x"], slot["y"], slot["w"], slot["h"]
    vx1, vy1, vx2, vy2 = vehicle

    sx2, sy2 = sx + sw, sy + sh

    ix1 = max(sx, vx1)
    iy1 = max(sy, vy1)
    ix2 = min(sx2, vx2)
    iy2 = min(sy2, vy2)

    if ix2 <= ix1 or iy2 <= iy1:
        return 0

    return (ix2 - ix1) * (iy2 - iy1)


def check_slot_occupancy(slots, vehicles, threshold=0.15):
    slots = normalize_slots(slots)

    status = {s["id"]: False for s in slots}

    for v in vehicles:
        best_slot = None
        best_overlap = 0

        for s in slots:
            ov = overlap_area(s, v)
            if ov > best_overlap:
                best_overlap = ov
                best_slot = s

        if best_slot:
            slot_area = best_slot["w"] * best_slot["h"]
            if slot_area > 0 and best_overlap / slot_area > threshold:
                status[best_slot["id"]] = True

    return status
