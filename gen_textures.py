import os, random, struct, zlib
NS = "solava_ancient_worlds"
ROOT = os.path.join("src", "main", "resources", "assets", NS)
SIZE = 16
def save(path, c, w=SIZE, h=SIZE):
    rows = bytearray()
    for y in range(h):
        rows.append(0)
        for x in range(w):
            r, g, b, a = c[y][x]
            rows.extend((r, g, b, a))
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b"")
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "wb").write(png)
def canvas(size=SIZE):
    return [[(0, 0, 0, 0) for _ in range(size)] for _ in range(size)]
def put(c, x, y, col):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        c[y][x] = col
def rng(seed):
    return random.Random(seed)
def bg_stone(c, seed):
    g = rng(seed)
    for y in range(SIZE):
        for x in range(SIZE):
            v = 118 + int((g.random() - 0.5) * 36)
            put(c, x, y, (v, v, v, 255))
def bg_nether(c, seed):
    g = rng(seed)
    for y in range(SIZE):
        for x in range(SIZE):
            v = g.random()
            put(c, x, y, (int(88 + v * 48), int(34 + v * 30), int(34 + v * 30), 255))
def spots(c, seed, light, mid, dark):
    clusters = [
        (3, 3, [(0,0),(1,0),(0,1),(1,1),(2,1)]),
        (11, 2, [(0,0),(1,0),(0,1),(1,1)]),
        (2, 10, [(0,0),(1,0),(0,1),(1,1)]),
        (8, 8, [(0,0),(1,0),(0,1),(1,1),(1,2)]),
        (12, 11, [(0,0),(0,1),(1,0)]),
        (6, 12, [(0,0),(1,0)])
    ]
    g = rng(seed)
    for (cx, cy, cells) in clusters:
        for i, (dx, dy) in enumerate(cells):
            if i == 0:
                col = light
            elif i % 2 == 1:
                col = mid
            else:
                col = dark
            if g.random() < 0.9:
                put(c, cx + dx, cy + dy, col)
def gen_ore_block(name, seed, light, mid, dark, nether=False):
    c = canvas()
    if nether:
        bg_nether(c, seed)
    else:
        bg_stone(c, seed)
    spots(c, seed + 7, light, mid, dark)
    save("block/" + name + ".png", c)
def item_shard(c):
    bands = [(2, 7, 9), (3, 6, 9), (4, 6, 10), (5, 5, 10), (6, 5, 10), (7, 5, 9), (8, 6, 9), (9, 6, 8), (10, 7, 8)]
    for y, lo, hi in bands:
        for x in range(lo, hi + 1):
            v = 132 + ((x * 7 + y * 13) % 3) * 20
            put(c, x, y, (v, v, int(v + 6), 255))
    put(c, 8, 5, (255, 214, 90, 255))
    put(c, 7, 7, (206, 160, 45, 255))
    put(c, 9, 8, (255, 214, 90, 255))
def item_crystal(c):
    light, mid, dark = (185, 240, 255, 255), (95, 185, 240, 255), (45, 115, 190, 255)
    for y in range(3, 14):
        for x in range(3, 14):
            d = abs(x - 8) + abs(y - 8)
            if d <= 4:
                if d == 4:
                    col = dark
                elif x < 8 and y < 8:
                    col = light
                elif x > 7 and y > 7 and d >= 3:
                    col = dark
                else:
                    col = mid
                put(c, x, y, col)
def item_ingot(c):
    light, mid, dark = (190, 250, 235, 255), (110, 200, 170, 255), (40, 120, 100, 255)
    bands = [(6, 4, 13), (7, 3, 13), (8, 2, 12), (9, 2, 11), (10, 3, 10)]
    for y, lo, hi in bands:
        for x in range(lo, hi + 1):
            col = mid
            if y == 6 and x > 4:
                col = light
            if y == 10:
                col = dark
            put(c, x, y, col)
