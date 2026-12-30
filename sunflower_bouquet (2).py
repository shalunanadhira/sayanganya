from __future__ import annotations

import base64
import io
import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
BACKGROUND = (0, 0, 0)
SEED = 11
VIEW_WIDTH = 1.0

FRAME_WIDTH = 600.0
CAMERA_CENTER = (314.0, 500.0)
DENSITY = 1.35

CHAR_SIZE = 6.75
LINE_HEIGHT = 0.90
BOLD = True
CELL_SAMPLES = (3, 5)
CELL_FILL = 0.62
BRIGHTNESS = 1.25
VIVID = 1.18
SHARPNESS = 0.80
GLOW_TINT = 0.25
EDGE_CONTRAST, EDGE_SHARE = 0.07, 0.26
EDGE_FILL = 0.35
EDGE_LIGHT = 1.12
DARKEST_LETTER = 0.030
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"
HUD_SIZE, HUD_MARGIN = 26, 56
USERNAME = "diamondart.dev"
HUD_COLOR = (225, 225, 230)
HUD_DIM = (140, 124, 96)

# Ucapan dengan gaya tulisan tangan (baris, geser x, kemiringan dalam derajat)
MESSAGE = (
    ("everything just feels a little lighter", -14, 1.6),
    ("and happier whenever you’re around!", 18, 0.9),
    ("thank you for being such a lovely person", -6, 1.4),
    ("Kania sayanggg", 190, 3.2),
)
MESSAGE_TOP, MESSAGE_GAP, MESSAGE_SIZE = 1610, 56, 58
MESSAGE_COLOR, NAME_COLOR = (240, 228, 204), (255, 200, 80)

FLOWERS = (
    ((300, 330, 60), (-0.06, -0.22, 0.97), 98, 1.00),
    ((248, 178, -20), (-0.18, -0.62, 0.76), 86, 0.96),
    ((422, 196, -34), (0.40, -0.52, 0.75), 76, 0.86),
    ((474, 322, 6), (0.60, -0.20, 0.77), 78, 0.84),
    ((136, 288, 2), (-0.60, -0.34, 0.72), 76, 0.95),
    ((182, 414, 40), (-0.42, -0.06, 0.90), 66, 1.00),
    ((428, 432, 30), (0.44, 0.02, 0.90), 66, 0.84),
    ((118, 168, -56), (-0.46, -0.64, 0.61), 60, 0.80),
    ((342, 92, -62), (0.08, -0.80, 0.59), 62, 0.80),
)
STEM_RADIUS = 5.0
STEM_ROOT = (0.16, 0.30)

PETAL_ROWS = ((21, 1.00, 4.0, 0.0), (21, 0.90, 15.0, 4.0))
PETAL_WIDTH, PETAL_WIDEST, PETAL_POINT = 0.105, 0.36, 0.9
PETAL_CURL, PETAL_TWIST, PETAL_STRAY = -14.0, 0.30, 0.18
PETAL_CUP, PETAL_VEIN = 0.20, 0.07
DISC_SHARE = 0.40
DISC_DOME = 0.07
FLORETS = 420
GOLDEN = math.pi * (3 - math.sqrt(5))
GRID = (15, 11)

TIE = (150.0, 745.0, 0.0)
MOUTH = (305.0, 285.0, -10.0)
CONE_RADIUS, CONE_FLARE, CONE_DEPTH = (19.0, 232.0), 1.10, 0.58
CONE_LIP = 0.30
TAIL_REACH, TAIL_RADIUS = 0.20, 34.0
PAPER_REACH = 1.50
FRONT_TOP = (0.42, 0.95)
BACK_TOP, CORNER = 1.22, (5.25, 0.12, 0.45)
CUFF = 0.07
PLEATS, PLEAT_DEPTH, PLEAT_REACH = 11, 0.10, 0.22
CRINKLE, TEAR = 0.022, 0.010
PAGE_RADIUS = 210.0
FRONT_SLANT, BACK_SLANT = 0.20, -0.12
COLUMN_WIDTH, GUTTER, LINE_SPACING, WORD_LENGTH, BLOCK_HEIGHT = 70.0, 6.0, 7.5, 17.0, 60.0
INK_DARK = 0.62

TWINE_SPAN, TWINE_TURNS, TWINE_RADIUS = (0.0, 0.07), 3.0, 1.6
TWINE_TWIST = 0.28
BOW_RINGS = (((-2, 0, 4), (-26, -16, 10), (-40, 2, 10), (-22, 12, 8), (-2, 2, 4)),
             ((2, 0, 4), (24, -18, 10), (40, -4, 10), (24, 10, 8), (2, 2, 4)))
BOW_TAILS = (((0, 2, 4), (18, 40, 10), (40, 92, 6), (62, 150, 2)),
             ((0, 2, 4), (8, 46, 8), (20, 104, 4), (30, 134, 0)),
             ((0, 2, 4), (-8, 40, 8), (-6, 84, 6), (4, 118, 2)),
             ((0, 2, 4), (30, 30, 8), (64, 70, 4), (96, 118, 0)))

LEAVES = (
    ((232, 318, -26), (166, 236, -40), 20, 8),
    ((372, 300, -28), (440, 252, -42), 20, -8),
    ((212, 236, -48), (170, 96, -66), 20, 8),
    ((386, 168, -62), (500, 84, -80), 22, -8),
)
SPRIGS = (
    ((190, 236, -64), (56, 104, -72), 18, 5),
    ((300, 186, -72), (286, 34, -80), -14, 4),
    ((408, 206, -72), (548, 120, -82), 16, 5),
    ((482, 300, -44), (578, 248, -52), -10, 3),
    ((132, 324, -34), (36, 232, -42), 10, 3),
)
FILLER_SIZE = (7.0, 10.0)

LIGHT = (-0.72, -0.52, 0.46)
KEY_LIGHT, DIFFUSE_WRAP = 1.34, 0.12
KEY_COLOR = (255, 236, 205)
FILL_DIRECTION, FILL_LIGHT, FILL_COLOR = (0.75, 0.15, 0.62), 0.16, (150, 170, 220)
AMBIENT, AMBIENT_COLOR = 0.10, (255, 214, 170)
THIN_LIGHT = 0.30
SHADOW_STEPS = (3, 6, 10, 15, 21, 28, 37, 48, 62, 78)
SHADOW_BIAS, SHADOW_SOFT, SHADOW_THICK = 1.2, 5.0, 70.0
SHADOW_LIGHT = 0.22
NOOK_RADIUS, NOOK_DEPTH, NOOK_DARK = 7.0, 34.0, 0.70
POOL_CENTER, POOL_REACH = (250.0, 380.0), (330.0, 470.0)

PETAL_BASE, PETAL_COLOR, PETAL_TIP = (226, 118, 10), (255, 184, 22), (255, 210, 74)
DISC_HEART, DISC_MIDDLE, DISC_RIM = (96, 72, 18), (72, 36, 12), (196, 116, 24)
DISC_DARK = (26, 13, 5)
STEM_COLOR, LEAF_COLOR, BRACT_COLOR = (78, 108, 34), (58, 88, 26), (62, 88, 26)
PAPER_COLOR = (236, 218, 184)
FILLER_COLOR, FILLER_HEART = (246, 236, 226), (214, 140, 150)
TWINE_COLOR = (222, 202, 160)

# Çiçek başları, dal uçları ve kurdele kuyrukları hafifçe sola eğik durur (x, y kayması).
FLOWER_BENDS = ((-2.49, -0.69), (-4.74, -1.34), (-4.14, -1.26), (-5.29, -1.25), (-5.48, -1.04),
                (-2.60, -0.74), (-5.45, -1.10), (-5.31, -1.24), (-3.91, -1.21))
SPRIG_BENDS = ((-3.12, -0.96), (-1.42, -0.28), (-3.38, -1.02), (-0.02, 0.53), (-2.57, -0.79))
TAIL_BENDS = ((0.17, 1.39), (-2.36, -0.12), (3.08, 2.33), (3.06, 2.35))
# Kâğıt külahın kıpırdamayan noktaları: (külah boyunca konum, çevre açısı).
CONE_ANCHORS = ((0.0, 1.57), (0.3, 1.57), (0.55, 0.4), (0.55, 2.7), (0.55, 1.57), (0.85, 0.2), (0.85, 3.0), (-0.15, 1.57))
BEND_REACH = 78.0
MOTES = 90
MOTE_LIGHT, MOTE_SIZE, MOTE_LIFT = 0.55, (0.9, 1.9), (60.0, 190.0)
MOTE_COLOR = (255, 196, 96)
SPECK_SCATTER = 0.7273  # zerre ve yıldızların rastgele dağılımını belirleyen sabit
# Havada asılı yapraklar: (merkez x, y), (eğim açıları), boy, öndeyse True.
DRIFTERS = (
    ((318.9, 474.6), (5.206, 5.599, 5.473), 33.70, False),
    ((325.7, 536.0), (2.745, 4.690, 5.520), 31.70, False),
    ((88.2, 634.2), (0.296, 5.473, 3.677), 48.84, True),
    ((53.8, 942.5), (1.687, 2.355, 0.131), 43.22, False),
    ((491.2, 94.1), (2.915, 2.144, 2.798), 36.14, False),
    ((379.2, 191.5), (3.124, 2.960, 1.337), 30.68, False),
    ((433.4, -8.2), (3.271, 6.008, 0.025), 53.72, True),
    ((611.5, 95.6), (2.752, 4.835, 4.395), 55.58, True),
    ((93.5, 571.4), (4.459, 4.281, 0.156), 36.55, False),
    ((512.3, 305.8), (1.702, 3.448, 1.206), 57.07, True),
    ((378.1, 346.0), (6.057, 1.071, 2.273), 53.78, True),
)
DRIFT_LONGEST, DRIFT_WIDTH = 52.0, 0.16
DRIFT_LIGHT = 1.0
SPARKLES = 60
SPARKLE_REACH = (12.0, 32.0)
SPARKLE_WIDTH = 1.0
SPARKLE_LIGHT = 3.0
SPARKLE_SHARPNESS = 7.0
SPARKLE_COLOR = (255, 238, 204)

SMOKE_LIGHT, SMOKE_REACH, SMOKE_LINES = 0.70, 0.16, (2, 6)
SMOKE_AMBER, SMOKE_GREY = (136, 96, 46), (112, 104, 96)
SMOKE_TURN = 4.5696  # sis desenlerinin dönüş açısı (radyan)
HALO_LIGHT, HALO_COLOR = 0.05, (140, 96, 40)

BLOOM_SCALE = 4
BLOOM_RADII = (2, 6, 18)
BLOOM_GAINS = (0.18, 0.14, 0.10)
BLOOM_THRESHOLD = 0.42
BLOOM_CEILING = 1.0
BLOOM_TINT = (1.0, 0.82, 0.56)

NONE_M, PETAL_M, DISC_M, PAPER_M, STEM_M, LEAF_M, FILLER_M, TWINE_M, MOTE_M, SPARK_M, SMOKE_M = range(11)
WORDS = {
    PETAL_M: "sunflower",
    DISC_M: "fibonacci",
    PAPER_M: "dailynewsmorningedition",
    STEM_M: "stem",
    LEAF_M: "leaf",
    FILLER_M: "waxflower",
    TWINE_M: "twine",
    MOTE_M: "\u00b7*",
    SPARK_M: "*+\u00b7",
    SMOKE_M: "mist",
}
EDGE_CHARS = "/\\|_-=()[]<>^v~'`\",.:;+*LJTYV7rjilcoxzbdpq"
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
NORMAL, ALBEDO = slice(0, 3), slice(3, 6)
GLOSS, DEPTH, NOOK, THIN = 6, 7, 8, 9
CHANNELS = 10
FAR = -200.0
TAU = 2 * math.pi


def tone(color) -> np.ndarray:
    return np.array(color, np.float32) / 255.0


def smoothstep(low, high, value):
    t = np.clip((value - low) / (high - low), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mix(first, second, amount) -> np.ndarray:
    return first + (second - first) * np.asarray(amount, np.float32)[..., None]


def unit(vector) -> np.ndarray:
    vector = np.asarray(vector, np.float32)
    return vector / np.maximum(np.linalg.norm(vector, axis=-1, keepdims=True), 1e-6)


def value_noise(x, y, seed: int) -> np.ndarray:
    table = np.random.default_rng(seed).random((64, 64)).astype(np.float32)
    column, row = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - column, y - row
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    corner = lambda i, j: table[(row + j) % 64, (column + i) % 64]
    return (corner(0, 0) * (1 - fx) + corner(1, 0) * fx) * (1 - fy) + (corner(0, 1) * (1 - fx) + corner(1, 1) * fx) * fy


def fbm(x, y, octaves: int, seed: int) -> np.ndarray:
    total = sum(value_noise(x * 2 ** i, y * 2 ** i, seed + i) * 0.5 ** i for i in range(octaves))
    return total / sum(0.5 ** i for i in range(octaves))


def hashed(first, second) -> np.ndarray:
    return (np.sin(np.asarray(first, np.float64) * 12.9898 + np.asarray(second, np.float64) * 78.233) * 43758.5453) % 1.0


def spline(points, t: np.ndarray) -> np.ndarray:
    points = np.asarray(points, np.float32)
    padded = np.concatenate([2 * points[:1] - points[1:2], points, 2 * points[-1:] - points[-2:-1]])
    place = np.clip(t, 0.0, 1.0) * (len(points) - 1)
    index = np.minimum(place.astype(np.int64), len(points) - 2)
    f = (place - index).astype(np.float32).reshape(-1, *[1] * (points.ndim - 1))
    a, b, c, d = (padded[index + k] for k in range(4))
    return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def box_blur(image: np.ndarray, radius: int, axis: int) -> np.ndarray:
    pad = [(0, 0)] * image.ndim
    pad[axis] = (radius + 1, radius)
    total = np.cumsum(np.pad(image, pad), axis=axis, dtype=np.float32)
    size, width = image.shape[axis], 2 * radius + 1
    high = np.take(total, np.arange(width, width + size), axis=axis)
    return ((high - np.take(total, np.arange(size), axis=axis)) / width).astype(np.float32)


def soft_blur(image: np.ndarray, radius: int) -> np.ndarray:
    for _ in range(3):
        image = box_blur(box_blur(image, radius, 0), radius, 1)
    return image


def surface_normals(place: np.ndarray) -> np.ndarray:
    down, across = np.gradient(place, axis=-3), np.gradient(place, axis=-2)
    normal = np.cross(down, across)
    normal[..., -1, :, :] = normal[..., -2, :, :]
    normal = unit(normal)
    return normal * np.where(normal[..., 2:] < 0, -1, 1)


def turning(angles: np.ndarray) -> np.ndarray:
    (cx, cy, cz), (sx, sy, sz) = np.cos(angles).T, np.sin(angles).T
    zero, one = np.zeros_like(cx), np.ones_like(cx)
    tilt = np.stack([one, zero, zero, zero, cx, -sx, zero, sx, cx], -1).reshape(-1, 3, 3)
    roll = np.stack([cy, zero, sy, zero, one, zero, -sy, zero, cy], -1).reshape(-1, 3, 3)
    spin = np.stack([cz, -sz, zero, sz, cz, zero, zero, zero, one], -1).reshape(-1, 3, 3)
    return (tilt @ roll @ spin).astype(np.float32)


def stretch(count: int, fine: int) -> np.ndarray:
    place = np.linspace(0, count - 1, fine)
    low = np.minimum(place.astype(np.int64), count - 2)
    table = np.zeros((fine, count), np.float32)
    table[np.arange(fine), low] = 1 - (place - low)
    table[np.arange(fine), low + 1] = place - low
    return table


def facing_basis(axis) -> np.ndarray:
    axis = unit(axis)
    side = unit(np.cross(np.array([0.0, 1.0, 0.02], np.float32), axis))
    return np.stack([side, np.cross(axis, side), axis]).astype(np.float32)


def newsprint(across: np.ndarray, down: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    column = np.floor(across / COLUMN_WIDTH)
    inside = across - column * COLUMN_WIDTH
    kind = hashed(column, np.floor(down / BLOCK_HEIGHT))
    line = np.floor(down / LINE_SPACING)
    row = down / LINE_SPACING - line
    start = inside + 40 * hashed(line, column)
    word = np.floor(start / WORD_LENGTH)
    letters = (np.abs(row - 0.5) < 0.24) & (hashed(word + 7 * column, line) > 0.18) & (start % WORD_LENGTH < 0.8 * WORD_LENGTH)
    title_row = down / (2.4 * LINE_SPACING)
    title = (np.abs(title_row - np.floor(title_row) - 0.5) < 0.33) & (hashed(word, np.floor(title_row)) > 0.12)
    photo = np.clip(0.40 + 0.35 * np.sin(across * 0.07 + down * 0.05 + 6 * kind) + 0.2 * np.sin(1.3 * across) * np.sin(1.3 * down), 0, 1)
    ink = np.where(kind > 0.85, 0.95 * title, np.where(kind > 0.76, photo, 0.62 * letters)) * (inside > GUTTER)
    return ink.astype(np.float32), (inside / COLUMN_WIDTH).astype(np.float32)


def mist_light(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    u, w = x / FRAME_WIDTH + 3, y / FRAME_WIDTH + 3
    first, second = fbm(u * 1.6, w * 1.6, 4, 21), fbm(u * 1.6 + 5.2, w * 1.6 + 1.3, 4, 23)
    wide = fbm(u * 1.5 + 1.4 * first, w * 1.1 + 1.2 * second, 4, 25)
    thin = fbm(u * 2.2 + 1.6 * second, w * 1.2 - 0.8 * first + 2, 4, 29)
    along, across = fbm(u * 2, w * 2, 3, 31) - 0.5, fbm(u * 2 + 3.3, w * 2, 3, 37) - 0.5
    aura = np.zeros(x.shape, np.float32)
    for (left, top, _), _, size, _ in FLOWERS:
        far = np.maximum(np.hypot(x - left, y - top) - 0.9 * size, 0)
        aura += np.exp(-far ** 2 / (2 * (SMOKE_REACH * FRAME_WIDTH) ** 2))
    aura = np.clip(aura, 0, 1.25)
    color = mix(tone(SMOKE_AMBER), tone(SMOKE_GREY), smoothstep(0.38, 0.62, fbm(u * 1.8 + 9, w * 1.8, 3, 43)))
    c, s = math.cos(SMOKE_TURN), math.sin(SMOKE_TURN)
    veil = 0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[0] * wide + 1.6 * (along * c + across * s) - SMOKE_TURN)
    wisp = (0.5 + 0.5 * np.cos(TAU * SMOKE_LINES[1] * thin + 1.4 * (across * c - along * s) - 2 * SMOKE_TURN)) ** 5
    strength = SMOKE_LIGHT * aura ** 1.6 * (0.12 + 0.55 * veil ** 2 + 0.40 * wisp * veil)
    halo = HALO_LIGHT * aura[..., None] ** 2 * tone(HALO_COLOR)
    return (color * strength[..., None] + halo).astype(np.float32)


class Cloud:
    def __init__(self):
        self.places, self.traits, self.kinds = [], [], []

    def add(self, place, normal, color, kind: int, gloss=0.0, nook=1.0, thin=0.0) -> None:
        shape = place.shape[:-1]
        traits = np.empty((*shape, CHANNELS), np.float32)
        traits[..., NORMAL], traits[..., ALBEDO] = normal, color
        for channel, value in ((GLOSS, gloss), (DEPTH, place[..., 2]), (NOOK, nook), (THIN, thin)):
            traits[..., channel] = value
        self.places.append(place.reshape(-1, 3))
        self.traits.append(traits.reshape(-1, CHANNELS))
        self.kinds.append(np.full(math.prod(shape), kind, np.uint8))

    def flatten(self, scene: Scene) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        place, traits, kinds = (np.concatenate(part) for part in (self.places, self.traits, self.kinds))
        spot = np.floor(place[:, :2] * scene.k + scene.shift).astype(np.int64)
        inside = np.flatnonzero((spot >= 0).all(axis=1) & (spot[:, 0] < scene.width) & (spot[:, 1] < scene.height))
        depth = ((place[inside, 2] + 400) * 60).clip(0, 65535).astype(np.uint16)
        order = inside[np.argsort(depth, kind="stable")]
        pixel = spot[order, 1] * scene.width + spot[order, 0]
        scene.owner[pixel] = order
        pixel = pixel[scene.owner[pixel] == order]
        owner = scene.owner[pixel]
        return pixel, traits[owner], kinds[owner]


class Sunflower:
    def __init__(self, size: float, light: float, rng: np.random.Generator, density: float):
        self.size, self.light = size, light
        rows = []
        for count, length, rise, lift in PETAL_ROWS:
            turn = (np.arange(count) + rng.uniform(-PETAL_STRAY, PETAL_STRAY, count)) / count * TAU + rng.uniform(0, TAU)
            rows.append(np.stack([turn, length * rng.uniform(0.88, 1.06, count), rise + rng.normal(0, 6.0, count),
                                  np.full(count, lift), rng.uniform(0.84, 1.16, count), PETAL_CURL + rng.normal(0, 12, count),
                                  rng.uniform(-0.12, 0.12, count), rng.uniform(0, TAU, count),
                                  rng.uniform(-PETAL_TWIST, PETAL_TWIST, count)], -1))
        self.petals = np.concatenate(rows).astype(np.float32)
        longest, widest = size * (1 - DISC_SHARE * 0.9), 2.0 * size * PETAL_WIDTH * 1.16
        fine = (math.ceil(longest * density * 1.05) + 4, math.ceil(widest * density) + 4)
        self.down, self.across = (stretch(count, steps) for count, steps in zip(GRID, fine))
        self._paint(fine, rng)
        self._seed_disc(rng, density)

    def _paint(self, fine, rng: np.random.Generator) -> None:
        count = len(self.petals)
        knots = rng.uniform(-1, 1, (count, 2, 10)).astype(np.float32)
        veins = knots @ stretch(10, fine[1]).T
        u = np.linspace(0, 1, fine[0], dtype=np.float32)[None, :, None]
        v = np.linspace(-1, 1, fine[1], dtype=np.float32)[None, None]
        grain = veins[:, :1] * (1 - u) + veins[:, 1:] * u
        streak = 1 - PETAL_VEIN * (0.5 + 0.5 * np.cos(9 * math.pi * v + 1.5 * grain))
        shade = (1 + 0.12 * grain) * streak * rng.uniform(0.90, 1.05, (count, 1, 1)).astype(np.float32)
        color = mix(tone(PETAL_BASE), tone(PETAL_COLOR), np.broadcast_to(smoothstep(0.0, 0.32, u), shade.shape))
        color = mix(color, tone(PETAL_TIP), np.broadcast_to(smoothstep(0.55, 1.0, u), shade.shape))
        self.petal_color = color * shade[..., None]
        self.petal_nook = np.broadcast_to(0.45 + 0.55 * smoothstep(0.0, 0.38, u), shade.shape)

    def _seed_disc(self, rng: np.random.Generator, density: float) -> None:
        index = np.arange(FLORETS)
        share = np.sqrt((index + 0.5) / FLORETS).astype(np.float32)
        turn = index * GOLDEN + rng.uniform(0, TAU)
        disc = DISC_SHARE * self.size
        self.floret = np.stack([share * np.cos(turn), share * np.sin(turn)], -1) * disc
        self.floret_rise = DISC_DOME * self.size * (1 - share ** 2) - 0.06 * disc * np.exp(-(share / 0.22) ** 2)
        ring = mix(tone(DISC_HEART), tone(DISC_MIDDLE), smoothstep(0.10, 0.40, share))
        self.floret_color = mix(ring, tone(DISC_RIM), smoothstep(0.70, 0.98, share)) * rng.uniform(0.62, 1.15, (FLORETS, 1))
        radius = 1.12 * disc / math.sqrt(FLORETS)
        side = np.linspace(-1, 1, math.ceil(2 * radius * density) + 2, dtype=np.float32)
        x, y = (axis.ravel() for axis in np.meshgrid(side, side))
        inside = x ** 2 + y ** 2 <= 1
        self.bead = np.stack([x, y, np.sqrt(np.clip(1 - x ** 2 - y ** 2, 0, 1))], -1)[inside]
        self.bead_radius = radius
        reach = np.linspace(0, 1, math.ceil(disc * density) + 2, dtype=np.float32)
        angle = np.linspace(0, TAU, math.ceil(TAU * disc * density) + 4, dtype=np.float32)
        self.dome = np.stack([reach[:, None] * np.cos(angle), reach[:, None] * np.sin(angle)], -1) * disc
        self.dome_reach = np.broadcast_to(reach[:, None], self.dome.shape[:2])
        self.dome_rise = DISC_DOME * self.size * (1 - self.dome_reach ** 2)

    def build(self, cloud: Cloud, place, axis) -> None:
        basis = facing_basis(axis)
        place = np.asarray(place, np.float32)
        self._add_petals(cloud, basis, place)
        self._add_disc(cloud, basis, place)
        self._add_cup(cloud, basis, place)

    def _add_petals(self, cloud: Cloud, basis: np.ndarray, place: np.ndarray) -> None:
        turn, length, rise, lift, wide, curl, skew, ripple, twist = (column[:, None] for column in self.petals.T)
        s = np.linspace(0, 1, GRID[0], dtype=np.float32)
        u, v = (1 - (1 - s) ** 1.4)[None], np.linspace(-1, 1, GRID[1], dtype=np.float32)
        bend = np.radians(rise + curl * u ** 1.4)
        step = np.diff(u, axis=1, prepend=0)
        reach = self.size * (1 - 0.9 * DISC_SHARE) * length
        out = self.size * DISC_SHARE * (0.97 - 0.025 * lift) + reach * np.cumsum(np.cos(bend) * step, axis=1)
        up = 0.4 * lift - 2 + reach * np.cumsum(np.sin(bend) * step, axis=1)
        taper = np.clip((1 - u) / (1 - PETAL_WIDEST), 0, 1) ** PETAL_POINT
        half = self.size * PETAL_WIDTH * wide * (0.40 + 0.60 * smoothstep(0, PETAL_WIDEST, u)) * taper
        relief = half[..., None] * PETAL_CUP * v ** 2 * (0.5 + u[..., None])
        relief = relief + (twist * u * half)[..., None] * v + 1.2 * np.sin(5 * u + ripple)[..., None] * v * u[..., None]
        shift = half[..., None] * v + (skew * reach * u ** 2)[..., None]
        radial = out[..., None] - np.sin(bend)[..., None] * relief
        height = up[..., None] + np.cos(bend)[..., None] * relief
        c, s = np.cos(turn)[..., None], np.sin(turn)[..., None]
        local = np.stack([radial * c - shift * s, radial * s + shift * c, height], -1)
        spot = (local @ basis + place).astype(np.float32)
        coarse = np.concatenate([spot, surface_normals(spot)], -1).transpose(0, 3, 1, 2)
        fine = np.matmul(np.matmul(self.down, coarse), self.across.T).transpose(0, 2, 3, 1)
        cloud.add(fine[..., :3], fine[..., 3:], self.petal_color * self.light, PETAL_M, gloss=0.14, nook=self.petal_nook, thin=1.0)

    def _add_disc(self, cloud: Cloud, basis: np.ndarray, place: np.ndarray) -> None:
        tilt = 2 * DISC_DOME / DISC_SHARE ** 2 / self.size
        flat = self.dome.reshape(-1, 2)
        dome = np.concatenate([flat, self.dome_rise.reshape(-1, 1)], -1)
        normal = unit(np.concatenate([flat * tilt, np.ones((len(dome), 1), np.float32)], -1) @ basis)
        cloud.add(dome @ basis + place, normal, tone(DISC_DARK) * self.light, DISC_M)
        center = np.concatenate([self.floret, self.floret_rise[:, None]], -1)[:, None]
        bead = self.bead[None] * self.bead_radius
        lean = np.concatenate([self.floret * tilt, np.zeros((FLORETS, 1), np.float32)], -1)[:, None]
        normal = unit((self.bead[None] + 0.8 * lean) @ basis)
        shade = (0.35 + 0.65 * self.bead[:, 2])[None, :, None]
        cloud.add((center + bead) @ basis + place, normal, self.floret_color[:, None] * shade * self.light, DISC_M, gloss=0.10)

    def _add_cup(self, cloud: Cloud, basis: np.ndarray, place: np.ndarray) -> None:
        flat = self.dome * 1.05
        share = self.dome_reach
        local = np.concatenate([flat, (-3 - 0.20 * self.size * np.sqrt(np.clip(1.05 - share ** 2, 0, 1)))[..., None]], -1)
        normal = unit(np.concatenate([flat / self.size * 3, -0.6 * np.ones_like(share)[..., None]], -1) @ basis)
        cloud.add(local @ basis + place, normal, tone(BRACT_COLOR) * self.light, LEAF_M)


def add_tube(cloud: Cloud, line: np.ndarray, radius: np.ndarray, color: np.ndarray, density: float, rng: np.random.Generator,
             kind: int = STEM_M, twist: float = 0.0) -> None:
    v = np.linspace(-1, 1, math.ceil(2 * float(radius.max()) * density) + 2, dtype=np.float32)
    along = unit(np.gradient(line, axis=0))
    side = unit(np.cross(along, np.array([0, 0, 1], np.float32)))
    front = np.cross(side, along)
    front = front * np.where(front[:, 2:] < 0, -1, 1)
    normal = side[:, None] * v[None, :, None] + front[:, None] * np.sqrt(1 - v ** 2)[None, :, None]
    shade = np.broadcast_to(1 + 0.16 * np.interp(v, np.linspace(-1, 1, 7), rng.uniform(-1, 1, 7)), (len(line), len(v)))
    if twist:
        run = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))])[:, None]
        shade = shade * (1 + twist * np.sin(1.3 * run / float(radius.mean()) + 2.6 * v[None]))
    cloud.add(line[:, None] + normal * radius[:, None, None], normal, color[:, None] * shade[..., None], kind, gloss=0.22)


