from PIL import Image
import sys

ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width / 1.65  # adjust for aspect ratio
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    return "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])

def main(image_path):
    try:
        image = Image.open(image_path)
    except:
        print(f"Unable to open image file {image_path}.")
        return
    
    image = resize_image(image)
    image = grayify(image)
    
    ascii_str = pixels_to_ascii(image)
    img_width = image.width
    
    ascii_str_len = len(ascii_str)
    ascii_img = "\n".join([ascii_str[i:(i+img_width)] for i in range(0, ascii_str_len, img_width)])
    
    print(ascii_img)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python app.py <image_path>")
    else:
        main(sys.argv[1])
