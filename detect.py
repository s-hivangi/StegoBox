from PIL import Image

def lsb_visualize(image_path):
    img = Image.open(image_path)
    width, height = img.size

    output = Image.new("RGB", (width, height))

    for x in range(width):
        for y in range(height):
            pixel = img.getpixel((x, y))
            new_pixel = tuple((c & 1) * 255 for c in pixel)
            output.putpixel((x, y), new_pixel)

    output.save("lsb_visual.png")
    print("Saved: lsb_visual.png")


def lsb_statistics(image_path):
    img = Image.open(image_path)
    width, height = img.size

    count_0 = 0
    count_1 = 0

    for x in range(width):
        for y in range(height):
            pixel = img.getpixel((x, y))
            for c in pixel:
                if c & 1:
                    count_1 += 1
                else:
                    count_0 += 1

    total = count_0 + count_1
    ratio = count_1 / total

    print("0s:", count_0)
    print("1s:", count_1)
    print("Ratio of 1s:", ratio)


if __name__ == "__main__":
    print("Analyzing image...\n")

    lsb_visualize("encoded.png")
    lsb_statistics("encoded.png")