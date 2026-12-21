import zlib, struct, sys, os, math
out = sys.argv[1]
W = H = 64
m1, m2, c1, c2, c3 = 0.1593017578125, 78.84375, 0.8359375, 18.8515625, 18.6875
def pq(n):
    y = max(0.0, min(1.0, n / 10000.0)) ** m1
    return ((c1 + c2 * y) / (1 + c3 * y)) ** m2
def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
M = [[0.6274, 0.3293, 0.0433], [0.0691, 0.9195, 0.0114], [0.0164, 0.0880, 0.8956]]
COLORS = {'white': (255, 255, 255), 'gold': (255, 190, 60), 'pink': (255, 70, 170), 'cyan': (60, 220, 255)}
def chunk(t, d):
    return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
def png(path, rgb, nits):
    l2020 = [sum(M[r][k] * lin(rgb[k]) for k in range(3)) for r in range(3)]
    px = b''.join(struct.pack('>H', round(pq(c * nits) * 65535)) for c in l2020)
    raw = b''.join(b'\x00' + px * W for _ in range(H))
    ihdr = struct.pack('>IIBBBBB', W, H, 16, 2, 0, 0, 0)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'cICP', bytes([9, 16, 0, 1])) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
for name, rgb in COLORS.items():
    png(f'{out}/{name}.png', rgb, 4000)
    os.makedirs(f'{out}/pulse-{name}', exist_ok=True)
    for i in range(48):
        k = 0.5 - 0.5 * math.cos(i / 48 * 2 * math.pi)
        png(f'{out}/pulse-{name}/{i:03d}.png', rgb, 203 * (4000 / 203) ** k)