def item_amulet(c):
    gold_l, gold_m, gold_d = (250, 220, 110, 255), (205, 165, 60, 255), (135, 95, 25, 255)
    for x, y in [(6,1),(7,1),(8,1),(9,1),(5,2),(10,2),(4,3),(11,3),(4,4),(11,4)]: put(c, x, y, gold_m)
    for y in range(5, 14):
        for x in range(3, 13):
            d2 = (x - 8) * (x - 8) + (y - 9) * (y - 9)
            if d2 <= 20:
                if d2 >= 12:
                    col = gold_m
                    if y >= 12 or x >= 10:
                        col = gold_d
                    if y <= 6 or x <= 4:
                        col = gold_l
                elif d2 >= 6:
                    col = (120, 85, 40, 255)
                else:
                    col = (215, 150, 60, 255)
                put(c, x, y, col)
    put(c, 6, 7, (255, 225, 140, 255))
def item_sword(c):
    b_l, b_m, b_d = (200, 245, 255, 255), (105, 195, 245, 255), (50, 125, 195, 255)
    for i in range(8):
        x = 11 - i
        y = 2 + i
        put(c, x, y, b_m)
        put(c, x + 1, y, b_l)
    put(c, 13, 1, b_l)
    put(c, 12, 1, b_m)
    for x, y in [(4,8),(3,9),(6,10),(5,11)]: put(c, x, y, (215, 220, 225, 255))
    for x, y in [(5,9),(4,10),(3,11),(2,12)]: put(c, x, y, (70, 50, 35, 255))
def item_pickaxe(c):
    h_l, h_m, h_d = (150, 240, 215, 255), (60, 175, 150, 255), (25, 95, 90, 255)
    head = [(1,4),(2,3),(3,2),(4,2),(5,2),(6,2),(7,2),(8,2),(9,2),(10,2),(11,3),(12,4),(1,5),(1,6),(12,5),(12,6)]
    for x, y in head:
        put(c, x, y, h_m if (x + y) % 2 == 0 else h_l)
    for x, y in [(1,4),(2,3),(12,4),(1,6),(12,6)]: put(c, x, y, h_d)
    for i in range(9):
        put(c, 3 + i, 5 + i, (95, 62, 38, 255) if i % 2 == 0 else (70, 45, 28, 255))
def gen_items():
    shard = canvas(); item_shard(shard); save("item/ancient_shard.png", shard)
    crys = canvas(); item_crystal(crys); save("item/purified_crystal.png", crys)
    ing = canvas(); item_ingot(ing); save("item/mythril_ingot.png", ing)
    amu = canvas(); item_amulet(amu); save("item/ancient_amulet.png", amu)
    sw = canvas(); item_sword(sw); save("item/crystal_sword.png", sw)
    pk = canvas(); item_pickaxe(pk); save("item/mythril_pickaxe.png", pk)
def gen_icon():
    S = 32
    c = [[(24, 22, 40, 255) for _ in range(S)] for _ in range(S)]
    g = rng(99)
    for y in range(S):
        for x in range(S):
            v = g.random()
            base = c[y][x]
            c[y][x] = (int(base[0] + v * 10), int(base[1] + v * 8), int(base[2] + v * 18), 255)
    for y in range(S):
        for x in range(S):
            d = abs(x - 16) + abs(y - 16)
            if d <= 10:
                if d >= 10:
                    col = (140, 95, 25, 255)
                elif x < 16 and y < 16:
                    col = (255, 214, 90, 255)
                elif x > 15 and y > 15:
                    col = (140, 95, 25, 255)
                else:
                    col = (206, 160, 45, 255)
                c[y][x] = col
    rows = bytearray()
    for y in range(S):
        rows.append(0)
        for x in range(S):
            r, gg, b, a = c[y][x]
            rows.extend((r, gg, b, a))
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", S, S, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b"")
    open(os.path.join(ROOT, "icon.png"), "wb").write(png)
gen_ore_block("ancient_ore", 11, (255, 214, 90, 255), (206, 160, 45, 255), (140, 95, 25, 255))
gen_ore_block("crystal_ore", 22, (170, 235, 255, 255), (90, 180, 235, 255), (40, 110, 180, 255))
gen_ore_block("mythril_ore", 33, (150, 240, 215, 255), (60, 175, 150, 255), (25, 95, 90, 255), nether=True)
gen_items()
gen_icon()
print("TEXTURES_OK")
