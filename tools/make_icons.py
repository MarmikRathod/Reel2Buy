from PIL import Image, ImageDraw

for size, name in [(180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    s = size
    im = Image.new("RGB", (s, s))
    d = ImageDraw.Draw(im)
    for y in range(s):
        t = y / s
        d.line([(0, y), (s, y)], fill=(255, int(79 + 75 * t), int(139 - 79 * t)))
    m = s * 0.26
    d.rounded_rectangle([m, s * 0.38, s - m, s * 0.8], radius=s * 0.06, fill="white")
    d.arc([s * 0.36, s * 0.2, s * 0.64, s * 0.52], 180, 360, fill="white", width=max(3, int(s * 0.05)))
    d.polygon([(s * 0.44, s * 0.5), (s * 0.44, s * 0.7), (s * 0.61, s * 0.6)], fill=(255, 79, 139))
    im.save("www/" + name)
print("icons done")
