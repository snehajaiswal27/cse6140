def parse_data(filename):
    ids, coordinates = [], []

    with open(filename) as file:
        lines = file.readlines()

    j = 0
    for i, l in enumerate(lines):
        if l.strip() == "NODE_COORD_SECTION":
            j = i + 1
            break

    for l in lines[j:]:
        if l.strip() == "EOF":
            break
        if l.strip():
            id, x_coord, y_coord = l.split()
            ids.append(int(id))
            coordinates.append((float(x_coord), float(y_coord)))

    return ids, coordinates