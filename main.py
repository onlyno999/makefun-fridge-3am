"""One image: the fridge at 3 a.m. (make.fun bounty)."""
import os

from PIL import Image, ImageDraw

W = H = 1024


def main():
    img = Image.new("RGB", (W, H), (18, 24, 38))
    d = ImageDraw.Draw(img)
    # fridge cavity and shelves
    d.rounded_rectangle([70, 50, 954, 974], 36, fill=(210, 226, 238))
    d.rounded_rectangle([100, 80, 924, 944], 24, fill=(240, 247, 252))
    for y in (380, 640, 880):
        d.rectangle([110, y, 914, y + 16], fill=(170, 195, 215))
    # cold light glow
    d.ellipse([380, 60, 644, 240], fill=(255, 250, 205))
    # milk carton standing guard, holding a toothpick spear
    d.rectangle([150, 190, 270, 380], fill=(250, 250, 250), outline=(90, 120, 160), width=5)
    d.polygon([(150, 190), (210, 130), (270, 190)], fill=(80, 140, 220))
    d.rectangle([150, 250, 270, 300], fill=(80, 140, 220))
    d.ellipse([180, 205, 200, 225], fill=(20, 20, 20))
    d.ellipse([225, 205, 245, 225], fill=(20, 20, 20))
    d.line([285, 150, 285, 380], fill=(160, 110, 60), width=8)
    d.polygon([(285, 110), (268, 155), (302, 155)], fill=(200, 205, 215))
    # cake pretending it was never touched (one slice clearly missing)
    d.pieslice([520, 170, 880, 420], 35, 360, fill=(245, 190, 205), outline=(170, 90, 120), width=5)
    d.pieslice([520, 170, 880, 420], 35, 360, outline=(255, 255, 255), width=14)
    for x, y in [(620, 230), (720, 210), (790, 280), (660, 320)]:
        d.ellipse([x, y, x + 34, y + 34], fill=(205, 30, 55))
    d.ellipse([640, 255, 662, 277], fill=(20, 20, 20))
    d.ellipse([700, 255, 722, 277], fill=(20, 20, 20))
    # leftovers holding a meeting around a pickle table
    d.ellipse([330, 700, 700, 800], fill=(120, 185, 90), outline=(70, 130, 55), width=5)
    jars = [(210, 500, (235, 120, 90)), (420, 480, (245, 205, 90)), (640, 500, (150, 200, 150))]
    for x, y, color in jars:
        d.rounded_rectangle([x, y, x + 130, y + 160], 18, fill=color, outline=(90, 90, 90), width=4)
        d.rectangle([x + 8, y - 26, x + 122, y], fill=(120, 120, 130))
        d.ellipse([x + 35, y + 55, x + 55, y + 75], fill=(20, 20, 20))
        d.ellipse([x + 78, y + 55, x + 98, y + 75], fill=(20, 20, 20))
        d.arc([x + 40, y + 80, x + 95, y + 125], 15, 165, fill=(20, 20, 20), width=5)
    # sleepy cheese wedge sneaking along the bottom shelf
    d.polygon([(150, 880), (420, 880), (420, 760)], fill=(250, 205, 70), outline=(200, 155, 40), width=5)
    for x, y in [(330, 845), (375, 815), (300, 860)]:
        d.ellipse([x, y, x + 30, y + 30], fill=(235, 180, 55))
    d.arc([345, 800, 390, 835], 200, 340, fill=(20, 20, 20), width=5)
    # tiny clock showing 3:00 on the door
    d.ellipse([800, 700, 920, 820], fill=(255, 255, 255), outline=(60, 60, 80), width=6)
    d.line([860, 760, 860, 718], fill=(20, 20, 20), width=7)
    d.line([860, 760, 898, 760], fill=(20, 20, 20), width=7)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    print("Wrote /output/entry.png")


if __name__ == "__main__":
    main()
