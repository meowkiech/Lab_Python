from pathlib import Path
from PIL import Image, ImageColor


def replace_color(image_path, old_color, new_color):
    path = Path(image_path)
    old_color = ImageColor.getcolor(old_color, "RGB")
    new_color = ImageColor.getcolor(new_color, "RGB")

    with Image.open(path) as original:
        image = original.convert("RGBA")

    pixels = image.load()
    for y in range(image.height):
        for x in range(image.width):
            r, g, b, a = pixels[x, y]
            if (r, g, b) == old_color:
                pixels[x, y] = (*new_color, a)

    result_path = path.with_name(path.stem + "_replaced.png")
    image.save(result_path)
    return result_path


if __name__ == "__main__":
    try:
        path = input("Путь к изображению: ").strip().strip('"')
        old = input("Исходный цвет (например, #ff0000): ")
        new = input("Новый цвет (например, #00ff00): ")
        result = replace_color(path, old, new)
        print("Результат сохранён:", result)
    except (OSError, ValueError) as error:
        print("Ошибка:", error)
