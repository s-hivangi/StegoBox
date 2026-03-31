from PIL import Image


def compare_images(img1_path, img2_path):
    img1 = Image.open(img1_path)
    img2 = Image.open(img2_path)

    width, height = img1.size

    changes = []

    for x in range(width):
        for y in range(height):
            p1 = img1.getpixel((x, y))
            p2 = img2.getpixel((x, y))

            if p1 != p2:
                changes.append((x, y, p1, p2))

    print("Total changed pixels:", len(changes))

    for c in changes[:5]:
        x, y, p1, p2 = c

        print(f"\nPixel ({x},{y})")
        print("Original:", p1)
        print("Encoded :", p2)

        for i in range(3):
            print(
                f"Channel {i}:",
                bin(p1[i]),
                "→",
                bin(p2[i])
            )


if __name__ == "__main__":
    compare_images("image.png", "encoded.png")