class Scene:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.k = width / (FRAME_WIDTH * VIEW_WIDTH)
        self.shift = np.array([width / 2, height / 2], np.float32) - np.array(CAMERA_CENTER, np.float32) * self.k
        self.density = self.k * DENSITY
        self.owner = np.zeros(width * height, np.int64)
        tie = np.array(TIE, np.float32)
        span = np.array(MOUTH, np.float32) - tie
        self.cone_length = float(np.linalg.norm(span))
        self.cone_along = unit(span)
        self.cone_side = unit(np.array([-self.cone_along[1], self.cone_along[0], 0.0]))
        self.flowers = [Sunflower(size, light, np.random.default_rng((SEED, i)), self.density) for i, (_, _, size, light) in enumerate(FLOWERS)]
        rng = np.random.default_rng((SEED, 50))
        self.stems = [self._stem(np.array(place, np.float32) - 0.20 * size * unit(axis), unit(axis), rng)
                      for place, axis, size, _ in FLOWERS]
        self.light = unit(LIGHT)
        rows, columns = math.ceil(height / CELL_SAMPLES[1]), math.ceil(width / CELL_SAMPLES[0])
        x = ((np.arange(columns) + 0.5) * CELL_SAMPLES[0] - self.shift[0]) / self.k
        y = ((np.arange(rows) + 0.5) * CELL_SAMPLES[1] - self.shift[1]) / self.k
        self.mist = mist_light(*np.meshgrid(x.astype(np.float32), y.astype(np.float32)))
        self._build_paper()
        self._build_bend()
        self._build_specks(np.random.default_rng((SEED, 60)))
        self._build_drifters()

    def _cone_radius(self, a: np.ndarray) -> np.ndarray:
        body = CONE_RADIUS[0] + (CONE_RADIUS[1] - CONE_RADIUS[0]) * (np.clip(a, 0, 1) ** CONE_FLARE + CONE_LIP * np.maximum(a - 1, 0))
        tail = CONE_RADIUS[0] + (TAIL_RADIUS - CONE_RADIUS[0]) * np.clip(-a / TAIL_REACH, 0, 1) ** 1.6
        return np.where(a < 0, tail, body).astype(np.float32)

    def _cone(self, a, turn, radius) -> np.ndarray:
        a, turn, radius = np.broadcast_arrays(np.asarray(a, np.float32), np.asarray(turn, np.float32), np.asarray(radius, np.float32))
        center = np.array(TIE, np.float32) + self.cone_along * (a * self.cone_length)[..., None]
        ring = self.cone_side * (radius * np.cos(turn))[..., None]
        ring[..., 2] += radius * np.sin(turn) * CONE_DEPTH
        return (center + ring).astype(np.float32)

    def cone_point(self, a, turn, lift: float = 0.0) -> np.ndarray:
        return self._cone(a, turn, self._cone_radius(np.asarray(a, np.float32)) * (1 + 0.6 * PLEAT_DEPTH) + lift)

    def _top_edge(self, turn: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        front = FRONT_TOP[0] + (FRONT_TOP[1] - FRONT_TOP[0]) * ((1 - np.cos(turn)) / 2) ** 1.3 + 0.015 * np.sin(7 * turn)
        corner = (turn - CORNER[0] + math.pi) % TAU - math.pi
        back = BACK_TOP + 0.05 * np.sin(3 * turn + 1) + 0.03 * np.sin(7 * turn + 2) + CORNER[1] * np.exp(-(corner / CORNER[2]) ** 2)
        blend = smoothstep(-0.18, 0.18, np.sin(turn))
        tear = TEAR * (np.sin(31 * turn + 1.3) + 0.6 * np.sin(53 * turn))
        return back + (front - back) * blend + tear, blend

    def _build_paper(self) -> None:
        rng, grain = np.random.default_rng((SEED, 40)), np.random.default_rng((SEED, 41))
        rows = math.ceil((TAIL_REACH + PAPER_REACH) * self.cone_length * self.density * 0.95) + 4
        cols = math.ceil(TAU * CONE_RADIUS[1] * self.density * 0.8) + 4
        a = np.linspace(-TAIL_REACH, PAPER_REACH, rows, dtype=np.float32)[:, None]
        turn = np.linspace(0, TAU, cols, endpoint=False, dtype=np.float32)[None]
        gather = np.where(a < 0, 1.0, np.exp(-np.maximum(a, 0) / PLEAT_REACH))
        pleat = PLEAT_DEPTH * gather * np.cos(PLEATS * turn + 1.6 * np.sin(2 * turn + 1) + 5 * a)
        crinkle = sum(CRINKLE * rng.uniform(0.5, 1.0) * np.sin(f * turn + g * a + p)
                      for f, g, p in zip(rng.integers(3, 14, 6), rng.uniform(4, 16, 6), rng.uniform(0, TAU, 6)))
        top, blend = self._top_edge(turn)
        cuff = (a > top - CUFF) & (blend > 0.5)
        radius = self._cone_radius(a) * (1 + pleat + crinkle) + 2.5 * cuff
        place = self._cone(a, turn, radius)
        normal = surface_normals(place)
        keep = np.broadcast_to(a <= top, place.shape[:2])
        front = np.broadcast_to(blend > 0.5, keep.shape)
        slant = np.where(front, FRONT_SLANT, BACK_SLANT)
        across = np.where(front, turn, TAU - turn + 1.4) * PAGE_RADIUS
        down = np.broadcast_to(-a * self.cone_length, keep.shape)
        across, down = across * np.cos(slant) - down * np.sin(slant), across * np.sin(slant) + down * np.cos(slant)
        ink, _ = newsprint(across, down)
        ink = np.where(cuff, 0.35 * ink, ink)
        crease = 1 - 0.35 * np.exp(-((a - (top - CUFF)) / 0.006) ** 2) * (blend > 0.5)
        age = (1 - 0.12 * smoothstep(top - 0.10, top, a)) * (1 - 0.12 * gather) * np.where(cuff, 1.06, 1.0) * crease
        fiber = 1 + 0.05 * grain.uniform(-1, 1, keep.shape)
        base = tone(PAPER_COLOR) * (age * fiber * np.where(front, 1.0, 0.92))[..., None]
        albedo = base * (1 - INK_DARK * ink)[..., None]
        self.paper = {name: np.ascontiguousarray(np.broadcast_to(value, keep.shape + np.shape(value)[2:])[keep]).astype(np.float32)
                      for name, value in (("place", place), ("normal", normal), ("albedo", albedo))}

    def _paper(self) -> Cloud:
        cloud = Cloud()
        cloud.add(self.paper["place"], self.paper["normal"], self.paper["albedo"], PAPER_M, gloss=0.05, thin=0.35)
        return cloud

    def _stem(self, head: np.ndarray, axis: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        root = self.cone_point(rng.uniform(*STEM_ROOT), math.pi / 2, 0) * (1, 1, 0) + (0, 0, rng.uniform(-30, 10))
        root[0] += rng.uniform(-14, 14)
        middle = self.cone_point(0.62, math.pi / 2) * (1, 1, 0)
        middle[0] = 0.5 * (middle[0] + head[0])
        middle[2] = 0.5 * head[2] - 10
        neck = head - 0.25 * np.linalg.norm(head - middle) * unit(0.5 * axis + np.array([0, -1.0, 0]))
        return spline(np.stack([root, 0.5 * (root + middle), middle, neck, head]), np.linspace(0, 1, 64))

    def _build_bend(self) -> None:
        anchors = [(place[0], place[1], *bend) for (place, *_), bend in zip(FLOWERS, FLOWER_BENDS)]
        anchors += [(tip[0], tip[1], *bend) for (_, tip, _, _), bend in zip(SPRIGS, SPRIG_BENDS)]
        for a, turn in CONE_ANCHORS:
            point = self.cone_point(a, turn)
            anchors.append((point[0], point[1], 0.0, 0.0))
        knot = self.cone_point(TWINE_SPAN[1], math.pi / 2)
        anchors += [(knot[0] + end[0], knot[1] + end[1], *bend) for (*_, end), bend in zip(BOW_TAILS, TAIL_BENDS)]
        anchors = np.array(anchors, np.float32)
        self.bend_shrink = 8
        rows, cols = (math.ceil(side / self.bend_shrink) + 1 for side in (self.height, self.width))
        x = (np.arange(cols) * self.bend_shrink - self.shift[0]) / self.k
        y = (np.arange(rows) * self.bend_shrink - self.shift[1]) / self.k
        far = (x[None, :, None] - anchors[:, 0]) ** 2 + (y[:, None, None] - anchors[:, 1]) ** 2
        weight = np.exp(-far / BEND_REACH ** 2)
        weight = (weight / (weight.sum(axis=2, keepdims=True) + 0.02)).astype(np.float32)
        self.bend = (weight @ anchors[:, 2:]) * self.k

    def _build_specks(self, rng: np.random.Generator) -> None:
        owner = rng.integers(0, len(FLOWERS), MOTES)
        centers = np.array([place for place, *_ in FLOWERS], np.float32)
        place = centers[owner, :2] + rng.normal(0, 1, (MOTES, 2)) * (78, 50)
        lift, sway = rng.uniform(*MOTE_LIFT, MOTES), rng.uniform(-26, 26, MOTES)
        offset = rng.random(MOTES)
        height = (SPECK_SCATTER * rng.integers(1, 3, MOTES) + offset) % 1.0
        self.mote_size = rng.uniform(*MOTE_SIZE, MOTES)
        self.mote_light = MOTE_LIGHT * np.sin(math.pi * height) ** 1.5
        self.mote_place = place + np.stack([sway * np.sin(TAU * (height + offset)), -lift * (height - 0.3)], -1)
        spots = []
        for number in range(SPARKLES):
            if number % 4 == 3:
                turn = rng.uniform(0.35, 2.8)
                top, _ = self._top_edge(np.array(turn))
                spots.append(self.cone_point(rng.uniform(0.25, float(top) - 0.04), turn)[:2])
                continue
            place, _, size, _ = FLOWERS[number % len(FLOWERS)]
            angle = rng.uniform(0, TAU)
            spots.append(np.array(place[:2]) + size * rng.uniform(0.80, 1.25) * np.array([math.cos(angle), 0.85 * math.sin(angle)]))
        self.sparkle_place = np.array(spots, np.float32)
        offset = rng.random(SPARKLES)
        self.sparkle_light = (0.5 + 0.5 * np.cos(TAU * (SPECK_SCATTER * rng.integers(3, 7, SPARKLES) + offset))) ** SPARKLE_SHARPNESS
        self.sparkle_reach = SPARKLE_REACH[0] + (SPARKLE_REACH[1] - SPARKLE_REACH[0]) * rng.random(SPARKLES) ** 1.6

    def _build_drifters(self) -> None:
        u = np.linspace(0, 1, math.ceil(1.15 * DRIFT_LONGEST * 1.3 * self.density) + 3, dtype=np.float32)[:, None]
        v = np.linspace(-1, 1, math.ceil(2.6 * DRIFT_LONGEST * DRIFT_WIDTH * 1.3 * self.density) + 4, dtype=np.float32)[None]
        taper = np.clip((1 - u) / (1 - PETAL_WIDEST), 0, 1) ** PETAL_POINT
        half = DRIFT_WIDTH * (0.40 + 0.60 * smoothstep(0, PETAL_WIDEST, u)) * taper
        shape = np.stack([half * v, (u - 0.5) * np.ones_like(v), 0.55 * (u - 0.5) ** 2 + 0.5 * half * v ** 2], -1)
        self.drift_shape = shape.astype(np.float32)
        color = mix(tone(PETAL_BASE), tone(PETAL_COLOR), smoothstep(0.0, 0.32, u) * np.ones_like(v))
        self.drift_color = mix(color, tone(PETAL_TIP), smoothstep(0.55, 1.0, u) * np.ones_like(v))

    def _drift(self) -> None:
        key = tone(KEY_COLOR) * KEY_LIGHT
        spins = turning(np.array([angles for _, angles, _, _ in DRIFTERS], np.float32))
        for (center, _, length, front), spin in zip(DRIFTERS, spins):
            place = (self.drift_shape * length) @ spin
            facing = surface_normals(place) @ self.light
            light = 0.20 + np.clip(facing, 0, 1) + THIN_LIGHT * np.clip(0.35 - facing, 0, 1)
            spot = np.floor((place[..., :2] + center) * self.k + self.shift).astype(np.int64)
            inside = ((spot >= 0) & (spot < (self.width, self.height))).all(axis=2)
            target = spot[..., 1][inside] * self.width + spot[..., 0][inside]
            color = (self.drift_color * light[..., None])[inside] * key * DRIFT_LIGHT * (1.0 if front else 0.55)
            if not front:
                free = (self.kind[target] == NONE_M) | (self.kind[target] == SMOKE_M)
                target, color = target[free], color[free]
            self.image[target], self.kind[target] = color, PETAL_M

    def _smoke(self) -> None:
        mist = np.repeat(np.repeat(self.mist, CELL_SAMPLES[1], 0)[:self.height], CELL_SAMPLES[0], 1)[:, :self.width].reshape(-1, 3)
        empty = np.flatnonzero(self.kind == NONE_M)
        self.image[empty] = mist[empty]
        self.kind[empty[mist[empty].max(axis=1) > 0.02]] = SMOKE_M

    def _greens(self) -> Cloud:
        cloud = Cloud()
        rng = np.random.default_rng((SEED, 80))
        for line in self.stems:
            grain = np.random.default_rng(rng.integers(1 << 30))
            t = np.linspace(0, 1, math.ceil(620 * self.density))
            radius = STEM_RADIUS * (1.08 - 0.22 * t).astype(np.float32)
            color = np.broadcast_to(tone(STEM_COLOR) * (0.72 + 0.28 * grain.random()), (len(t), 3))
            add_tube(cloud, spline(line, t), radius, color, self.density, grain)
        for base, tip, width, bend in LEAVES:
            self._leaf(cloud, np.array(base, np.float32), np.array(tip, np.float32), width, bend)
        for number, (base, tip, bend, count) in enumerate(SPRIGS):
            self._sprig(cloud, np.array(base, np.float32), np.array(tip, np.float32), bend, count,
                        np.random.default_rng((SEED, 100 + number)))
        return cloud

    def _leaf(self, cloud: Cloud, base: np.ndarray, tip: np.ndarray, width: float, bend: float) -> None:
        span = tip - base
        length = float(np.linalg.norm(span))
        u = np.linspace(0, 1, math.ceil(1.2 * length * self.density) + 3, dtype=np.float32)
        v = np.linspace(-1, 1, math.ceil(2 * width * self.density) + 4, dtype=np.float32)
        side = unit(np.array([-span[1], span[0], 0.0]))
        line = base + span * u[:, None] + side * (bend * np.sin(math.pi * u))[:, None]
        half = width * np.clip(np.sin(math.pi * u ** 0.75), 0, 1) ** 0.9 * (1 + 0.05 * np.sin(46 * u))
        place = line[:, None] + side * (half[:, None] * v)[..., None]
        place[..., 2] += 0.35 * half[:, None] * np.abs(v) + 6 * np.sin(math.pi * u)[:, None]
        vein = 1 + 0.25 * np.exp(-(v / 0.08) ** 2) + 0.10 * np.cos(20 * u[:, None] - 7 * np.abs(v))
        cloud.add(place, surface_normals(place), tone(LEAF_COLOR) * vein[..., None], LEAF_M, gloss=0.16, thin=0.5)

    def _sprig(self, cloud: Cloud, base: np.ndarray, tip: np.ndarray, bend: float, count: int, rng: np.random.Generator) -> None:
        span = tip - base
        side = unit(np.array([-span[1], span[0], 0.0]))
        t = np.linspace(0, 1, math.ceil(np.linalg.norm(span) * self.density) + 3, dtype=np.float32)
        line = base + span * t[:, None] + side * (bend * np.sin(math.pi * t))[:, None]
        add_tube(cloud, line, np.full(len(t), 1.3, np.float32), np.broadcast_to(tone(STEM_COLOR) * 0.8, (len(t), 3)),
                 self.density, rng)
        places = rng.uniform(0.55, 1.0, count)
        places[0] = 1.0
        sizes = rng.uniform(*FILLER_SIZE, count)
        facings = unit(rng.normal(0, 0.5, (count, 3)) + (0, -0.3, 1.0))
        turns = rng.uniform(0, TAU, count)
        stalks = rng.normal(0, 1, (count, 3)) * (9, 6, 4)
        for where, size, facing, rotate, stalk in zip(places, sizes, facings, turns, stalks):
            center = base + span * where + side * bend * math.sin(math.pi * where) + stalk * (where < 1)
            self._blossom(cloud, center.astype(np.float32), facing, size, rotate)

    def _blossom(self, cloud: Cloud, center: np.ndarray, facing: np.ndarray, size: float, rotate: float) -> None:
        side = np.linspace(-1, 1, math.ceil(2.2 * size * self.density) + 3, dtype=np.float32)
        x, y = np.meshgrid(side, side)
        reach, angle = np.sqrt(x ** 2 + y ** 2), np.arctan2(y, x)
        frill = 0.58 + 0.42 * np.abs(np.cos(2.5 * (angle + rotate))) ** 0.7
        inside = reach < frill
        local = np.stack([x, y, 0.35 * reach ** 2], -1) * size
        place = local @ facing_basis(facing) + center
        color = mix(tone(FILLER_HEART), tone(FILLER_COLOR), smoothstep(0.12, 0.42, reach))
        cloud.add(place[inside], surface_normals(place)[inside], color[inside], FILLER_M, gloss=0.1,
                  nook=(0.5 + 0.5 * reach / frill)[inside], thin=0.6)

    def _twine(self) -> Cloud:
        cloud = Cloud()
        rng = np.random.default_rng((SEED, 90))
        color = tone(TWINE_COLOR)
        t = np.linspace(0, 1, math.ceil(TWINE_TURNS * TAU * CONE_RADIUS[0] * 1.3 * self.density) + 4, dtype=np.float32)
        a = TWINE_SPAN[0] + (TWINE_SPAN[1] - TWINE_SPAN[0]) * t
        line = self.cone_point(a, math.pi / 2 + TAU * TWINE_TURNS * t, TWINE_RADIUS + 1.0)
        radius = np.full(len(t), TWINE_RADIUS, np.float32)
        add_tube(cloud, line, radius, np.broadcast_to(color, (len(t), 3)), self.density, rng, TWINE_M, TWINE_TWIST)
        knot = self.cone_point(TWINE_SPAN[1], math.pi / 2, TWINE_RADIUS + 2.0)
        for rows in BOW_RINGS + BOW_TAILS:
            self._cord(cloud, knot + np.array(rows, np.float32), color, rng)
        return cloud

    def _cord(self, cloud: Cloud, points: np.ndarray, color: np.ndarray, rng: np.random.Generator) -> None:
        reach = float(np.linalg.norm(np.diff(points, axis=0), axis=1).sum())
        t = np.linspace(0, 1, math.ceil(1.3 * reach * self.density) + 4, dtype=np.float32)
        add_tube(cloud, spline(points, t), np.full(len(t), TWINE_RADIUS * 0.85, np.float32),
                 np.broadcast_to(color, (len(t), 3)), self.density, rng, TWINE_M, TWINE_TWIST)

    def _gather(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        flowers = Cloud()
        for flower, (place, axis, _, _) in zip(self.flowers, FLOWERS):
            flower.build(flowers, place, axis)
        traits = np.zeros((self.width * self.height, CHANNELS), np.float32)
        traits[:, DEPTH] = FAR
        kind = np.zeros(self.width * self.height, np.uint8)
        for cloud in (self._paper(), self._greens(), self._twine(), flowers):
            pixel, values, kinds = cloud.flatten(self)
            near = np.flatnonzero(values[:, DEPTH] > traits[pixel, DEPTH])
            traits[pixel[near]] = values[near]
            kind[pixel[near]] = kinds[near]
        depth = traits[:, DEPTH].reshape(self.height, self.width)
        around = soft_blur(np.maximum(depth, -160), max(1, round(NOOK_RADIUS * self.k / 1.7))).ravel()
        shown = np.flatnonzero(kind)
        traits = traits[shown]
        traits[:, NOOK] *= 1 - NOOK_DARK * smoothstep(0, NOOK_DEPTH, around[shown] - traits[:, DEPTH])
        return shown, traits, kind

    def _shadow(self, shown: np.ndarray, depth: np.ndarray) -> np.ndarray:
        field = np.full(self.width * self.height, FAR, np.float32)
        field[shown] = depth
        x, y = (shown % self.width).astype(np.float32), (shown // self.width).astype(np.float32)
        dark = np.zeros(len(shown), np.float32)
        for step in SHADOW_STEPS:
            column = np.clip(x + self.light[0] * step * self.k, 0, self.width - 1).astype(np.int64)
            row = np.clip(y + self.light[1] * step * self.k, 0, self.height - 1).astype(np.int64)
            above = field[row * self.width + column] - depth - self.light[2] * step
            dark = np.maximum(dark, np.clip((above - SHADOW_BIAS) / (SHADOW_SOFT + 0.12 * step), 0, 1) * (above < SHADOW_THICK))
        return 1 - (1 - SHADOW_LIGHT) * dark

    def render(self) -> tuple[np.ndarray, np.ndarray]:
        shown, traits, kind = self._gather()
        image = np.zeros((self.width * self.height, 3), np.float32)
        if len(shown):
            image[shown] = self._shade(shown, traits)
        image, kind = self._lean(image.reshape(self.height, self.width, 3), kind.reshape(self.height, self.width))
        self.image, self.kind = image.reshape(-1, 3), kind.reshape(-1)
        self._smoke()
        self._drift()
        self._motes()
        self._sparkle()
        return image, kind

    def _shade(self, shown, traits) -> np.ndarray:
        normal, albedo, nook = traits[:, NORMAL], traits[:, ALBEDO], traits[:, NOOK]
        facing = normal @ self.light
        lit = np.clip((facing + DIFFUSE_WRAP) / (1 + DIFFUSE_WRAP), 0, 1) + THIN_LIGHT * traits[:, THIN] * np.clip(0.35 - facing, 0, 1)
        x = ((shown % self.width) - self.shift[0]) / self.k - POOL_CENTER[0]
        y = ((shown // self.width) - self.shift[1]) / self.k - POOL_CENTER[1]
        pool = 0.30 + 0.70 * np.exp(-0.5 * ((x / POOL_REACH[0]) ** 2 + (y / POOL_REACH[1]) ** 2) ** 1.4)
        power = KEY_LIGHT * pool * self._shadow(shown, traits[:, DEPTH])
        key = tone(KEY_COLOR)
        shine = np.clip(normal @ unit(self.light + np.array([0, 0, 1], np.float32)), 0, 1)
        gleam = traits[:, GLOSS] * shine ** 14
        light = (lit * power * (0.35 + 0.65 * nook))[:, None] * key
        light += (AMBIENT * nook)[:, None] * tone(AMBIENT_COLOR)
        light += (FILL_LIGHT * nook * np.clip(normal @ unit(FILL_DIRECTION), 0, 1))[:, None] * tone(FILL_COLOR)
        return albedo * light + (gleam * power * nook)[:, None] * key

    def _lean(self, image: np.ndarray, kind: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        rows, cols = np.flatnonzero(kind.any(axis=1)), np.flatnonzero(kind.any(axis=0))
        if not len(rows):
            return image, kind
        slack = math.ceil(1.5 * np.abs(self.bend).max()) + 1
        top, bottom = max(0, rows[0] - slack), min(self.height, rows[-1] + slack + 1)
        left, right = max(0, cols[0] - slack), min(self.width, cols[-1] + slack + 1)
        y, x = np.arange(top, bottom, dtype=np.float32), np.arange(left, right, dtype=np.float32)
        row, col = (y / self.bend_shrink).astype(np.int64), (x / self.bend_shrink).astype(np.int64)
        fy, fx = (y / self.bend_shrink - row)[:, None, None], (x / self.bend_shrink - col)[None, :, None]
        tall = self.bend[row] * (1 - fy) + self.bend[row + 1] * fy
        move = tall[:, col] * (1 - fx) + tall[:, col + 1] * fx
        sx = np.clip(x[None] - move[..., 0], 0, self.width - 1.01).ravel()
        sy = np.clip(y[:, None] - move[..., 1], 0, self.height - 1.01).ravel()
        ix, iy = sx.astype(np.int64), sy.astype(np.int64)
        fx, fy = (sx - ix)[:, None].astype(np.float32), (sy - iy)[:, None].astype(np.float32)
        base, flat = iy * self.width + ix, image.reshape(-1, 3)
        upper = flat.take(base, axis=0) * (1 - fx) + flat.take(base + 1, axis=0) * fx
        lower = flat.take(base + self.width, axis=0) * (1 - fx) + flat.take(base + self.width + 1, axis=0) * fx
        result, kinds = np.zeros_like(image), np.zeros_like(kind)
        size = (bottom - top, right - left)
        result[top:bottom, left:right] = (upper * (1 - fy) + lower * fy).reshape(*size, 3)
        near = base + (fx[:, 0] > 0.5) + self.width * (fy[:, 0] > 0.5)
        kinds[top:bottom, left:right] = kind.ravel().take(near).reshape(size)
        return result, kinds

    def _spot(self, x: float, y: float, reach: int):
        left, right = max(0, int(x) - reach), min(self.width, int(x) + reach + 1)
        top, bottom = max(0, int(y) - reach), min(self.height, int(y) + reach + 1)
        if left >= right or top >= bottom:
            return None
        dx, dy = np.abs(np.arange(left, right) + 0.5 - x)[None], np.abs(np.arange(top, bottom) + 0.5 - y)[:, None]
        return dx, dy, (np.arange(top, bottom)[:, None] * self.width + np.arange(left, right)).ravel()

    def _dot(self, place, size: float, light: float, color: np.ndarray) -> None:
        x, y = np.asarray(place[:2]) * self.k + self.shift
        size = max(0.75, size * self.k)
        spot = self._spot(x, y, math.ceil(2.5 * size))
        if spot:
            dx, dy, target = spot
            glow = (light * np.exp(-(dx ** 2 + dy ** 2) / size ** 2)).ravel().astype(np.float32)
            self.image[target] += glow[:, None] * color
            self.kind[target[glow > 0.25]] = MOTE_M

    def _motes(self) -> None:
        for i in np.flatnonzero(self.mote_light > 0.06):
            self._dot(self.mote_place[i], self.mote_size[i], float(self.mote_light[i]), tone(MOTE_COLOR))

    def _sparkle(self) -> None:
        for i in np.flatnonzero(self.sparkle_light > 0.03):
            x, y = self.sparkle_place[i] * self.k + self.shift
            row = int(np.clip(y / self.bend_shrink, 0, self.bend.shape[0] - 1))
            col = int(np.clip(x / self.bend_shrink, 0, self.bend.shape[1] - 1))
            self._star(x + self.bend[row, col, 0], y + self.bend[row, col, 1], self.sparkle_reach[i], float(self.sparkle_light[i]), tone(SPARKLE_COLOR))

    def _star(self, x: float, y: float, reach: float, light: float, color: np.ndarray) -> None:
        arm = reach * self.k * (0.45 + 0.55 * light)
        spot = self._spot(x, y, math.ceil(1.5 * arm))
        if not spot:
            return
        dx, dy, target = spot
        thin = max(0.6, SPARKLE_WIDTH * self.k)
        star = np.exp(-(dy / thin) ** 2 - (dx / (0.55 * arm)) ** 2) + np.exp(-(dx / thin) ** 2 - (dy / (0.55 * arm)) ** 2)
        star += 0.8 * np.exp(-(dx ** 2 + dy ** 2) / (2.2 * self.k) ** 2)
        star = (SPARKLE_LIGHT * light * star).ravel().astype(np.float32)
        self.image[target] += star[:, None] * color
        self.kind[target[star > 0.35]] = SPARK_M


def load_font(size: int, bold: bool = False) -> pygame.font.Font:
    return pygame.font.Font(pygame.font.match_font(FONT_NAMES, bold=bold), size)


class Painter:
    def __init__(self, width: int, height: int):
        self.size = (width, height)
        self.k = width / WIDTH
        self.canvas = pygame.Surface(self.size, 0, 32)
        size = max(5, round(CHAR_SIZE * self.k))
        font = load_font(size, BOLD)
        self.cell_w = font.size("0")[0]
        self.cell_h = max(1, round(size * LINE_HEIGHT))
        self.cols, self.rows = width // self.cell_w, height // self.cell_h
        self.grid_size = (self.cols * self.cell_w, self.rows * self.cell_h)
        self.hud_font = load_font(max(11, round(HUD_SIZE * self.k)))
        self.sample = (self.cols * CELL_SAMPLES[0], self.rows * CELL_SAMPLES[1])
        self.scene = Scene(self.sample[0], round(self.sample[0] * self.grid_size[1] / self.grid_size[0]))
        self._build_atlas(font)
        self._build_letters()
        self._build_bloom()

    def _build_atlas(self, font: pygame.font.Font) -> None:
        self.chars = sorted(set(" " + "".join(WORDS.values()) + EDGE_CHARS))
        self.blank = self.chars.index(" ")
        self.atlas = np.zeros((len(self.chars), self.cell_w, self.cell_h), np.uint32)
        shapes = np.zeros((len(self.chars), CELL_SAMPLES[0] * CELL_SAMPLES[1]), np.float32)
        for i, char in enumerate(self.chars):
            cell = pygame.Surface((self.cell_w, self.cell_h), 0, 32)
            glyph = font.render(char, True, (255, 255, 255))
            cell.blit(glyph, (0, (self.cell_h - glyph.get_height()) // 2))
            self.atlas[i] = pygame.surfarray.array3d(cell)[:, :, 0].astype(np.uint32) * 0x010101
            small = pygame.transform.smoothscale(cell, CELL_SAMPLES)
            shapes[i] = pygame.surfarray.array3d(small)[:, :, 0].T.ravel() / 255.0
        self.edge_codes = np.array([self.chars.index(char) for char in dict.fromkeys(EDGE_CHARS)])
        shapes = shapes[self.edge_codes]
        shapes = shapes - shapes.mean(axis=1, keepdims=True)
        self.edge_shapes = (shapes / np.maximum(np.linalg.norm(shapes, axis=1, keepdims=True), 1e-6)).T

    def _build_letters(self) -> None:
        row, col = np.mgrid[0:self.rows, 0:self.cols]
        self.letters = np.full((SMOKE_M + 1, self.rows, self.cols), self.blank, np.int64)
        for kind, word in WORDS.items():
            codes = np.array([self.chars.index(char) for char in word])
            self.letters[kind] = codes[(col + 5 * row) % len(word)]

    def _build_bloom(self) -> None:
        self.shrink = max(1, round(BLOOM_SCALE * self.scene.width / WIDTH))
        self.small = tuple(math.ceil(side / self.shrink) for side in (self.scene.height, self.scene.width))
        self.lerp = []
        for full, small in zip((self.scene.height, self.scene.width), self.small):
            place = np.clip((np.arange(full) + 0.5) / self.shrink - 0.5, 0, small - 1)
            low = np.minimum(place.astype(np.int64), small - 2)
            self.lerp.append((low, (place - low).astype(np.float32)))

    def _bloom(self, image: np.ndarray) -> np.ndarray:
        rows, cols = self.small
        padded = np.zeros((rows * self.shrink, cols * self.shrink, 3), np.float32)
        padded[:image.shape[0], :image.shape[1]] = np.minimum(image, BLOOM_CEILING)
        small = padded.reshape(rows, self.shrink, cols, self.shrink, 3).mean(axis=(1, 3))
        peak = small.max(axis=2, keepdims=True)
        bright = small * np.clip((peak - BLOOM_THRESHOLD) / (1 - BLOOM_THRESHOLD), 0, 1)
        glow = sum(gain * soft_blur(bright, max(1, round(radius * self.scene.width / WIDTH * BLOOM_SCALE / self.shrink))) for radius, gain in zip(BLOOM_RADII, BLOOM_GAINS))
        glow = np.maximum(glow * np.array(BLOOM_TINT, np.float32) - 0.003, 0)
        (low, part), (left, share) = self.lerp
        glow = glow[low] * (1 - part)[:, None, None] + glow[low + 1] * part[:, None, None]
        return glow[:, left] * (1 - share)[None, :, None] + glow[:, left + 1] * share[None, :, None]

    def _cells(self, image: np.ndarray, kind: np.ndarray):
        across, down = CELL_SAMPLES
        if image.shape[:2] != self.sample[::-1]:
            surface = pygame.surfarray.make_surface((np.clip(image, 0, 1) * 255).astype(np.uint8).transpose(1, 0, 2))
            surface = pygame.transform.smoothscale(surface, self.sample)
            image = pygame.surfarray.array3d(surface).transpose(1, 0, 2).astype(np.float32) / 255.0
        blocks = image.reshape(self.rows, down, self.cols, across, 3).transpose(0, 2, 1, 3, 4)
        row = ((np.arange(self.sample[1]) + 0.5) * kind.shape[0] / self.sample[1]).astype(np.int64)
        col = ((np.arange(self.sample[0]) + 0.5) * kind.shape[1] / self.sample[0]).astype(np.int64)
        kind = kind[row[:, None], col].reshape(self.rows, down, self.cols, across).max(axis=(1, 3))
        return blocks.reshape(self.rows, self.cols, down * across, 3), kind

    def _characters(self, blocks: np.ndarray, kind: np.ndarray):
        color = blocks.mean(axis=2)
        char = np.take_along_axis(self.letters, kind[None].astype(np.int64), axis=0)[0]
        char[color.max(axis=2) < DARKEST_LETTER] = self.blank
        level = np.maximum(color @ LUMA, 1e-4)
        around = box_blur(box_blur(level, 1, 0), 1, 1)
        color = color * np.clip(1 + SHARPNESS * (1 - around / level), 0.65, 1.5)[..., None]
        front = self._expose(color)
        back = front * CELL_FILL
        light = blocks @ LUMA
        low, high = light.min(axis=2), light.max(axis=2)
        edge = np.flatnonzero(((high - low) > np.maximum(EDGE_CONTRAST, EDGE_SHARE * high)).ravel())
        block, light = blocks.reshape(-1, *blocks.shape[2:])[edge], light.reshape(-1, light.shape[2])[edge]
        low, high = low.ravel()[edge, None], high.ravel()[edge, None]
        share = (light - low) / (high - low)
        match = (share - share.mean(axis=1, keepdims=True)) @ self.edge_shapes
        star = kind.ravel()[edge] == SPARK_M
        char.reshape(-1)[edge] = np.where(star, char.ravel()[edge], self.edge_codes[np.argmax(match, axis=1)])
        bright = (block * (share ** 2)[..., None]).sum(axis=1) / (share ** 2).sum(axis=1, keepdims=True)
        dark = (block * ((1 - share) ** 2)[..., None]).sum(axis=1) / ((1 - share) ** 2).sum(axis=1, keepdims=True)
        front.reshape(-1, 3)[edge] = self._expose(bright * EDGE_LIGHT)
        back.reshape(-1, 3)[edge] = self._expose(dark + (block.mean(axis=1) - dark) * EDGE_FILL) * CELL_FILL
        return char, front, back

    @staticmethod
    def _expose(color: np.ndarray) -> np.ndarray:
        gray = (color @ LUMA)[..., None]
        color = np.maximum(gray + (color - gray) * VIVID, 0) * BRIGHTNESS
        peak = np.maximum(color.max(axis=-1, keepdims=True), 1e-6)
        shown = np.where(peak > 0.75, 1 - 0.25 * np.exp(-(np.maximum(peak, 0.75) - 0.75) / 0.25), peak)
        color = color * (shown / peak)
        return color + (shown - color) * 0.60 * smoothstep(0.85, 2.2, peak)

    def _layer(self, color: np.ndarray) -> pygame.Surface:
        pixels = (np.clip(color, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.scale(pygame.surfarray.make_surface(pixels), self.grid_size).convert(self.canvas)

    def draw(self) -> pygame.Surface:
        image, kind = self.scene.render()
        glow = self._bloom(image)
        char, front, back = self._characters(*self._cells(image + GLOW_TINT * glow, kind))
        ink = self.atlas[char.T].transpose(0, 2, 1, 3).reshape(self.grid_size)
        mask = pygame.Surface(self.grid_size, 0, 32)
        pygame.surfarray.blit_array(mask, ink)
        letters = self._layer(front)
        letters.blit(mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        pygame.surfarray.blit_array(mask, 0xFFFFFF - ink)
        ground = self._layer(back)
        ground.blit(mask, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        letters.blit(ground, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
        light = pygame.surfarray.make_surface((np.clip(glow, 0, 1) * 255 + 0.5).astype(np.uint8).transpose(1, 0, 2))
        self.canvas.fill(BACKGROUND)
        self.canvas.blit(pygame.transform.smoothscale(light, self.grid_size), (0, 0))
        self.canvas.blit(letters, (0, 0), special_flags=pygame.BLEND_RGB_MAX)
        self._draw_message()
        return self.canvas

    def _draw_message(self) -> None:
        for i, (text, shift, tilt) in enumerate(MESSAGE):
            last = i == len(MESSAGE) - 1
            size = round(MESSAGE_SIZE * (1.3 if last else 1.0) * self.k)
            font = pygame.font.Font(io.BytesIO(base64.b64decode(HANDWRITING)), size)
            line = pygame.transform.rotozoom(font.render(text, True, NAME_COLOR if last else MESSAGE_COLOR), tilt, 1.0)
            center = (self.size[0] // 2 + round(shift * self.k), round((MESSAGE_TOP + i * MESSAGE_GAP) * self.k))
            self.canvas.blit(line, line.get_rect(center=center))

    def _draw_hud(self, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),)
        top = self.size[1] - margin - line * len(lines)
        for i, (text, color) in enumerate(lines):
            self.canvas.blit(font.render(text, True, color), (margin, top + i * line))


def show(image: pygame.Surface) -> None:
    desk_w, desk_h = pygame.display.get_desktop_sizes()[0]
    fit = min(1.0, desk_w * 0.95 / image.get_width(), desk_h * 0.88 / image.get_height())
    size = (round(image.get_width() * fit), round(image.get_height() * fit))
    window = pygame.display.set_mode(size)
    window.blit(pygame.transform.smoothscale(image, size), (0, 0))
    pygame.display.flip()
    while True:
        event = pygame.event.wait()
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            return


def main() -> None:
    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        pygame.display.set_mode((1, 1), pygame.HIDDEN)
        print("Görsel çiziliyor...")
        image = Painter(WIDTH, HEIGHT).draw()
        path = Path(__file__).with_suffix(".png")
        pygame.image.save(image, str(path))
        print(f"Kaydedildi: {path}")
        pygame.display.set_caption(f"{path.name} - kapatmak için Esc")
        show(image)
    finally:
        pygame.quit()


# Font Reenie Beanie (SIL Open Font License), ditanam agar tampil sama di semua komputer.
HANDWRITING = (
    "AAEAAAAQAQAABAAAT1MvMjOn/+MAAAGIAAAAYFZETVhkT2vNAAADbAAABeBjbWFwQ5HkXwAAElAAAABwY3Z0IACxAIkAABS4AAAA"
    "DmZwZ20GWZw3AAASwAAAAXNnYXNwABcACQAAjrgAAAAQZ2x5ZrNxdmUAABWMAAB3sGhkbXhDMomzAAAJTAAACQRoZWFk8e8hNQAA"
    "AQwAAAA2aGhlYQV8AgsAAAFEAAAAJGhtdHiOMQv7AAAB6AAAAYRsb2NhxynmGwAAFMgAAADEbWF4cAJyArkAAAFoAAAAIG5hbWUa"
    "RjMdAACNPAAAAVpwb3N0/7gAMgAAjpgAAAAgcHJlcIaOTd8AABQ0AAAAhAABAAAAAQAAswRsw18PPPUAGQPoAAAAAMgbboAAAAAA"
    "yBtvxv9y/sYDGQNDAAAACQACAAAAAAAAAAEAAALu/wYAAANI/3L/WwMZAAEAAAAAAAAAAAAAAAAAAABhAAEAAABhALMABgAAAAAA"
    "AQAAAAAACgAAAgACBQAAAAAAAwFbAfQABQAAArwCigAAAIwCvAKKAAAB3QAyAPoAAAIAAAAAAAAAAACAAAABAAAAAAAAAAAAAAAA"
    "VEMgIABAACAgGQLu/wYAAANDASwAAAABAAAAAAH0ArwAAAAgAAABngAAAOMANADpADECewAAAXAAMgJyADcBRwAxALcANQDuADUB"
    "HgAqAVUAIQFCADkAsgAWAQAAMACLACYBMwAcAWUAMAEhACoBbwBBAW8AOwGMADQBYQAtATAAOQGGABIBoAA8AZAANQDDADwAxQAE"
    "AdMANAGEADEBzgA3AYgAQAIUACwBlgA3AjX/6wIKAC8BwP9yAXEAHAFQACkB1gAuAX4AOwIHAAUBbv+5AdQAKAGAACUCAQA7Adn/"
    "/wGTADIBZP/wAegAMQIAACEByAAuAav/xQGPADABTgAUAi8AAQGc/9QBOv/3AjMACwE//+0B5wA3AUv/yQFwAC0BaAAqAV0AMAGH"
    "ABcBSwAiAYAALwCbAAAAm/+qAY4AAgDTACICDAAjAWAALwEYAD4Bef/gAScAIgE8AD0BNwAwAT//kAFxACwBGgAsAYMAKAFvACoB"
    "GgARAZUAHwIyADAAmQAwAkAAaAENADgBlQCoAXEANQIkAHkBMwAcAacAWwHNADMBngAAAAAAAQABAQEBAQAMAPgI/wAIAAf//QAJ"
    "AAj//QAKAAn//QALAAr//AAMAAv//AANAAv//AAOAAz/+wAPAA3/+wAQAA7/+wARAA//+gASABD/+gATABD/+gAUABH/+gAVABL/"
    "+QAWABP/+QAXABT/+QAYABX/+AAZABX/+AAaABb/+AAbABf/9wAcABj/9wAdABn/9wAeABr/9wAfABr/9gAgABv/9gAhABz/9gAi"
    "AB3/9QAjAB7/9QAkAB//9QAlAB//9AAmACD/9AAnACH/9AAoACL/9AApACP/8wAqACT/8wArACT/8wAsACX/8gAtACb/8gAuACf/"
    "8gAvACj/8QAwACn/8QAxACn/8QAyACr/8QAzACv/8AA0ACz/8AA1AC3/8AA2AC7/7wA3AC7/7wA4AC//7wA5ADD/7gA6ADH/7gA7"
    "ADL/7gA8ADP/7gA9ADP/7QA+ADT/7QA/ADX/7QBAADb/7ABBADf/7ABCADj/7ABDADj/6wBEADn/6wBFADr/6wBGADv/6wBHADz/"
    "6gBIAD3/6gBJAD3/6gBKAD7/6QBLAD//6QBMAED/6QBNAEH/6ABOAEL/6ABPAEL/6ABQAEP/6ABRAET/5wBSAEX/5wBTAEb/5wBU"
    "AEf/5gBVAEf/5gBWAEj/5gBXAEn/5QBYAEr/5QBZAEv/5QBaAEz/5QBbAEz/5ABcAE3/5ABdAE7/5ABeAE//4wBfAFD/4wBgAFH/"
    "4wBhAFH/4gBiAFL/4gBjAFP/4gBkAFT/4gBlAFX/4QBmAFb/4QBnAFf/4QBoAFf/4ABpAFj/4ABqAFn/4ABrAFr/3wBsAFv/3wBt"
    "AFz/3wBuAFz/3wBvAF3/3gBwAF7/3gBxAF//3gByAGD/3QBzAGH/3QB0AGH/3QB1AGL/3AB2AGP/3AB3AGT/3AB4AGX/3AB5AGb/"
    "2wB6AGb/2wB7AGf/2wB8AGj/2gB9AGn/2gB+AGr/2gB/AGv/2QCAAGv/2QCBAGz/2QCCAG3/2QCDAG7/2ACEAG//2ACFAHD/2ACG"
    "AHD/1wCHAHH/1wCIAHL/1wCJAHP/1gCKAHT/1gCLAHX/1gCMAHX/1gCNAHb/1QCOAHf/1QCPAHj/1QCQAHn/1ACRAHr/1ACSAHr/"
    "1ACTAHv/0wCUAHz/0wCVAH3/0wCWAH7/0wCXAH//0gCYAH//0gCZAID/0gCaAIH/0QCbAIL/0QCcAIP/0QCdAIT/0ACeAIT/0ACf"
    "AIX/0ACgAIb/0AChAIf/zwCiAIj/zwCjAIn/zwCkAIn/zgClAIr/zgCmAIv/zgCnAIz/zQCoAI3/zQCpAI7/zQCqAI7/zQCrAI//"
    "zACsAJD/zACtAJH/zACuAJL/ywCvAJP/ywCwAJP/ywCxAJT/ygCyAJX/ygCzAJb/ygC0AJf/ygC1AJj/yQC2AJj/yQC3AJn/yQC4"
    "AJr/yAC5AJv/yAC6AJz/yAC7AJ3/xwC8AJ3/xwC9AJ7/xwC+AJ//xwC/AKD/xgDAAKH/xgDBAKL/xgDCAKL/xQDDAKP/xQDEAKT/"
    "xQDFAKX/xADGAKb/xADHAKf/xADIAKf/xADJAKj/wwDKAKn/wwDLAKr/wwDMAKv/wgDNAKz/wgDOAK3/wgDPAK3/wQDQAK7/wQDR"
    "AK//wQDSALD/wQDTALH/wADUALL/wADVALL/wADWALP/vwDXALT/vwDYALX/vwDZALb/vgDaALf/vgDbALf/vgDcALj/vgDdALn/"
    "vQDeALr/vQDfALv/vQDgALz/vADhALz/vADiAL3/vADjAL7/uwDkAL//uwDlAMD/uwDmAMH/uwDnAMH/ugDoAML/ugDpAMP/ugDq"
    "AMT/uQDrAMX/uQDsAMb/uQDtAMb/uADuAMf/uADvAMj/uADwAMn/uADxAMr/twDyAMv/twDzAMv/twD0AMz/tgD1AM3/tgD2AM7/"
    "tgD3AM//tQD4AND/tQD5AND/tQD6ANH/tQD7ANL/tAD8ANP/tAD9ANT/tAD+ANX/swD/ANX/swAAABcAAABkCQYEAwIGAwYEAgID"
    "BAMCAgEDAwMEBAQDBAQEBAICBAMEBQUEBQUEAwMGAwUFBAMFBAUDBQUEBQQDBQQEBQMEAwMDAwQEAwEABAIFAwQDBAMEAwMDBAMD"
    "BAUBBQIEAwUDBAQEAAoGBAMCBgQGBAICAwQDAgMBAwQDBAQEBAQEBAQCAgUEBQUFBAYFBAQDBgQFBQUEBQUFBAUGBQUEAwYEBQYD"
    "BQMEBAMEBAQCAQQCBQQEBAQDBAMEAwUEAwQGAgYDBAQFAwQFBAALBwUDAwcEBwQCAwMEBAIDAgMEAwQFBAQEBAUEAgIFBAUFBgQG"
    "BgUEBAYEBgUFBAYFBgQFBgUGBAQGBQUGBAUEBAQEBAUEAgEEAgYEBAQEAwQEBAMFBAMEBgIGAwQEBgMFBQUADAgFAwMIBAgDAgMD"
    "BAQCAwIEBAMFBQUEBAUFBQICBgUGBgYFBwYFBAQHBQYFBgUGBgYEBgcFBgUEBwUFBwQGBAQEBAUFBQIBBQMGBAQFBAQFBAQDBQQD"
    "BQcCBwMFBAcEBQYFAA0IBQQDCAUIBQIDBAUEAgMCBAUEBQUFBQUFBQUDAwYFBgYHBQcHBgUEBwUHBgYFBgYGBQcHBgYFBAcFBQcE"
    "BgQFBQUFBQUCAQUDBwUEBQUEBQQFBAUFBAUHAgcEBQUHBAUGBQAPCgYEBAoGCQUDBAQGBQMEAgUFBAUGBgUFBgYGAwMHBgcHCAYI"
    "CAcGBQgGCAYHBggHBwUICAcHBgUIBgYIBQcFBgUFBgYGAgIGAwgFBQYFBQUFBgQGBgQGCAIJBAYGCAUGBwYAEAoHBAQKBgoFAwQF"
    "BgUDBAIFBgUGBgYGBQYHBgMDBwYHBwkHCQgHBgUIBggGBwYJCAcGCAgHBwYFCQcGCQUIBQYGBgYGBgICBgMIBgUGBQUFBQYFBwYF"
    "BgkCCQQGBgkFBwcHABELBwQECwYLBQMEBQYFAwQCBQYFBgYHBgUHBwcDAwgHCAcJBwoJCAYGCQcJBwgHCQgHBgkJCAgHBgoHBgoF"
    "CAYGBgYHBgcDAgcECQYFBgUFBgUGBQcGBQcKAwoFBwYJBQcIBwATDAgEBAwHDAcDBQUIBgMFAwYHBQcHCAYGBwgIBAQJBwkICggL"
    "CgkHBgoHCgcJBwoJCAcJCgkICAYLCAcLBgkGBwcHBwcHAwIIBAoHBQcGBgYGBwUHBwUICwMLBQgHCgYICQgAFQ0JBQUNCA0HBAUG"
    "BwcEBQMGCAYIBwgIBggJCAQECggKCAsJDAsJCAcKCAsICggKCgkHCgoKCQgHDAkHDAcKBwgIBwgICAMCCAQLBwYIBgcGBwgGCAgG"
    "CQwDDAYJCAwGCQoJABgPCgUGDwkPCAQGBwkIBAYDBwkHCQgKCQcJCgoFBQsJCwkNCg4NCwkIDAkMCQsJDQsKCQwNCwoKCA0KCA4I"
    "DAgJCQgJCAkEAwoFDQgGCQcIBwgJBwkJBwoNBA4GCgkNBwsKCgAbEQsGBhEJEQgFBggJCQUHBAgKCAoKCwkICwsLBQUNCgwKDgsP"
    "DgwKCQ0KDgkNCg4NCwoNDgwLCwkPCwgPCQ0JCgoJCwkKBAQLBg4KCAoICQgJCggLCggLDwQQBwsKDwgMDAsAHRIMBwcSChIJBQcI"
    "CQkFBwQJCggLCwsKCQsMDAYGDgsNCw8MEA8NCwoOCw8KDgsODgsKDg8NDAwKEAwJEAkOCgsKCgsKCwUEDAYPCggLCQkJCQsIDAsI"
    "DBAEEQgMCxAJDA0MACAUDQcHFAwUCgYICQoKBggECgsJDAwNCwkMDQ0GBg8MDwwRDRIRDgwLDwwRDA8MEQ8MCxARDw0NCxINChIK"
    "EAsMDAsNCwwFBA0HEQsJDAkKCgoMCQwMCQ0SBRIJDQwSCg0PDQAhFQ4HCBUNFQsGCAkKCwYIBQoMCgwMDQwKDQ4NBgcPDQ8MEg0T"
    "EQ8MCw8NEQwPDREQDQwQEQ8ODQsSDgoTCxALDAwMDQwNBQQNBxEMCgwKCgsLDAkNDAkNEwUTCQ0MEgoNEA4AJRgPCQkYDhcMBwkL"
    "DQwHCQULDQsNDQ8NCw4PDwcHEQ4RDhQPFRMRDgwSDhMOEQ4TEg8NEhMREA8MFQ8MFQwSDA4NDQ4NDgYFDwgTDQoOCgwMDA4KDg4K"
    "DxUGFQoPDhQLEBIPACobEQkKGxAaDQgKDA8OBwsGDQ8MDxARDw0QEREICBQQExEWERgWExAOFBAWEBQQFhQRDxUWExIRDhcRDRgN"
    "FA4PDw8QDhAHBhEJFg8MEAwNDQ0QDBAPDBEYBhgLERAXDRETEQAuHRMLCx0RHQ4ICw0QDwgMBg4QDREREhEOEhMSCQkVEhUSGBMa"
    "GBURDxUSGBEWEhcWExAWFxUUEg8aEw4aDxYPEREQEg8SBwcSChgQDREODw4PEQ0SEQ0TGgcbDBMRGQ4TFRMAMiAVCwwgEh8QCQwO"
    "ERAJDQcPEg4SEhQSDxQVFAoKFxMXExsUHBoWEhEYExoSFxMaGBQSGRkXFRQRHBUPHBAYERISERQREwgHFAsaEg4TDxAQEBIOFBIO"
    "FBwIHQ0UEhsPFRgVADYiFgwNIhQiEgoNDxIRCg4IERMQFBMVExAVFhYLCxkVGRUdFh8cGBQSGRUcFBkVHBoVExocGRcWEh4WER4R"
    "GhIUExMVEhUICBULHBMOFBAREREUDxUUDxYeCB8PFhQeERYZFgA6JRgNDiUWJBQLDhEUEwoPCBIVERYWFxQRFxgXCwsbFxsXHxgh"
    "HhoVExsWHhUbFh0bFxUdHhoZFxMgGBIhExwTFRUUFxMWCQkXDB4UERYREhITFRAWFRAXIQkhEBcVIBIYGxgAQyscDxArGSoVDBAT"
    "FxYMEQkVGBMYGRsXFRocGw0NHxofGyQbJiMeGRcgGiMZHxojIBsYISIfHRsWJRwVJhUhFhkYFxoWGgoKGw4jGBMZFBUUFRkTGhkT"
    "GyYKJxIbGSUVHSAcAEswHxARMBsvGA4SFRkYDRMKFxsWHBweGxcdHx4PDyMdIx0oHionIhwZIx0nHCMdJiMeGyUnIiAeGSofFyoY"
    "JRkcGxodGR0MCx4QJxoVHBYYFxgcFR0cFR4qCysUHhwpFx8iHwAAAAACAAAAAwAAABQAAwABAAAAFAAEAFwAAAAOAAgAAgAGACAA"
    "WgBgAHoAfiAZ//8AAAAgACEAWwBhAHsgGf//AED/4AAA/9sAAOA+AAEAAAAAAAoAAAASAAAAAABbAF0AXABYADsAWQBeAFoAXwBW"
    "uAAALEu4AAlQWLEBAY5ZuAH/hbgARB25AAkAA19eLbgAASwgIEVpRLABYC24AAIsuAABKiEtuAADLCBGsAMlRlJYI1kgiiCKSWSK"
    "IEYgaGFksAQlRiBoYWRSWCNlilkvILAAU1hpILAAVFghsEBZG2kgsABUWCGwQGVZWTotuAAELCBGsAQlRlJYI4pZIEYgamFksAQl"
    "RiBqYWRSWCOKWS/9LbgABSxLILADJlBYUViwgEQbsEBEWRshISBFsMBQWLDARBshWVktuAAGLCAgRWlEsAFgICBFfWkYRLABYC24"
    "AAcsuAAGKi24AAgsSyCwAyZTWLBAG7AAWYqKILADJlNYIyGwgIqKG4ojWSCwAyZTWCMhuADAioobiiNZILADJlNYIyG4AQCKihuK"
    "I1kgsAMmU1gjIbgBQIqKG4ojWSC4AAMmU1iwAyVFuAGAUFgjIbgBgCMhG7ADJUUjISMhWRshWUQtuAAJLEtTWEVEGyEhWS0AuAAA"
    "KwC6AAEABAACKwG6AAUAAgACKwG/AAUAgABiAE8AOQAkAAAACCu/AAYAdgBiAE8AOQAdAAAACCsAvwABAHsAYgBPADkAJAAAAAgr"
    "vwACAIoAcQBPADkAJAAAAAgrvwADAHEAYgBPADkAHQAAAAgrvwAEAE8AQQAyACQAHQAAAAgrABQALQAoADEARgArAC8AAAAAAAAA"
    "qQETAfsC+AR6BX4FzgYyBpEHSAfcCDIIWgh9CLMJeQm7ClMK9QvSDH0NKg19DmcPRw+tECAQhBDhER4R3xLgE3AUxhU9Fd0WhRcg"
    "F+0YxxlrGjkbKRuWHFccyx2RHlQfbSBMITYh/SLnI2AkBCSoJZUmayasJ6EoOyilKUsp+Cr4LGMtGi1fLfMuqC7aL5wwDzDFMasy"
    "fjL0M7I0GjSvNRg1tjZQNqw3BDd0N8o4FThLOI85FTmzOeg66jvYO9gAAgA0AAAAtwISAB0AKwDTuAAsL7gAJC+4ACwQuAAR0LgA"
    "ES+4AAXcQRsABgAFABYABQAmAAUANgAFAEYABQBWAAUAZgAFAHYABQCGAAUAlgAFAKYABQC2AAUAxgAFAA1dQQUA1QAFAOUABQAC"
    "XbgADNC4AAwvQQUA2gAkAOoAJAACXUEbAAkAJAAZACQAKQAkADkAJABJACQAWQAkAGkAJAB5ACQAiQAkAJkAJACpACQAuQAkAMkA"
    "JAANXbgAJBC4ABnQuAAZL7gAJBC4AB7cuAAt3AC4ABYvuAAZL7gAIS8wMRMUDgIVFB4CFRQjIicuATU0PgI3PgEzMh4CExQGIyIm"
    "NTQ2MzIeApYSFREEBQQSAwMWCQwSFwsCBgUHCAQCIQ0KDRcFCgQODwsB4wk8SUYUFRsSDQkUBCA+ERVDS0scAgQLDxD+OgsXGhEG"
    "EwIHDgACADEBFgDLAc8ADwAkAGm6ACAAGgADK0EbAAYAIAAWACAAJgAgADYAIABGACAAVgAgAGYAIAB2ACAAhgAgAJYAIACmACAA"
    "tgAgAMYAIAANXUEFANUAIADlACAAAl24ACAQuAAI3AC6AB0AFQADK7gAHRC4AAPcMDETFAYjIi4CNTQ2MzIeAgcUDgIjIi4CNTQ2"
    "MzIWFRQeAssKBQwRCwQNEwoLBQFhAwYIBAoOCAQNDw0GAwQDAUgEESMtKgcJCh8qKhUEDg0KHiorDCMXFwkLHSAeAAIAAAAwAlEC"
    "NwCBAI0ATQC4AH8vuAAmL7gANi+4ADgvugBPAEcAAyu6AAUAOAB/ERI5ugATADgAfxESOboAWAA4AH8REjm6AIIAOAB/ERI5ugCI"
    "ADgAfxESOTAxARQOAgcyFhUUBgcOAwcOAQc+ATMyFhUUDgIHDgEHDgMjIiY1ND4CNyIOAgcOAQcGIyImNTQ+AjU0IyIOAiMiLgI1"
    "NDYzMj4CNz4BPwEOAwcuATU0PgQ3PgE3PgE3PgEzMhUUMzI2Nz4BNz4DMzIWBw4BBw4BBzc+AwJRCg4MAggRAwgGCggFAwgZDQsW"
    "DgQLDRMWCgQFAgQKEBYQCQQHCQsECxscGgoMDxQDBwYJBgcGBgs0QUQbAg8PDAoIF0RIQxcIBwMsDkROSRMIBhgmMC0nCw4pEQcI"
    "AwINBRARFCQHDAwFCA0PEQwIDWYaNxkQGghoBg4ODQIoAxwhHgYGBgQFAgICBQkJHUsoAwoECAgIBgUGAgkFDTU1KAsFBiAqLBIG"
    "CAkEIEQeBA4PCRoZEgEFFBgUAgUGBQgLDRQYDAUKCpACHykoDAYPBwYUFxgWEAQFBggDDwkGCAsMCgIDCAgOJiIYCZQGDQcnUSoY"
    "ECksLAAAAwAy/5QBfwJeAGAAbwB/AKu6ABwANgADK0EbAAYAHAAWABwAJgAcADYAHABGABwAVgAcAGYAHAB2ABwAhgAcAJYAHACm"
    "ABwAtgAcAMYAHAANXUEFANUAHADlABwAAl26AFMANgAcERI5uABTL7gADNy4ADYQuAAs0LgALC+4AFMQuABm3LgAHBC4AHLcugB3"
    "ADYAHBESObgAHBC4AIHcALgAXy+4ACkvugBrAB8AAyu6AHcAHwBrERI5MDEBFA4EFRQeAhUUBgcuAScOAwceAxUUBiMiLgIxIg4C"
    "IyImNTQ+AjU0LgI1NDYzMhYVFAYVFB4CMzI+AjEuAycuAzU0PgIzMhc+AzMyBw4DFRQeAjMyPgIDNjU0LgIjDgEHHgEzMjYBfwsS"
    "ExILCQsJCQkCFAYFFhcTAQsXEgw3IgQQDwwHEhQVCggIDhIOEBMQDgsDCAUJDAsDBBAQCwIPEREEBQcFAyIyNxQECAwaGxsOEo0I"
    "IyQbBwsOCAMVFxMLAgkKCQEMFQsFEQQPGgJGAh0pLykbAQQKDBELBg4EBRUECDM5LgMLFhgcEyAkBAQEKDEoFQEOJSMeBgMLDxML"
    "CBgIAwMGAwMLCggeIx4BCQsMBAUREQ8EEzErHQIZR0Au/wERGiISBRAQDCw2Lv7wBgQJFBALFCsWAwQPAAADADf/XQI+ApYAMAB/"
    "AIkBn7oAgwBmAAMrugBHAE0AAyu6ABcACgADK7oAAAAfAAMrQQUA2gAKAOoACgACXUEbAAkACgAZAAoAKQAKADkACgBJAAoAWQAK"
    "AGkACgB5AAoAiQAKAJkACgCpAAoAuQAKAMkACgANXbgAChC4ABLcQQUA2gAfAOoAHwACXUEbAAkAHwAZAB8AKQAfADkAHwBJAB8A"
    "WQAfAGkAHwB5AB8AiQAfAJkAHwCpAB8AuQAfAMkAHwANXbgAJ9C4ACcvuAAAELgAMdC4ADEvQRsABgBHABYARwAmAEcANgBHAEYA"
    "RwBWAEcAZgBHAHYARwCGAEcAlgBHAKYARwC2AEcAxgBHAA1dQQUA1QBHAOUARwACXbgARxC4AETQuABEL7gARxC4AG7QuABuL0Eb"
    "AAYAgwAWAIMAJgCDADYAgwBGAIMAVgCDAGYAgwB2AIMAhgCDAJYAgwCmAIMAtgCDAMYAgwANXUEFANUAgwDlAIMAAl0AuAB9L7gA"
    "Si+6ABoABQADK7oAdgBZAAMrugBrAGMAAyu6ACwAJAADK7gABRC4AA/cMDElFA4CIyIuAjU0PgIzMhYVFA4CFRQWMzI+AjU0IyIG"
    "IyImNTQ+AjMyHgIDDgEHDgUVBw4BFQYHDgEVFBYVFAYjIiY1ND4ENzQOAiMiLgInIg4CIyImNTQ+AjMyFhUUBgcyHgIzMj4EMzIW"
    "BSIGFRQzMj4CAj4NGScaDBsXDgoQFQsGEAkKCQcCDxoVDAYDDwcJCggMDAUGFBINBSBMHwUeJSkjFhoKDwcFBQcHFAUTDyEyPDcq"
    "BxghIwoRHBoaDQILEBYNGhcRGyERCRsJBgEXISMOLEIyJBwXDAsX/lELGQQDCwsHyA82NScFDBUQCRoXEAsGBw4ODggFBhggIQkF"
    "CBADBAwMCAIHDQGlNG45CThJUEUvAzYUJAERDgwYBQMTAwsTHA4VWG53a1EQAQcJCAcJBwEOEQ4YDhAlHxQQCAEOAgsNCyAxOTEg"
    "ELEWEQQNEA4AAwAx/wIBGwJkABQAWABwANW6AEoAJwADK0EbAAYASgAWAEoAJgBKADYASgBGAEoAVgBKAGYASgB2AEoAhgBKAJYA"
    "SgCmAEoAtgBKAMYASgANXUEFANUASgDlAEoAAl26AGYAJwBKERI5uABmL0EFANoAZgDqAGYAAl1BGwAJAGYAGQBmACkAZgA5AGYA"
    "SQBmAFkAZgBpAGYAeQBmAIkAZgCZAGYAqQBmALkAZgDJAGYADV24ABXcuAAA0LgAAC+4ABUQuABy3AC4AGEvugASAAgAAyu6AEcA"
    "HAADK7gAHBC4AFbcMDEBFA4CBw4BIyIuAjU0PgIzMhYTFAcOAyMiJjU0Njc0LgI1ND4CNz4BMzIVFAYjIiYjIgYHDgMHHgEzMj4C"
    "MzIWFRQGBwYVFDMyPgIzMhYDFAYHBgcOASMiLgE0NTQ+Ajc+ATMyFgEVCg4RBgIECAYIBAEMEhYLBwoGEQwmKSYNFhwMBw4QDicx"
    "LQUIGAUNBAgGBgIGEwcJGBgUBgILAwQMDQ8GCwoeDgMKBx0jIQwKC4IKBQYIAg8KBgYDBwoKAwEJDQ0FAlcEJTAzEQUMCQ0NBAcw"
    "NCkI/lgSBQMREQ0ODREXCQEECAoHEi4qHgIECQ4IEQMJBQcVFhcKAQMICQgNAxEeCAgDCQ0PDRD+/xI6GyAiBQkICwoCECcrLBYL"
    "Hh8AAAEANQFbAIQCOwAWAFm6AAUADQADK0EbAAYABQAWAAUAJgAFADYABQBGAAUAVgAFAGYABQB2AAUAhgAFAJYABQCmAAUAtgAF"
    "AMYABQANXUEFANUABQDlAAUAAl0AugAUAAgAAyswMRMUDgIVFAYjIi4CNTQ+BDMyFoQLDgsIBAsMBgIFCAwOEQoGBwIqDSEnKxgi"
    "FQ4UFQcCGSQpIxcPAAABADUAEwDMAd8AJABdugALACAAAytBGwAGAAsAFgALACYACwA2AAsARgALAFYACwBmAAsAdgALAIYACwCW"
    "AAsApgALALYACwDGAAsADV1BBQDVAAsA5QALAAJdALgAAC+6ABAAGwADKzAxEzIWFRQGBw4DFRQeAjMyNjcyFhUUDgIjIi4CNTQ+"
    "ArEDGAoCFCUcEQsTGQ4DCAQFBQwPDwIOHhoRGycqAd8EBQIKAhRBR0UZGjYsHAcBDgcFCAYDFy1DLDRlTzEAAAEAKgAKAO0BtgAg"
    "AF26AAAAEgADK0EFANoAEgDqABIAAl1BGwAJABIAGQASACkAEgA5ABIASQASAFkAEgBpABIAeQASAIkAEgCZABIAqQASALkAEgDJ"
    "ABIADV0AuAAcL7oADQAFAAMrMDE3FA4CIyImNTQ2NxYzMj4CNTQuAicmNTQ2MzIeAu0lNTwXCA4DAwMHDiwpHgoODwYDDggHGhkS"
    "5jNSOR4ECgMLBAIdN1I1FC8sIgcDBAUPGTNOAAABACEA1AFIAc4ASQCjugATACYAAyu6ADoAJgATERI5uAA6L0EFANoAOgDqADoA"
    "Al1BGwAJADoAGQA6ACkAOgA5ADoASQA6AFkAOgBpADoAeQA6AIkAOgCZADoAqQA6ALkAOgDJADoADV24AArcugAFADoAChESObgA"
    "JhC4ABjcugApACYAExESObgAChC4AEvcALgAIy+4AEcvugAFACMARxESOboAKQAjAEcREjkwMQEUDgIHHgMVFAYjIg4CBxUUHgIV"
    "FAYjIi4CJw4BByImNTQ2NyImJy4BNTQ2MzIWMzI3LgE1NDYzMh4CFz4DMzIWAUgYHhsDBhIRCxMDDhQSEgsXHRcGBAceIBsEExkO"
    "DA8iDgogCAsbDQcIHRcHAgQJEwQJCwgJBgIkLSgFBxIBvAUXGhcEAQEDBwcFBwEDBQMJCRMTEwkDCA4UFAYLKxMICxQoEgQBARQM"
    "BQYIAwcfFQwJExkZBgIhJh8PAAABADkAOwEuAZsAPwB5ugAKAB4AAytBGwAGAAoAFgAKACYACgA2AAoARgAKAFYACgBmAAoAdgAK"
    "AIYACgCWAAoApgAKALYACgDGAAoADV1BBQDVAAoA5QAKAAJduAAKELgAE9y4ABDQuAAQLwC4AA0vugAxABsAAyu4ABsQuAAY0LgA"
    "GC8wMSUUDgIHDgEHFhUUBiMiJjU0NjU0LgInIgYjIiY1NDcWMzI+AjU0LgI1ND4CMzIXHgMzNjc+ATMyFgEuCxATCBEkEAgTDgYJ"
    "BQIDAwEKHgMOFQgDBAEREw8HCQcBAwYGEwMICQcHCBgVESIFAhX9AwkIBwEEAgMmJSYsDwwDEwkCFx0dBwMIEAkDAwMEBQICJCsq"
    "CAEKCggMIjcnFQMDAgQEAAEAFv+iAIQAegAYAGG6AAAAEgADK7gAABC4AA3cQQUA2gASAOoAEgACXUEbAAkAEgAZABIAKQASADkA"
    "EgBJABIAWQASAGkAEgB5ABIAiQASAJkAEgCpABIAuQASAMkAEgANXQC6ABQABQADKzAxNxQOAiMiJjU0PgI1NC4CNTQzMh4ChBEa"
    "IQ8ICxMYEwkKCRAQFg8HIAsqKh8NAwEXICYSExMNCwsPFR0eAAABADAArADTAPMAFQALALgAEy+4AAUvMDE3FA4CIyImJy4BNTQ2"
    "MzI+AjMyFtMhKiYFEg0FAwYDBgsrKyQEBQzgChMOCQQLBAsDBAIKDAoPAAEAJgAhAGgAZwARAAsAugAPAAUAAyswMTcUDgIjIi4C"
    "NTQ+AjMyFmgMDw4BCQkFAQQICwcNF0AGCwkFCQsKAgQNDAkWAAABABz/uQEAAegAHgAPALgAAC+4ABwvuAANLzAxExYVFAYdAQ4D"
    "BwYjIiY1NDc+Azc+AzMyFvoGARcpMDkmCAIDBxwNHyEfDggSEA0EAgcB4wIKAgMBAjmMjoYyCxUCAkchVl5dKBgrIBIDAAACADAA"
    "LAFGAWwAJQA8AOW6ADgADAADK0EbAAYAOAAWADgAJgA4ADYAOABGADgAVgA4AGYAOAB2ADgAhgA4AJYAOACmADgAtgA4AMYAOAAN"
    "XUEFANUAOADlADgAAl26ABEADAA4ERI5uAARL0EFANoAEQDqABEAAl1BGwAJABEAGQARACkAEQA5ABEASQARAFkAEQBpABEAeQAR"
    "AIkAEQCZABEAqQARALkAEQDJABEADV24AADcuAARELgAFNC4ABQvuAAAELgAK9wAuAAZL7gAHC+4AB8vuAAhL7oAJgAHAAMruAAh"
    "ELgAMNy4ADPQuAAzLzAxJRQOBCMiLgI1ND4CNTQmNTQ3PgEzMhYzOgE3NjcyHgIHMj4CNTQuAiMiBiMOAxUUHgIBRhUfJyQdBhcq"
    "IBMMDQwBBAgJBgcaBQUNBwgIDS4tIJ0bKh0OEBkgDxQeEQMKCgcFEB3uKj0rGw8GFSQxHBgvKSAKAgYDBgMGBgcBAQEJGjC6Fyg1"
    "HRYgFAkGCR4hHwwPJiAWAAABACoADADkAYIAKgALALgAAy+4AB4vMDE3FAYjIiYnLgMnDgMjIiY1NDY3PgM1NDYzMh4CFRQWFx4D"
    "5BkGBA8CCw0JBwUIGhoTAgMFAwICHSEaDAIICgYDCQYEDAsIIgoMBwUnQj5AJgMREQ4QAwIJAwMZHx8JCAQMEhMGNEcgIzEhFAAB"
    "AEEAAgE3AZwAPwCFugAvABAAAytBBQDaABAA6gAQAAJdQRsACQAQABkAEAApABAAOQAQAEkAEABZABAAaQAQAHkAEACJABAAmQAQ"
    "AKkAEAC5ABAAyQAQAA1dugA2ABAALxESObgALxC4AEHcALgADS+4ACwvugA7AAMAAyu4ADsQuAAI3LoANgADADsREjkwMSUUBiMi"
    "LgIjIg4CIyImNTQ+Ajc+AzU0JiMiDgIjIicuATU0PgIzMhYVFA4EBz4DMzIeAgE3EwYJCQsREBQfGxoOEQoaIyAGBhYXEAYDBy81"
    "LwYBBQIDL0JFFg0UFiInIhgBBxYXFQYIHBwURAsMBggGFBcUGBMEMz45CwsoKR8DBwQQEhAFAwYDBBobFRAODzQ+QjcnBQQHBgQE"
    "CRAAAQA7AA8BPQF9AEMAjboADwAZAAMrQRsABgAPABYADwAmAA8ANgAPAEYADwBWAA8AZgAPAHYADwCGAA8AlgAPAKYADwC2AA8A"
    "xgAPAA1dQQUA1QAPAOUADwACXbgADxC4ACTcuAAPELgAKdy4ACQQuAAu0LgALi+4AA8QuAA43LgADxC4AEXcALoAHwAUAAMrugA/"
    "ADAAAyswMQEUDgIHBhUUFhceAxUUDgIjIi4CNTQ2Nx4BMzI+AjU0LgI1ND4CNTQjIg4CIyImNTQ+BDMyHgIBPSMqJQMMERUMHBgQ"
    "IjE5Fw4dGRAJBQwfGBApJBgqMiopMikNECYjHQcOCRQfJSIbBQcXFhEBVBEgGxEBBQYEAQgEDRUfFhcqIBMFChAMBhMFCwwNFRsP"
    "FRINERUOHBoXCgcKDAoKDAcNDAkHBAMJEAAAAgA0/7IBXQGpAEQAUwDZugA7ACYAAytBGwAGADsAFgA7ACYAOwA2ADsARgA7AFYA"
    "OwBmADsAdgA7AIYAOwCWADsApgA7ALYAOwDGADsADV1BBQDVADsA5QA7AAJduAA7ELgACNC4ADsQuABT3LgADdy4AFMQuAAc0LgA"
    "HC+4AFMQuAAt0LgALS+4ADsQuAA20LgANi+6AEgAJgA7ERI5ugBNACYAOxESOQC4ADEvuAASL7oAUAAhAAMruAAhELgAHtC4AB4v"
    "uABQELgAPdC4AD0vugBIABIAMRESOboATQASADEREjkwMSUUBgcGIg4BFRQeAhUUDgIjIi4CNTQuAic0IyIGIyIuAjU0PgQ9ATQ2"
    "MzIeAhUUHgIVFDMyPgIzMhYnNCYnBgcOARUeATMyNjcBXQsGDR4aEQQFBAIGCgkICQUBAQEBAQUDFwsFIygfFiImIhYJAwkLBgIB"
    "AgEIAxMXFAQLD5EBBBoUER0NIg0IFQjCBQ4CBgMLEAUlMTgXBg8OChEUEgEBJDM5FgoDAgsVFA4gIiEeGAgjBQQPFRQFGyMdHxgK"
    "BQUFEDMQIAgaFRIjBQUCAQIAAAEALQAvAZEBbABGAJW6ABgANwADK0EbAAYAGAAWABgAJgAYADYAGABGABgAVgAYAGYAGAB2ABgA"
    "hgAYAJYAGACmABgAtgAYAMYAGAANXUEFANUAGADlABgAAl24ABgQuAAg3LgAGBC4ACrcuAAYELgASNwAuABEL7oAJQAdAAMrugAT"
    "ADIAAyu4ACUQuAAi0LgAIi+4ADIQuAAv0LgALy8wMQEUBw4BBw4BIyImIw4BBx4BFxYzMh4CFRQOAiMiJjU0MzIWMzI+AjU0LgIj"
    "IgYjIi4CNTQ+AjMyFjM+AzMyFgGRFzBOJiMiAwIEAQUWBQIIBQUGCjAyJyEpJwYTHgYHEQgCGBsVExgXBQYMDgkYFxAYISILAwID"
    "DzM4NhEVIAFhBAgPFhEQGAMFFQgCAgEBCBQlHBEaEgkfEwQFBQsOCQYKCAQCAwkTDwcjIxsFBxQSDQUAAAIAOQAKAPQBuAAvAEAA"
    "q7gAQS+4ADAvQQUA2gAwAOoAMAACXUEbAAkAMAAZADAAKQAwADkAMABJADAAWQAwAGkAMAB5ADAAiQAwAJkAMACpADAAuQAwAMkA"
    "MAANXbgAANy4AEEQuAAW0LgAFi+4ABLQuAASL7gAMBC4ACHQuAAhL7gAFhC4ACbcuAA30LgANy+4AAAQuABC3AC4ABsvugA8AAUA"
    "Ayu6ACsAMgADK7oAJgAyACsREjkwMTcUDgIjIiYnJiMiBiMiLgI1NDY9ATQ+AjMyFhUUBgcOAxU+AzMyHgIHNCMiDgIVFB4CMzI+"
    "AvQTHCANDiIIAgIEBwQCBwYFBREfKhoREAoFFSEXDQURFBYJFBkPBSoUCxkWDggKDAUKFBEKjRQtKBoUDwUJDREQBAMTAzImX1Q5"
    "DwYGBgQRNDw/HAUNDAkPFx0IHBEXGAYFDw4LFBseAAABABIAFwFJAWkALwAbALgAKS+4ACsvuAAtL7gACy+6ACYAGwADKzAxARQO"
    "AgcOAQcOASMiJjU0PgI3LgEjMA4CIyIuAjU0NjMiFjMyNjc2MzIXHgEBSRAVGAgFAwoFEQwIBQwSFgoCBgohKywMEyAYDgsFATEg"
    "OF8UBgEDBQsSAUIJGCQ1Jxg8FwsUGAgNQUtHEgIDAwMDAggQDggGCQ0IAgQGDwAAAgA8//sBnQGpAEsAWwDhugBWABYAAyu6ACoA"
    "NAADK0EFANoANADqADQAAl1BGwAJADQAGQA0ACkANAA5ADQASQA0AFkANABpADQAeQA0AIkANACZADQAqQA0ALkANADJADQADV24"
    "ADQQuAAA3LgAFhC4AAzcQRsABgBWABYAVgAmAFYANgBWAEYAVgBWAFYAZgBWAHYAVgCGAFYAlgBWAKYAVgC2AFYAxgBWAA1dQQUA"
    "1QBWAOUAVgACXboAIAAWAFYREjm4ACAvuAA0ELgAMdC4ADEvuAAgELgAPNwAugBZABEAAyu6ACUANwADKzAxARQOBAceAxUUDgIj"
    "Ii4CNTQ+AjU0LgI1ND4CMzIeAhUUDgIjIjU0NjU0JiMiDgIVFB4CFz4BNz4DMzIWAzQuAiMiDgIVFBYzMjYBnR0tNS8iBAcPDQkN"
    "FhsNFSgeExsgGxUaFRMfKBUVKiAUBwsLBAYDJxsJGhoSEBQTAxU0IBYqIRYCAwPVBQkNCAQVFREcGhEbAWwNIiMiHRMDCSEmJA0Q"
    "GxMLChQfFRwtIRMDAx4qLxMTHhQKBQ0XEwINDwwKAwkDEg8ECxMOBR4iHQQLIRALHRkSCP7hAxwfGREYGwkRIBYAAgA1/8QBWgGp"
    "ADYASAD3ugBBAB8AAyu6AC0ANwADK0EFANoANwDqADcAAl1BGwAJADcAGQA3ACkANwA5ADcASQA3AFkANwBpADcAeQA3AIkANwCZ"
    "ADcAqQA3ALkANwDJADcADV24ADcQuAAA3LgALRC4AAXQuAAtELgACtC4AAovuAAtELgADdC6ABcANwAtERI5uAAtELgAKtC4ACov"
    "QRsABgBBABYAQQAmAEEANgBBAEYAQQBWAEEAZgBBAHYAQQCGAEEAlgBBAKYAQQC2AEEAxgBBAA1dQQUA1QBBAOUAQQACXQC4AA8v"
    "ugAkADwAAyu6AEQAHAADK7oAFwAcAEQREjkwMQEUDgIHDgIUFRQWFRQjIiY3PgM3DgMjIiY1ND4CMzIWFx4BFRQGFRQXPgE3Mh4C"
    "BzQuAiMiDgIVFBYzMj4CAVoRFxgGAQEBAxgLEwEBBwsOCAscIB4MKjgXIygRKTMRAQEDAgsPCwIKCwhdBxEcFQ8eGA8kGg0hHRQB"
    "UwsrR2dGDRAMCwcHBwUXFg0NRlRSGQYMCQY6LBooGw4cMAIHAQQHBAEGBiANBgkKLQkbGREKEBcNHRMGCQsAAAIAPABLAI0BPgAP"
    "ACEAaboAEAAaAAMruAAaELgABdxBGwAGABAAFgAQACYAEAA2ABAARgAQAFYAEABmABAAdgAQAIYAEACWABAApgAQALYAEADGABAA"
    "DV1BBQDVABAA5QAQAAJdALoAHwAIAAMruAAfELgAFdwwMTcyHgIVFAYjIiY1ND4CNxQOAiMiLgI1ND4CMzIWcAULCAUVGggRCQ0P"
    "FAwPDgEJCQUBBAgLBw0XmwwQEwYLEAoKAxMVEXwGCwkFCQsKAgQNDAkWAAIABP+wAIwBLAAVACcAdboAAAAIAAMrQRsABgAAABYA"
    "AAAmAAAANgAAAEYAAABWAAAAZgAAAHYAAACGAAAAlgAAAKYAAAC2AAAAxgAAAA1dQQUA1QAAAOUAAAACXQC6AA4ABQADK7oAJQAb"
    "AAMruAAOELgAC9C4AAsvuAAFELgAE9wwMTcUDgIjIiY1NDYzMgYzMj4CMzIWJxQOAiMiLgI1ND4CMzIWjAwaKh8KDw8IBAEDGxQK"
    "ChEOCRYMDw4BCQkFAQQICwcNF0AWMisdCwwLCQMrNCsbvgYLCQUJCwoCBA0MCRYAAQA0AD4BygFzADQANwC4AB0vugAvAAYAAyu4"
    "AAYQuAAD0LgAAy+4AC8QuAAJ3LgADtC4AA4vuAAvELgAMtC4ADIvMDElFAYjIgYjIiYjKgEGIiMiLgI1ND4CNz4DMzIWFRQHDgMH"
    "HgMzMhYXMjYzMhYByg0KAw0DLGM5AgYMFREGIyQdEBshEgchJiQLBQkEDiouLxMBEBMSAwh9cAMOAwsMUgUNAhIBBQsSDQkWHSEU"
    "BywtJAkFBwQaOjkzEwEEAwMMCAUVAAACADEAbgFZASwAGgA0ACcAuAATL7gAGC+6ACsAIgADK7gAExC4AAPcuAArELgAKNC4ACgv"
    "MDEBFAYjIg4EIyImNTQ2Nz4BNz4CMjcyFgcUDgQjIiY1NDYzMhYzMj4EMzIWAVkSBQYoNjoyIQEFCQYCB0hRExcTEw8FCxoiNT02"
    "JgMRCgYEBQcEAx8rMi0iBgsVARoICAQHCAcECgYFBwIEEwYBAQECDmUFDxARDggNDwsHBgcKDQoHBAABADcANAGkAaUAIAAVALgA"
    "Gy+4AAgvugASAAgAGxESOTAxJRYGBw4DIyImNTQ+BDcuAScuATU0NjcyHgIXAZcNMD0jSEE0DQsIIjRBPjMOPnA4BAYJCAQdJCYO"
    "lwwUCwYTEg0OBQcREBANCgIzejMDFAQGCgIZJCYNAAIAQP/tAWACFgAwAEAAz7gAQS+4ABwvQQUA2gAcAOoAHAACXUEbAAkAHAAZ"
    "ABwAKQAcADkAHABJABwAWQAcAGkAHAB5ABwAiQAcAJkAHACpABwAuQAcAMkAHAANXbgAANy4AEEQuAAS0LgAEi+4AAfcQRsABgAH"
    "ABYABwAmAAcANgAHAEYABwBWAAcAZgAHAHYABwCGAAcAlgAHAKYABwC2AAcAxgAHAA1dQQUA1QAHAOUABwACXbgAN9C4ADcvuAAA"
    "ELgAQtwAuAA0L7oALAAhAAMrugANADwAAyswMQEUDgQVFBYXDgEjIi4CNTQ+Ajc+AzU0LgIjIgYjIiY1ND4CMzIeAgMUBiMiJjU0"
    "PgIzMh4CAWAeLDQsHgUFBQoIBwsIBQwZJBgSJR0TERwmFS81EAgQJC8rBx84KxmDGAoJGAEFCAcDDxAMAbASJykqKSYQCxkICQoM"
    "EhQIFx8bHBIOIB8dDAoUDwkOCQkMEAgDEhwl/kMMDRMJAwsMCQkMDQAAAgAs/74B8gH0ADsAbADnugBKAGAAAyu6AC8AEgADK0Eb"
    "AAYALwAWAC8AJgAvADYALwBGAC8AVgAvAGYALwB2AC8AhgAvAJYALwCmAC8AtgAvAMYALwANXUEFANUALwDlAC8AAl24AC8QuAAa"
    "0LgAGi9BGwAGAEoAFgBKACYASgA2AEoARgBKAFYASgBmAEoAdgBKAIYASgCWAEoApgBKALYASgDGAEoADV1BBQDVAEoA5QBKAAJd"
    "ALoATwBbAAMrugBnAEMAAyu6ABcADwADK7gADxC4AAXQuAAFL7gADxC4AArcuAAPELgAKty4AAoQuAA00DAxJRQOAiMiLgInDgMj"
    "IiY1ND4CMzIWFRQGBw4DFRQWFz4DMzIeAhUUHgIzMj4CNx4BJxQjIicuASMiDgQVFB4CMzI+AjMyFRQOAiMiLgI1ND4EMzIeAhUB"
    "8h8qLg8HFRUVBwQNDxAHERMWHiELCA4LAwkWEw4BAggLCgsHCg4IAwkMDQQSJCEeDAIIDgICAgsuIxhARUI1IAwcMSYZKh8UBAca"
    "Jy0SHTouHSM6SUtHGhIlHRL5ESsnGwgMDwYGEA8KIg4UNzMkCwcDCQMJHyIgCQMIAgMbHhgMERAEBQwMCBEbIxEBBroEAggTGi8/"
    "S1MrFzcwIAsMCwgOFhAJFS9JNDVhU0MvGgYMDwkAAAIAN/+1AWMClABJAGcADwC4ACkvuAAGL7gACC8wMQUWFBUUBiMiJy4DJw4B"
    "BwYHDgMjIiY1ND4CNz4DNz4DMzIeAhceAxceAzMyNjMyFRQOAhUUHwEeAycyPgI1NC4CJy4DMTAOAh0BFA4EFRQBYgEJDQwEBhQW"
    "FQgLJhQXGQkJBwsMCAwKDAwCAQsMDAIQCQUMEwULCgYBAQMDAwEDDQ4MAwQNBggICQcJEAIODwzeBiAiGgcJCgQCBgYEBgcFBQgJ"
    "CAUsBAcCCggEBjJETiMFCwUFBis9JxMSEglCUVAXDDY5LgMlTkEpEBYVBgYkKykLIVJIMQQICAoIBgQIITsIJikj4QcKCgMDGScy"
    "HBI+PSwdIx8CHAIfLzcyJwcEAAH/6//qAgQCqgCOATi6AEsAbwADK7oAAAAcAAMrugB+AFgAAytBBQDaABwA6gAcAAJdQQ0ACQAc"
    "ABkAHAApABwAOQAcAEkAHABZABwABl1BDwBpABwAeQAcAIkAHACZABwAqQAcALkAHADJABwAB11BGwAGAEsAFgBLACYASwA2AEsA"
    "RgBLAFYASwBmAEsAdgBLAIYASwCWAEsApgBLALYASwDGAEsADV1BBQDVAEsA5QBLAAJduABLELgAOdy4ADzQuAA8L7gAORC4AD/Q"
    "uAA/L7gASxC4AEfQuABHL0EFANoAWADqAFgAAl1BGwAJAFgAGQBYACkAWAA5AFgASQBYAFkAWABpAFgAeQBYAIkAWACZAFgAqQBY"
    "ALkAWADJAFgADV26AIUAbwAAERI5ALgALy+6AHkAWgADK7oAigAfAAMrMDEBFA4CBw4DDwEOASMiJjU0Njc+ATc+AzU0JiMiDgIj"
    "HgEXFhczHgEVFCMiLgInLgM1NDY1NCY1NDYzFjIeAR0BFAYVFBYzMj4CNz4DNTQjIg4CBw4DBwYVFBYVFAYjIiY1ND4CNz4DMzIe"
    "AhUUDgQHPgMzMh4CAgQYJCoREjAtIgQdBQ0EBwgXDw8sJhM2MCIrJyhYSzYGAwkFBQYEAgwMBg8PCwIJEQ0HBwUDBwcNCgYBAgID"
    "JTQ9HAsmJRsGCDRCRhscOC0dAQIDCAUIGCAzPh4eR0U+FAgUEgwgNEFBPBQLMjs8FwcuMigBLRoyLCUNDiAcFwQXBAIPCAYfCwsW"
    "GAwnLTEXCRMYHBgXQx8kJwomCxAWHh0GIVZXTRkHCgUFBQYDBwIFDA0GAgUCERQdLDYZCiUqJQoKDhceEBMuKR0CAgICBwIDBAcQ"
    "DiowLxQTIxoPBAgNCRs5Ojs3MxUEExMOAg4fAAEAL//9Ad0B3wAyAF26ACMADAADK0EbAAYAIwAWACMAJgAjADYAIwBGACMAVgAj"
    "AGYAIwB2ACMAhgAjAJYAIwCmACMAtgAjAMYAIwANXUEFANUAIwDlACMAAl0AuAATL7oAKAAKAAMrMDElFA4CBw4DIyI1ND4EMzIW"
    "FQ4BBw4BBwYHDgMVFB4CMzI+Ajc+ATMyFgHdDxYaCxs5PUIkbRIcJignEQsLARoOAgoFBgYEGx4YDxUXCSVTTEASBAkECAzlDh4e"
    "GwoYKyIUcAtAUlpLMA4IBicUAw4HCAkHOUtRHhEUCgMhNkcmBwQWAAAB/3L/sAGUAgYAVABdugAAAB8AAytBBQDaAB8A6gAfAAJd"
    "QRsACQAfABkAHwApAB8AOQAfAEkAHwBZAB8AaQAfAHkAHwCJAB8AmQAfAKkAHwC5AB8AyQAfAA1dALgACi+6AE4AQQADKzAxARQO"
    "AgcOAyMiJjU0NjMyFhUUBh0BPgE3PgM1NC4CJx4DFx4BFx4DFRQGIyIuAicuAScwJiImIyIOAiMiJjU0PgIzMh4EAZQYLDsjJWJj"
    "WBsSERAICAcBJn9YJko7JDFLWCYBBAgLBwgFAQEFAwMHBQwJBwoOFBACCQ8TCBEcEw0CBxkZJCoSHlBVU0IoASwiPjo3Ghw0KRgJ"
    "EAseCgYDBAECBCcwFTlBRyIYMy0hBgUnNDsZHBsJCh8hHQgJFBEpQjBDdyMBAQ0QDQcKDRsVDRAcKDA4AAEAHP/7AU8CGABTAGu6"
    "AAsAKQADK7gACxC4AADcuAAD0LgAAy+4AAAQuAAZ0LgACxC4ACHcuAAk0LgAJC+6ADAACwAAERI5uAALELgAM9C4ADMvuAAAELgA"
    "Q9C4AEMvugBOAAsAABESOQC4AEAvugARAB4AAyswMQEeARUUDgIHFAYdARQeAjMyPgI3HgEVFA4CIyImNTQ2NTQuAjU0Nj8BPgE3"
    "IiY1ND4CMzIWMzI+AjMyFhUUBgcOAQcOAwc3PgEzMgFLAQIySlIgBA4dKhwMIyEaAwwFGSUpEFZOBAgJBwwICgkZEwgSISsqCQQD"
    "BAgZHBkICQkUCBw9GgocGhUDEU1hGwUBYQIBAgYhKSkNAhYDExctJBYJERgPAQwCGiUXC2BOBBwFAQMECQgICgQGJkckBAwOIh4V"
    "AwYIBgwHCAcCBRkPCyk0OBkIJSoAAAEAKf/zAWQCPQBMAGm6ACIAOQADK0EbAAYAIgAWACIAJgAiADYAIgBGACIAVgAiAGYAIgB2"
    "ACIAhgAiAJYAIgCmACIAtgAiAMYAIgANXUEFANUAIgDlACIAAl0AuAAsL7oASgAIAAMruAAIELgABdC4AAUvMDEBFAYHBgciJiMi"
    "DgIHFx4BMz4FMzIWFRQOBBUUHgIXFhUUBiMiLgQjIgYjIiY1ND4CNyc0NjMyFjM+AzMyFgFkBgMEBQgMCAtBRjcBDAUHAQIXIikm"
    "IAkHCxwqMSocBw0RCgIQBggRDg0JBgEDFgwJDQoOEAYcBgoCCAIDLkNNIQ0eAhkEBAICAQIZJioQRBoqAQ8TFhIMBggGFhodGRUF"
    "BTVAPAwCBAYPHi40Lh4HDwgIDAoIBL8IEQkCJSsjFgABAC7/9gG3Ao0ASwDLuABML7gAMi9BBQDaADIA6gAyAAJdQRsACQAyABkA"
    "MgApADIAOQAyAEkAMgBZADIAaQAyAHkAMgCJADIAmQAyAKkAMgC5ADIAyQAyAA1duAAA3LgATBC4AA3QuAANL7gAKNxBGwAGACgA"
    "FgAoACYAKAA2ACgARgAoAFYAKABmACgAdgAoAIYAKACWACgApgAoALYAKADGACgADV1BBQDVACgA5QAoAAJduAAAELgATdwAugAt"
    "AAgAAyu6ABUAHgADK7oARwA1AAMrMDElFA4CBw4BIyIuAjU0Njc+AzMyFhUUBiMiJiMiDgIHDgMVFB4CMzI+AjU0JiMiBgcOAQcO"
    "AQ8BIiY1ND4CMzIeAgG3BREeGB1OMB47LRwwKxwwLi4aFB0GBggHEBs0LSEHDB0aEhMgKxghRTcjJBYOCwUHDA8YGwYIBhUrNjIG"
    "HicXCuoUJCUqGyAyFCg8KECNUTVRNxwPFgcLCTJBQA8ZREhDFhwrHg8gNEQjIy4JBwsOBQgHAgIRBRIhGxAYJi0AAAEAO//xAU0C"
    "QwBYAMG6AEMALwADK7oAUgBMAAMruABSELgACdy4AFIQuAAR0LgAES+4AEMQuAAZ0LgAGS+4AEMQuAAy3LgAKtC4ACovuAAyELgA"
    "NdC4ADUvuAAyELgAOtBBBQDaAEwA6gBMAAJdQRsACQBMABkATAApAEwAOQBMAEkATABZAEwAaQBMAHkATACJAEwAmQBMAKkATAC5"
    "AEwAyQBMAA1duABMELgASdC4AEkvuABSELgAVdC4AFUvALgAIi+4AD0vuABPLzAxARQOAgcXHgEVFAYjIi4CNTQuAicOAQcVFB4C"
    "FRQGIyIuAicuASciLgI1NDY3JjQ1PAI2NT4BMzIeAh0BMj4CNycuATU0NjMyFhceAR8BMhYBTQkLDAMHBgkLDgcLBwMCBAQBEToq"
    "BAUEBAcMDQYDAQQFAgQMDAgWDQEBAQgJBwoGAwkeIB8KFwEBCwsOBgEBAgIXDBkBHQUGBAUDLydKIRopIy0tCgcfIx8IAQcLDBY1"
    "NzcZCg0YISQMGkUkBQcIBQwPBQkVGgsrN0IiCBcLEBEG7wIDBALSBxAFFBkaGRAfD6kDAAABAAX/+QIAAfYAWQBZugBNADcAAytB"
    "GwAGAE0AFgBNACYATQA2AE0ARgBNAFYATQBmAE0AdgBNAIYATQCWAE0ApgBNALYATQDGAE0ADV1BBQDVAE0A5QBNAAJdALgAQy+4"
    "ABovMDElFAcOAwccAR8BFAYjIi4CJyIOBCMiNTQ2Nz4FNTQmLwEuAScmIyIOAiMiJjU0PgQzMj4CMzIVFA8BDgMVFB4CFzc2Nz4B"
    "MzICABcXPTgrBQEDBQgJBwUDBAIcKzUyLAwbDwoCIzI5MR8JBAYOEAUCAwUqMCkEBw0aJy8rHwUIGh4fDA0EHQsZFQ0LDxIGswYG"
    "BQoECY8TCQkTDw0DAgYDGAkKCw8QBAgMDwwIEQ0MAwEICw4MCgIGIA4UQII/AhQXFAwGCBUXFREKBggGCQUDCAMHCQsGGVFdYCou"
    "AQICAgAAAf+5/+4BPgJWAEgA17gASS+4ABovQQUA2gAaAOoAGgACXUEbAAkAGgAZABoAKQAaADkAGgBJABoAWQAaAGkAGgB5ABoA"
    "iQAaAJkAGgCpABoAuQAaAMkAGgANXbgAANy4AEkQuAAI0LgACC+4ABDcQRsABgAQABYAEAAmABAANgAQAEYAEABWABAAZgAQAHYA"
    "EACGABAAlgAQAKYAEAC2ABAAxgAQAA1dQQUA1QAQAOUAEAACXbgACBC4ACfQuAAnL7gAGhC4ADbQuAA2L7gAABC4AErcALgANi+6"
    "ABUAAwADKzAxJRQGIyIuAjU0PgIzMhYVFB4CMzI+AjU0LgInLgEnDgMHDgMjIiY1ND4EMzIWFRQOAg8BHgMXHgMBPjI7FDczIwMG"
    "CQUKAxkkKRANGxYNBQ8cFi8cAQgUFRQHFSIaEgYPBjJMWU42AwcDHScqDQsFCAkNDBYqIRNHNiMLFiAVARMVEQsNEhwUCgMKEg8N"
    "GyxFN3RzBAEICQgDCBUTDRwKCx0eHRYOCAMGEBIQBQQIDhYjHDZsXUcAAAEAKP/eAccCFABPAQW4AFAvuAAXL0EFANoAFwDqABcA"
    "Al1BGwAJABcAGQAXACkAFwA5ABcASQAXAFkAFwBpABcAeQAXAIkAFwCZABcAqQAXALkAFwDJABcADV24AAjQuAAIL7gAFxC4AEbc"
    "uAAO0LgADi+4ABcQuAAU0LgAFC+4ABcQuAAa0LgAGi+4AFAQuAAi0LgAIi+4ACvcQRsABgArABYAKwAmACsANgArAEYAKwBWACsA"
    "ZgArAHYAKwCGACsAlgArAKYAKwC2ACsAxgArAA1dQQUA1QArAOUAKwACXbgAKNC4ACgvugAwACIADhESOQC4ABEvuAAlL7oACAAR"
    "ACUREjm6ADAAEQAlERI5MDElFAYjIi4CJx4BFx4BFRQGIyImNTwBNzQmJy4BJy4DNTQ2MzIWFRQGFRQWFxYXPgM3PgEzMhYVFAYH"
    "DgEHDgMVFB4EMzIWAccbFhNRWlETAgoGCxMJDwwKAQICEBsMAwcGBA4KCQwBBgQEBgwdICAPChkLCBQCAQUNBRAoIxgmOEM6KQIX"
    "DYcKDQgSGxMIGxAcOREgIRQOAQgTCBAGJ08wCh8zSzYqLRsMISQIHz0aHhsZOTk4GREYDQsDBwIIEAgXOjkyDxAYEQsHAwcAAAEA"
    "Jf/SAXICGwAvAFm6AB0AEAADK0EbAAYAHQAWAB0AJgAdADYAHQBGAB0AVgAdAGYAHQB2AB0AhgAdAJYAHQCmAB0AtgAdAMYAHQAN"
    "XUEFANUAHQDlAB0AAl0AuAAVL7gACS8wMSUUBw4FIyIuBDU0PgIzMhYVFA4CFRQeBDMyPgI3PgMzMgFyBgksNTowIQEIExIQDQcN"
    "EQ4BCAoICQcHDA8QDgYBGCQrFgobGBMCEEwHBAYWGBoUDSQ9UVpdK0BIJAkOBwQUJDgoJE5MRDQfCg8PBgMHBgQAAQA7/5ECEAJk"
    "AFIAp7oATABBAAMrQQUA2gBBAOoAQQACXUEbAAkAQQAZAEEAKQBBADkAQQBJAEEAWQBBAGkAQQB5AEEAiQBBAJkAQQCpAEEAuQBB"
    "AMkAQQANXboADwBBAEwREjm4AEEQuAA+0LgAPi+4AEwQuABJ0LgASS+4AEwQuABU3AC4AEQvuAAKL7oAOQAkAAMrugAPAAoARBES"
    "ObgAORC4ABTcugAZAAoARBESOTAxBRYXHgEVFA4CIyIuAicOAyMiLgInHgEXHgMVFAYjIi4ENTQ2NzU0NjMyHgQzMj4CNzQmNTQ2"
    "MzIeAhUUBhUUHgQCBwICAgMKDQwBBiAlJgwCCxYjGxMwLSUJBBMUAgUFAxQJBRASEg8KBQUPDAoaHyIhHw4NGBUQBQILEAkLBAED"
    "ChEXGxs2BgUFDAUHCQYCSYS2bRc9NiUoNzkSLHxFBwcICQkNDB8yPTw1EBoUBT0ODyI0PDQiMVBmNQYPCQwcCg8PBQglJiFXYWdi"
    "VwAB////4AHZAqYATgAVALgAEy+4AEUvugALABMARRESOTAxJRQGIyImJy4DJx4DFRQGIyIuBC8BLgM1NDYzMhYzNzIeBBceAxcW"
    "MzI0NTQuBCcuATU0NjMyHgIXHgMB2RILAggCKl5gXSkNLCkeEwoGDhEREA4EGwkSDwkGCAUEAgwFGSEmJyMOFiwtMh4BBAIQHSYr"
    "LxYGBRMIDB4iIxEUIxsRJwoQBQIoTlJaNTZ5ak0KDA8ZKDExKw5RGjcwJAYLFwUFGSgyMCoMFCQlKhsBCgcOSWFvZ1QXBhgIBxEw"
    "TWAxOnFiTgAAAgAyABgBawHkACIAOwDnuAA8L7gAIy9BBQDaACMA6gAjAAJdQRsACQAjABkAIwApACMAOQAjAEkAIwBZACMAaQAj"
    "AHkAIwCJACMAmQAjAKkAIwC5ACMAyQAjAA1duAAD3LgAANC4AAAvuAA8ELgADdC4AA0vuAAy3EEbAAYAMgAWADIAJgAyADYAMgBG"
    "ADIAVgAyAGYAMgB2ADIAhgAyAJYAMgCmADIAtgAyAMYAMgANXUEFANUAMgDlADIAAl24AAMQuAA93AC4ABgvuAAeL7oANwAIAAMr"
    "uAAeELgAG9C4ABsvuAAeELgALdy4ACjQuAAoLzAxAR4BFRQOAiMiLgI1NDY3NCY1ND4CMzIWMzI2MzIeAgc0LgIjIi4CIyIOAhUU"
    "HgIzMj4CAWgCAQ0fMyckQDIdDw4HExsbBwQTDwUKBhUxKx8jECAtHAILDgwBEBcPCAwfNCgbIhMIAQINEAgZRD0rKUFRKDpTHwMG"
    "BQUQDwsIAic+T08TR0U0AQEBHjA+Hws/QzQhMDMAAf/w/80BOQJIAEMAz7oAHwA4AAMrugAAACgAAytBGwAGAB8AFgAfACYAHwA2"
    "AB8ARgAfAFYAHwBmAB8AdgAfAIYAHwCWAB8ApgAfALYAHwDGAB8ADV1BBQDVAB8A5QAfAAJduAAfELgAGdy4AA/cugAKABkADxES"
    "OboAIgAZAA8REjlBBQDaACgA6gAoAAJdQRsACQAoABkAKAApACgAOQAoAEkAKABZACgAaQAoAHkAKACJACgAmQAoAKkAKAC5ACgA"
    "yQAoAA1dALgAEi+4ABQvugA/AC0AAyswMQEUDgIHBiMiJiMeAxUUBiMiJy4DNTQ2MzIWFRQWFzc+AzU0LgIjIg4CBw4BIyImNTQ+"
    "BDMyHgIBOR8nJQYFEQICAgccHBUVCAQCCjY5LAcRCggiFREaJhgLBQsQDBBBRDgGAQQCBxAgMTw4LQoQHRQMAdpBYks7GxIBESss"
    "Kg8IDwUkUmaAUSIvDAdbiiYaKD07PikLGhUOEh4lEwIGFggSIhwXDwkSHigAAgAx//wB3AJIADUAYgEpugBNABIAAyu6ADYAWQAD"
    "K7oAJgBAAAMrugAeABIAJhESOUEbAAYANgAWADYAJgA2ADYANgBGADYAVgA2AGYANgB2ADYAhgA2AJYANgCmADYAtgA2AMYANgAN"
    "XUEFANUANgDlADYAAl1BBQDaAEAA6gBAAAJdQRsACQBAABkAQAApAEAAOQBAAEkAQABZAEAAaQBAAHkAQACJAEAAmQBAAKkAQAC5"
    "AEAAyQBAAA1dQRsABgBNABYATQAmAE0ANgBNAEYATQBWAE0AZgBNAHYATQCGAE0AlgBNAKYATQC2AE0AxgBNAA1dQQUA1QBNAOUA"
    "TQACXbgAJhC4AGTcALoAUgANAAMrugAXAEUAAyu6AB4ARQAXERI5uABFELgAIdy4AA0QuAAs3DAxJRQOAiMiLgInDgEjIi4CNTQ+"
    "AjMyFhUUBg8BPgEzMh4CFRQGBx4BMzI+Ajc2MzIWJxQeAhc+AzU0LgIjIgYHDgMVFB4CMzI3LgM1ND4CMzIeAgHcEx8oFQkVEg4C"
    "DSIUJkQyHQ0WIBMEGAYDCgweERg8MyMVFQMdBxAYEQsDBQQJEe0MERQJCA8LBh0qMRUWIRQJCwgDGiozGRQNCRoYEQEFCQgHCQYD"
    "YBAgGhAFBgYCDBEyVG48K2RVOAcHAwUCCgMGMk5hME1oKgUGDBITBwwNZBMqJBkBDC02OhoqV0YtCAkbLjA1ITNeSCoKCSEnKRMG"
    "FRQPDA8QAAIAIf+7AlACDgA7AFUA17oASQAfAAMrugApADwAAyu6AAoAHwApERI5QQUA2gA8AOoAPAACXUEbAAkAPAAZADwAKQA8"
    "ADkAPABJADwAWQA8AGkAPAB5ADwAiQA8AJkAPACpADwAuQA8AMkAPAANXUEbAAYASQAWAEkAJgBJADYASQBGAEkAVgBJAGYASQB2"
    "AEkAhgBJAJYASQCmAEkAtgBJAMYASQANXUEFANUASQDlAEkAAl24AEkQuABM0LgATC+6AFEAHwApERI5uAApELgAV9wAuAADL7gA"
    "BS+6ACQAQQADKzAxBRQGIyInLgMnHgMVFAYjIi4ELwE0NjcmNTQ+AjMyHgIVFA4EFRQeBDMyHgIDNC4CIyIOAgcOARUUFhUUHgIX"
    "PgMCUAoJBQYkYGVgJAYMCQYMBgwbHBsWEAMsAwYEQFtkIwooJx0rQEpAKyEyOzUnBA1AQzTBDhcbDRQ4OTALFSgGDBATCClfUDUu"
    "BxADERUQEw8NEAwLCQgIHi45Ni0MsAMKBQgJHC8hEgMMGRYVNjw/PzsZEx0WEAoFBg8YAeoHCwcDDBISBgwdDgIEBQYxPTwSOldD"
    "MwAAAQAu//QBuQIIAE8A/boARgAfAAMrugAsADsAAyu6AAAAFwADK0EFANoAFwDqABcAAl1BGwAJABcAGQAXACkAFwA5ABcASQAX"
    "AFkAFwBpABcAeQAXAIkAFwCZABcAqQAXALkAFwDJABcADV1BBQDaADsA6gA7AAJdQRsACQA7ABkAOwApADsAOQA7AEkAOwBZADsA"
    "aQA7AHkAOwCJADsAmQA7AKkAOwC5ADsAyQA7AA1dQRsABgBGABYARgAmAEYANgBGAEYARgBWAEYAZgBGAHYARgCGAEYAlgBGAKYA"
    "RgC2AEYAxgBGAA1dQQUA1QBGAOUARgACXQC6ABIACAADK7oAKQA+AAMrMDElFAYHDgMjIiY1NDY3Fx4BMzI+AjU0JicuAzU0PgI3"
    "PgMzMhYVFA4CBw4BIyI1ND4CNTQmIyIGBw4DFRQeAhceAwG5IB8IHCImEC0uEAYLBRIUEzYxI0VKJko7JBwpLA8MKzExERQOCAoJ"
    "AgQKAgQDBQMEDg4wGRszKBkhMz4eGTw0JJEtMxYFDgwIEw0OEgEIBQsNGygaFycHAw0XIxoZLiceCgcXFQ8WFBEmJBsECQYFAxEY"
    "HA4WFA8LDCYoJQsMFRAMAwMKFiUAAf/F/8wCUAI2AGIAgboAIAApAAMrQQUA2gApAOoAKQACXUEbAAkAKQAZACkAKQApADkAKQBJ"
    "ACkAWQApAGkAKQB5ACkAiQApAJkAKQCpACkAuQApAMkAKQANXbgAKRC4ACXQuAAlL7gAIBC4AGTcALgAYC+4ACMvugBFADwAAyu4"
    "AEUQuABC0LgAQi8wMQEUBiMiDgIHIg4CBw4BBw4BBwYHFx4DFx4DFRQGIyI9ATQ2NTQuBCcuAycmJw4DIyImJzQ2MzIWMzI+Ajcy"
    "Njc2MzQ2MzIWFz4DPwE+AzMeAQJQCwUJJy0rDQQZHx8JCyoRBgoDBAM2Aw4TFQgFDAoHEA0MAQwSFRMOAgMJDA0GDxIFN0Q+CxkO"
    "AQgHCAkHAiUzNxUFCwUFBQcECg0FBx0hHwt1DycmHAUJDgIlBwkEBQUCAgMEAQIKBQICAQEBvwkoMDQWDSYnIAYOHxEHAwgFCCcx"
    "NzEjBggeJisVMToBBwgHEAwIEQUEBgYCAQEBAxUPAwEHBgUBBwEDBAMBCgACADD/vwG4AcwASwBbANm6ACAAGgADK7oAUQAvAAMr"
    "QRsABgAgABYAIAAmACAANgAgAEYAIABWACAAZgAgAHYAIACGACAAlgAgAKYAIAC2ACAAxgAgAA1dQQUA1QAgAOUAIAACXUEFANoA"
    "LwDqAC8AAl1BGwAJAC8AGQAvACkALwA5AC8ASQAvAFkALwBpAC8AeQAvAIkALwCZAC8AqQAvALkALwDJAC8ADV24AC8QuABC3LoA"
    "VgAvAEIREjkAuAA0L7gAAy+4AAUvugAlABAAAyu6AFEAAwA0ERI5ugBWAAMANBESOTAxBRQGIyInLgEnJi8BDgMjIi4CJy4DNTQ2"
    "MzIWFRQeAjMyPgI3LgM1ND4CMzIeAhUUBhUUFhceAR0BFBYXHgEXHgEDLgMxFB4CFzQ3NDY1AbgMCAYKBRMLDA4yAg4VHBALHyAf"
    "Cw4TCwQHFAgJEB4tHg0UDQYBBg0KBgEGDAsGCwcEBAUDBgsRHhQjCwcKmQEEBQMBAwQDAQEuDAcCARELDA85AxMVEA0YIhUbOzw7"
    "GiUgCwY4c188ExoYBg4vODwcKzcfCwcICAEEBQQIHhAgUjYqCDEvICYLBgsBSwYSEgwLHx8dCgcHBg8IAAABABT/8QEnAjwAMQBj"
    "ugAAAB8AAytBBQDaAB8A6gAfAAJdQRsACQAfABkAHwApAB8AOQAfAEkAHwBZAB8AaQAfAHkAHwCJAB8AmQAfAKkAHwC5AB8AyQAf"
    "AA1dALgAKC+4AAUvugAcAAUAKBESOTAxJRQOAiMiLgInLgM1NDYzMh4CFx4DFz4BNTQuAi8BNDYzMh4CFx4DAScIDBAHCyowLQ0R"
    "GxMKDwYJCAYICQolLC0TBgYGCw4HHxQJDQoDAQUKExAKdw0tLCAnNjoUGjYyKw8NEg0XIBQYP0A4DxE4HBpFSUcdcwoNCxYhFS9r"
    "ZVYAAAEAAQAeAgcCkgBUAGW6AAAAPgADK0EFANoAPgDqAD4AAl1BGwAJAD4AGQA+ACkAPgA5AD4ASQA+AFkAPgBpAD4AeQA+AIkA"
    "PgCZAD4AqQA+ALkAPgDJAD4ADV0AuABLL7oAOwADAAMrugAiAA0AAyswMSUUBiMiLgInDgMjIi4CJy4BNTQ2MzIWFx4FMzI+AjUu"
    "ATU0NjMyFhcyNjMyFhceAzMyNjU0LgInLgM1NDYzMh4CFx4DAgclLR8/PDcWAggMDwgNHx8dCx0QBAcLCwIFERUXFhQHBwcEAQUF"
    "DQYEAwMDBAMCBQMNMDxGJA0WER0mFBEfFw4ZDggUFhYLECgjGHAiMBYkMBoJIiIZGis4HlNfBAYKDQoVNzo3LBsXHhwFCRgIDRIC"
    "AQEDByJIOiYRDipYXF8yKjEdEw4REB8xPB4sZWVeAAAB/9QAIAGXAn4AQgCVugA5AB8AAytBGwAGADkAFgA5ACYAOQA2ADkARgA5"
    "AFYAOQBmADkAdgA5AIYAOQCWADkApgA5ALYAOQDGADkADV1BBQDVADkA5QA5AAJduAA5ELgACNC4AAgvuAA5ELgAKty4ABjQuAAY"
    "L7gAKhC4ACfQuAAnLwC4AAMvuAAxL7oACAADADEREjm6ACcAAwAxERI5MDElFAYjIi4CJx4DFRQGIyImJy4DJy4FNTQ2MzIeAhc2"
    "Jjc0PgQzMhYVFA4CFRwBFx4FAZcNBQIxQ0QVAQQEAw0OCgUCAwYEAwEFHicrJBgQCQgfKjAYAgEBAgQHDRENCAQJCgkCBCYzOTAf"
    "LwsELDw8EA4nJR0GDxYFCw8zOTYRBiQyOjYsCwgXNEZJFhMiEAgqNTgvHhgEJURHUDEDBgUJJC0yMSkAAf/3/3IBPQK0AFIA/boA"
    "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"
    "ETxKUUo+EiQdGCkQJj4AAQAtACUBSAFnACkAXboAIAANAAMrQRsABgAgABYAIAAmACAANgAgAEYAIABWACAAZgAgAHYAIACGACAA"
    "lgAgAKYAIAC2ACAAxgAgAA1dQQUA1QAgAOUAIAACXQC4ABUvugAjAAgAAyswMSUUBgcOAyMiLgI1NDY3PgMzMhYVFA4CBw4BFRQW"
    "MzI+AjMyAUgGAwIhMT0cESMeEyAQBxcWEwQJDwkQFgwYFycVJjsqGgYLtgoVBwMjJh8MGygdME4XCxcTDAoFCAsNFREhRRoaHyIq"
    "IgACACoAQwFDAsoARgBUAGW6AE8AGQADK0EbAAYATwAWAE8AJgBPADYATwBGAE8AVgBPAGYATwB2AE8AhgBPAJYATwCmAE8AtgBP"
    "AMYATwANXUEFANUATwDlAE8AAl0AuAA1L7oAUgAUAAMrugAeAEwAAyswMSUUBgcUFhUUIyIGByInJic0DgIjIi4CNTQ+AjMyHgIx"
    "JicuAzUuAycuATU0NjMyHgIXHgMXHgMXHgEHLgMjIgYVFBYzMjYBQwkBCQgKCQsGBwQDCxkrIRwqGw0LFB4UEyYeEw4LBQkIBQEC"
    "AgIBAwkKCAYKCAcDAQoKCgIFERISBwIMSAEXIysUERUtHBg0oQUJBQsUDg0FAgsFBwEKDQsZKDMaGCshFBgcF04/GzUqHQMGHyIc"
    "BAoeAgUPAgoVEwo4QjwOJllSPwsEAxkDLTUqNCImLhAAAAEAMAAbAT8BfAA5AL+6AC0ADgADK7oAGAAgAAMrQRsABgAYABYAGAAm"
    "ABgANgAYAEYAGABWABgAZgAYAHYAGACGABgAlgAYAKYAGAC2ABgAxgAYAA1dQQUA1QAYAOUAGAACXbgAGBC4ACXcQRsABgAtABYA"
    "LQAmAC0ANgAtAEYALQBWAC0AZgAtAHYALQCGAC0AlgAtAKYALQC2AC0AxgAtAA1dQQUA1QAtAOUALQACXQC6ADIACQADK7oAEwAo"
    "AAMruAATELgAHdwwMSUWFRQHDgMjIi4CNTQ+AjMyHgIVFA4CIyImNTQ+AjU0JiMiDgIVFB4CMzI+AjMyFgE+AQkDFCIxIRcsIhYU"
    "HyYSECEbEBsmJgsGCRkeGQoWChoYEBMeKBUPIx8XAwMHaQIEBgwEEhIOFSk9KSdENB4NFBkNDyAbEQsIDhANEhACEBcnNR8aKh0Q"
    "DQ8NBgABABcAGAFwAwAAYwD5ugAtAEwAAyu6ADIAOgADK0EbAAYALQAWAC0AJgAtADYALQBGAC0AVgAtAGYALQB2AC0AhgAtAJYA"
    "LQCmAC0AtgAtAMYALQANXUEFANUALQDlAC0AAl26AFoATAAtERI5uABaL7gAENy4AFoQuAAg3EEFANoAOgDqADoAAl1BGwAJADoA"
    "GQA6ACkAOgA5ADoASQA6AFkAOgBpADoAeQA6AIkAOgCZADoAqQA6ALkAOgDJADoADV24ADIQuAA93AC4ADcvugBfAAsAAyu6ABsA"
    "KgADK7gAGxC4ABXQuAAVL7gAGxC4ABjQuAAYL7gAKhC4ACXQuAAlLzAxARYUFRQjIiYnLgEjIg4CFRQeAhcyNjMyFjM6AR4BFRQO"
    "AiMiLgIjIgYVFB4CFRQOAiMiJjU0NjU0LgQnDgEHBiMiJjU0Njc+ATc+ATUuAzU0PgIzMh4CAW8BBQIGAhIzICQsFwcHDBAIBh8K"
    "ER4QBBARDA4SEgUFEBMRBhAHGyAbBQkQCggNEQ8WGhcQARQqEQcGChENBgkmEwcMAwsLCBElOCcSLCUZAs0CCgYHAgEIGTZHRA8L"
    "LzIpBQIGAgUEBQgFAgECAQcKDzM6PhoFGxwWCQsQHBAIJi80KxwBBw4OBxAKCw0DBQwEAgMFCiEuOSEkUEMrBw0TAAIAIv8FAToB"
    "igBdAHABqboAOAAlAAMrugBmABUAAyu6AEsARQADK7oACwBsAAMrQQUA2gBsAOoAbAACXUEbAAkAbAAZAGwAKQBsADkAbABJAGwA"
    "WQBsAGkAbAB5AGwAiQBsAJkAbACpAGwAuQBsAMkAbAANXbgAbBC4AAPQuAADL0EFANoARQDqAEUAAl1BGwAJAEUAGQBFACkARQA5"
    "AEUASQBFAFkARQBpAEUAeQBFAIkARQCZAEUAqQBFALkARQDJAEUADV26ABsARQBLERI5uABFELgALdC4AC0vQRsABgA4ABYAOAAm"
    "ADgANgA4AEYAOABWADgAZgA4AHYAOACGADgAlgA4AKYAOAC2ADgAxgA4AA1dQQUA1QA4AOUAOAACXbgARRC4AELQuABCL7gASxC4"
    "AFDQuABQL7oAYQBFAEsREjlBGwAGAGYAFgBmACYAZgA2AGYARgBmAFYAZgBmAGYAdgBmAIYAZgCWAGYApgBmALYAZgDGAGYADV1B"
    "BQDVAGYA5QBmAAJduAALELgActwAugBpABAAAyu6ACoAMwADK7oAOwAgAAMrugBhACAAOxESOTAxJRQGFSYWFx4DFRQOAiMiLgI1"
    "ND4CNScOAyMiLgI1ND4CMzIWFRQGBy4BIyIOAhUUFjMyPgI3NjU0JjU0NjMyFhUUBhQGFRQeAhceARc+ATceAQcuAScOAxUUFjMy"
    "NjU0LgIBIBABCgQHCwcEDhomGCUrFgYmLiYLCg8RFxESJBwRDh4tHhEdBgUDBwYWIxgNIhMJFRMOAQIBCBAQDgEBAwMDAQEEAgEG"
    "AgUJIgQKBREfGQ8jFRcpAgMFWAsIBwEYDRsoIiIVFSwiFh4mJQYlSjwoAyEMHRkRFiw+KRdFQC0MCQgKBQIEJzk+FzM1GyEeAwoN"
    "CxsOGiMTDQkZFxECBhcXEwMDDAMCBQIDEYAQIBEVJyYpFx8oIiAVHBUTAAEALwBMAW0CrwBTAIu6AC0AIAADK0EbAAYALQAWAC0A"
    "JgAtADYALQBGAC0AVgAtAGYALQB2AC0AhgAtAJYALQCmAC0AtgAtAMYALQANXUEFANUALQDlAC0AAl24AC0QuAAY0LgAGC+4AC0Q"
    "uAAq0LgAKi8AuAAlL7gAEy+6AEMABwADK7oAPgAHAEMREjm4AAcQuABO3DAxJRYVFA4CIyIuAicmIyIOAiMiLgInLgEnLgM1ND4C"
    "MzIeAhUUBhUUHgIXFB4EFxQeAhc+AzMyFhcWFBceAzMyNjcyFgFoBQsSFQoVGhEJAwICAxIVEwMSGQ8IAQMUBwIFBgQCBAkGBwwJ"
    "BAQFCAYCBAUFBgUBAwMEAwYTFRMHCAoICgICCQwQCAQODAIKuQUBAhQWEREaHw4HKzMrHykrDBt+WhMfJjAjAhYaFBEWFAQPGgsP"
    "LjAtDgEaJy0rIQcDCw4MAwwyNCcGAgQNCQwnJRoVAQUAAAIAAABFAIQB6QARACgAEwC6ACIAFQADK7oADQAFAAMrMDETFA4CIyIu"
    "AjU0NjMyHgITFAYjIi4CJy4DNTQ2MzIeBGMOExQGBA0NChQQAxUWESEVBQoQDAgCAwoJBgsICRQTEAwHAcwCDA0KAQYLCQ4ZBQgK"
    "/oQHChoiHwYKHBoUAQ4YHCszLSEAAAL/qv9kAKQB5gARAD8AeboAEgAcAAMrQRsABgASABYAEgAmABIANgASAEYAEgBWABIAZgAS"
    "AHYAEgCGABIAlgASAKYAEgC2ABIAxgASAA1dQQUA1QASAOUAEgACXbgAEhC4ACfcuAASELgAQdwAugAkABcAAyu6AA0ABQADK7gA"
    "FxC4AB/cMDETFA4CIyImNTQ+AjMyHgITFA4CIyIuAjU0NjMyHgIzMjY1NC4CJy4DNTQ2MzIeBBceA1kLDw8EEB0DBwwJBhQTDksQ"
    "FhgIGD83JgQFBxUkOCwOCwkMCwMBCwwKBAsFDA0LCQYBAhARDgHIAgwNCg4MBQ4NCQUJC/3VDhcQCQ8hMyUEBx8mHwYRECYlIgwD"
    "LTs4DQcYGSUsJxwDCCo1NgAAAQACAAQBiwIDAEoAoboAPgAgAAMrQRsABgA+ABYAPgAmAD4ANgA+AEYAPgBWAD4AZgA+AHYAPgCG"
    "AD4AlgA+AKYAPgC2AD4AxgA+AA1dQQUA1QA+AOUAPgACXboADQAgAD4REjm4AD4QuAAQ0LgAEC+6AC8AIAA+ERI5ALgAJS+4ABMv"
    "ugBDAAgAAyu6AA0ACABDERI5ugAvABMAJRESObgAQxC4AEjQuABILzAxJRQGBw4DIyIuAiceARcUBiMiJicuAycuAzU0PgIzMh4C"
    "FR4DFz4FMzIWFRQOAhUUHgIzMj4CMzIWAYsECAkbICEOESkmHwcFCAIFCwUJAwkMCQoHCxgUDAEFCQgFCwkHBAsMDggBDBQZGxsM"
    "Ew8iKiITHycTESgjGQMFCGsIBwIDBwcFBAkLCBUqFQUHBQgUIyQoGCdZUT8NBhQTDR8lIQEWNTYxEQomLC8mGAoHBiM5TS8RGRAJ"
    "AgMCBgABACIADQCtAlYAHQALALgAEi+4AAMvMDE3FAYjIi4ENTQuAic0NjMyHgIXHgMfAa0MCAkTEhAMBwcLDQcGCw4PCQQDBAcH"
    "CwgoHQgIIjQ9NSQCBCJIc1UJHCY4PRcgNDM4IqYAAQAjACYB5AF3AFwAi7oANgAlAAMruAAlELgALdBBGwAGADYAFgA2ACYANgA2"
    "ADYARgA2AFYANgBmADYAdgA2AIYANgCWADYApgA2ALYANgDGADYADV1BBQDVADYA5QA2AAJduAA2ELgAM9C4ADMvALgAMC+4AB4v"
    "ugAKAB4AMBESOboAFgAeADAREjm6AEsAHgAwERI5MDElFA4CIyIuAjUOAyMiLgQnDgMVFAYjIi4ENTQ3PgE1NCY1NDYzMhYVFAYV"
    "FB4CFz4BPwE+ATc2MzIXHgMXPgMzMhYzMh4CFx4BFxYB5AoODwUVHhQJBg0SGxUKEhAPDw4HBgkGBA8ICxYWEw8IAQEBAw8IDgkB"
    "Cg4PBQIBAQsEGQ4FBgYFERENERIIGBkWBgMOAwkMCQkGBBAICl4IDAcELTcwAgs0NSkYJjAuKQwPNDk4FQ4MHS46OjUSDQsJEAED"
    "AgQDDQwIAwwVDjg6MQYECwNSH0UTCAkcNzU1Gw07PC0CKTc3DgoSCAkAAAEALwA9AVQBZgA6AD+6ACEAGAADKwC4AB4vuAAOL7gA"
    "EC+6ADgABQADK7oACwAQAB4REjm6ACUAEAAeERI5uAA4ELgANdC4ADUvMDElFA4CIyImJy4BJw4BBwYjIiY1NC4CNTQ2Nz4BMzIW"
    "HQEUFhc+AzMyFhceAxceATMyNjMyFgFUCAsNBRE1EBEaEAsdIAIEBxADBAMCBQENCAcCAwMLExISCQoMBAUGCREPDiMNBg4DBAd7"
    "BgwKBw8QES8uLFYkAg4HBzM/QRUKIQwCDBILngUSBBhBOykIDB0tJB8NDQwFDgAAAgA+AGsA2wFqABkAMADfuAAxL7gAGi9BBQDa"
    "ABoA6gAaAAJdQRsACQAaABkAGgApABoAOQAaAEkAGgBZABoAaQAaAHkAGgCJABoAmQAaAKkAGgC5ABoAyQAaAA1duAAA3LgAMRC4"
    "AArQuAAKL7gAGhC4ABTQuAAUL7gAChC4ACfcQRsABgAnABYAJwAmACcANgAnAEYAJwBWACcAZgAnAHYAJwCGACcAlgAnAKYAJwC2"
    "ACcAxgAnAA1dQQUA1QAnAOUAJwACXbgAABC4ADLcALoALAAFAAMrugAPACIAAyu4ACIQuAAf0LgAHy8wMTcUDgIjIi4CNTQ+AjMy"
    "HgIXHgEXHgEnNCYnBiMiJiMiDgIVFB4CMzI+AtsMFBsQHCARBQsTGA0DDQ4LAgsWAQgFLQYJAgMEBQIMDgcCAgcMCgoOCAPYFige"
    "ESAqKwsSLSYaBAgMCAEOBBo0AQ8hEQECDRUYCwsbGBEVHBsAAAL/4P8rAWkBbwA5AEoBALoAQwAwAAMrugAAADoAAytBGwAGAEMA"
    "FgBDACYAQwA2AEMARgBDAFYAQwBmAEMAdgBDAIYAQwCWAEMApgBDALYAQwDGAEMADV1BBQDVAEMA5QBDAAJduABDELgAHdC4AB0v"
    "uAAI0LgACC+4AEMQuAAN3LgAQxC4ABrQuAAaL7gAQxC4ACLcuAAl0LgAJS9BBQDaADoA6gA6AAJdQQcAqQA6ALkAOgDJADoAA11B"
    "FQAJADoAGQA6ACkAOgA5ADoASQA6AFkAOgBpADoAeQA6AIkAOgCZADoACl24AEMQuABA0LgAQC+4AEMQuABG0LgARi8AuAAXL7oA"
    "NQA9AAMrMDEBFA4CBw4BFRQeAhcUHgIVFA4CIyImNTQ2NTQuAjU0NjUOAxUjIi4CNTQ+AjMyHgIHNCYjIgYHDgEVFBYXPgMBaR0q"
    "MhUUGgYJCQIDBQMBBQoICwoBEBQQAgonJh0HAwkHBjJLWignNSAOMTIiHhwFAgIDAg4xMCMBIRowKSMNDhIFDS83OhgBEBQRAgcR"
    "DwoTCQIEAwtghZlEBQ0FARAXGQoICgoCFSUdERIZGgYKFQQCECwXGC0PCR8nKwACACL/egEUAVIANABGAOG4AEcvuAANL0EFANoA"
    "DQDqAA0AAl1BGwAJAA0AGQANACkADQA5AA0ASQANAFkADQBpAA0AeQANAIkADQCZAA0AqQANALkADQDJAA0ADV24AEcQuAAd0LgA"
    "HS+4AA0QuAAt3LgAKtC4ACovugATAB0AKhESObgAHRC4AD3cQRsABgA9ABYAPQAmAD0ANgA9AEYAPQBWAD0AZgA9AHYAPQCGAD0A"
    "lgA9AKYAPQC2AD0AxgA9AA1dQQUA1QA9AOUAPQACXbgALRC4AEjcALgABS+6ACIAOAADK7oAQgAYAAMrMDEFFA4CIyImNTQuAjU0"
    "LgIvAQ4DIyIuAjU0PgIzMh4CFx4BFRQGFRQeAhceAQMuASMiDgIVFB4CMzI+AgEUAgUKCBcOBAQEAwUFAgMLERETDRIcEgkTIi8d"
    "CxIPCwQLDAYFCAgCAgxXAQ0UERwUCgMFCAUMHhsTXQMODQscEQQSFhYIDyYnJA4DBxQSDBkiIwoWODEiDBESBQ0TDgMeCilVSTYK"
    "CAUBQgoeHSclCQIOEAwhKiYAAAEAPQBJARQBTQAsAG26AA0AGgADK0EbAAYADQAWAA0AJgANADYADQBGAA0AVgANAGYADQB2AA0A"
    "hgANAJYADQCmAA0AtgANAMYADQANXUEFANUADQDlAA0AAl0AuAAfL7gAJy+4ABUvuAAnELgACNy4AAXQuAAFLzAxARQOAiMiJiMi"
    "DgIVFB4CFRQGIyIuAjU0PgIzMh4CMzI2MzIWFx4BARQMEBAFDwoDGR4RBQUFBREHDBMNCAYKDAYFBgQFBAkoHRsbDQMJATEHCQYD"
    "BAgSGxMgJhgNBggSKzs6DxEfFw4HCQcSAwUBBwAAAQAwADkBCQFkADYA57gANy+4ABUvQQUA2gAVAOoAFQACXUEbAAkAFQAZABUA"
    "KQAVADkAFQBJABUAWQAVAGkAFQB5ABUAiQAVAJkAFQCpABUAuQAVAMkAFQANXbgAANy4ADcQuAAb0LgAGy+4ABDQuAAQL7gAABC4"
    "ACXQuAAlL7gAGxC4ADDcQRsABgAwABYAMAAmADAANgAwAEYAMABWADAAZgAwAHYAMACGADAAlgAwAKYAMAC2ADAAxgAwAA1dQQUA"
    "1QAwAOUAMAACXbgAABC4ADjcALoAEAAHAAMrugAgAC0AAyu4ABAQuAAN0LgADS8wMSUUDgQjIiY1NDYzMhYzMj4CNTQmJy4BNTQ+"
    "AjMyHgIVFAYHLgMjIgYVFB4EAQkXIyomHQQWGAIHAw4EBCsxJykpIBoTISsYAhUYEwcIAw8TFAYaIBUgJSAVhBEZEQoFAQ4SBgkD"
    "AwgPDAIVGRQpIxYcEAcECQ0IAggLAQQFAxMbDRYTExYZAAAB/5AAUgExAkYASAALALgAEi+4ADwvMDEBDgMVFB4CFx4DFRQGIyIu"
    "AjU0NjU0Jy4BJyYnJiMiDgQjIiY1ND4EMSYnLgE1NDYzMhceARc+AzMyFgExDTAwJAgLDAQCBgUECgsGCggEAQYCDAYHCQQBByEq"
    "LigdAw0QITE5MSEJBgUJCwcLAwsTCQksMCcDBgMBxA8dGBEDAx4pLBEKICAZAQ8gCg0MAwIIBRMkCy4YHCEOERkdGRESCwYXHB4Y"
    "EC4kHzQCDQ0PNlQaAhMWEQgAAQAsAFgBcQFPAEUAcboAGgAUAAMrQRsABgAaABYAGgAmABoANgAaAEYAGgBWABoAZgAaAHYAGgCG"
    "ABoAlgAaAKYAGgC2ABoAxgAaAA1dQQUA1QAaAOUAGgACXQC6AB8ADwADK7oALwAFAAMruAAFELgAPty4AAUQuABD3DAxJRQOAiMi"
    "LgInDgMjIi4CNTQ2MzIWFRQeAjMyPgI1ND4CNTQmNTQ2MzIeAhUUDgIVFB4CMzI+AjMyFgFxGCAhCAkVEw4CAwwREwoaJhkNDwQO"
    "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"
    "FAYjIicuAyciPQE0IgQHAgQNEBIIDSAhHw0cBwMCCCY5MCoWAQHjAgMSICsYKF1eViFHAgIVCzKGjow5AgYKAAABAFv/wwFfAmQA"
    "XwEJugAiAA0AAytBGwAGACIAFgAiACYAIgA2ACIARgAiAFYAIgBmACIAdgAiAIYAIgCWACIApgAiALYAIgDGACIADV1BBQDVACIA"
    "5QAiAAJdugBTAA0AIhESObgAUy9BBQDaAFMA6gBTAAJdQRsACQBTABkAUwApAFMAOQBTAEkAUwBZAFMAaQBTAHkAUwCJAFMAmQBT"
    "AKkAUwC5AFMAyQBTAA1duAAX3LgADRC4ACncugAuAFMAFxESObgADRC4ADbcuAAXELgAS9C4AEsvugBaAFMAFxESObgAFxC4AGHc"
    "ALgAUC+6ABIAHQADK7oAMwBdAAMrugAuAF0AMxESOboAWgBdADMREjkwMTc0PgI3PgE1NC4CNTQ+AjMyHgIVFAYHLgEjIg4CFRQe"
    "BBUUDgIHPgMzMhYVFA4CBw4DFRQWMzI+AjMyFhUUDgIjIiY1ND4ENw4BIyImWyMqJQMFCyYuJhcqPScNHhkQBwUMHxggLh0OEx0i"
    "HRMgKigJESkmHgcOCRUbGwUGFhcQBgMHLzUvBgIJL0JFFg0UEhwiHxgFGDYpDxn0ECEbEQECCgMBChgsJRcyKhwFChAMBgYFCwwZ"
    "JCgPEBUOCgwQDA4bGRYJAgoLCQoNBSgwLgoLKCkfAwcEEBIQDAUFGRsVEA4OLTU5MicJCAoJAAABADP/3AGYAo0AXQDlugAFADIA"
    "AytBGwAGAAUAFgAFACYABQA2AAUARgAFAFYABQBmAAUAdgAFAIYABQCWAAUApgAFALYABQDGAAUADV1BBQDVAAUA5QAFAAJdugAU"
    "ADIABRESObgAFC9BBQDaABQA6gAUAAJdQRsACQAUABkAFAApABQAOQAUAEkAFABZABQAaQAUAHkAFACJABQAmQAUAKkAFAC5ABQA"
    "yQAUAA1duAAM3LgAHty4AADQuAAAL7gABRC4ACXcugAqABQADBESOboAVgAyAAUREjm4AAwQuABf3AC4AEwvugAZABEAAyswMQEU"
    "DgIVFDYeAxUUDgIjIiY1NDY3FjMyPgI1NC4ENTQ+AjcOAyMiJjU0PgI3PgM1NCYjIg4CBwYmJzQ+AjMyFhUUDgQHPgMzMhYBZR8m"
    "HxYiJyIWFCo/KxEhBQMSFSIvHAwXIikiFxkhHgYWKiMaBgYLCg0NAgMKCwgHAgMpMC0HAgsCLDw/FA4SCQ4QDwwCCx0hJhQIEAFz"
    "EyomIAgBAQQKFykfGDcwIAwRBAYGChomKxAZGQsCBAwQDiEgHgsJGBUOCgsHLTQvCwwqLCMFBgQbIRwCAQkFBCkvJhMVETI3OTIm"
    "CQQSEQ0IAAAABwBaAAMAAQQJAAAAXgAAAAMAAQQJAAEAGgBeAAMAAQQJAAIADgB4AAMAAQQJAAMASACGAAMAAQQJAAQAGgBeAAMA"
    "AQQJAAUAGgDOAAMAAQQJAAYAGADoAEMAbwBwAHkAcgBpAGcAaAB0ACAAKABjACkAIAAyADAAMQAwACAAVAB5AHAAZQBjAG8ALgAg"
    "AEEAbABsACAAcgBpAGcAaAB0AHMAIAByAGUAcwBlAHIAdgBlAGQALgBSAGUAZQBuAGkAZQAgAEIAZQBhAG4AaQBlAFIAZQBnAHUA"
    "bABhAHIASgBhAG0AZQBzAEcAcgBpAGUAcwBoAGEAYgBlAHIAOgAgAFIAZQBlAG4AaQBlACAAQgBlAGEAbgBpAGUAOgAgADIAMAAx"
    "ADAAVgBlAHIAcwBpAG8AbgAgADEALgAwADAAMABSAGUAZQBuAGkAZQBCAGUAYQBuAGkAZQAAAAMAAAAAAAD/tQAyAAAAAAAAAAAA"
    "AAAAAAAAAAAAAAAAAAADAAgAAgAQAAH//wAD"
)


if __name__ == "__main__":
    main()
