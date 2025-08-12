from PIL import Image
def edit_image(input_path, output_path="output.jpg"):
    # Open image and preserve EXIF data
    img = Image.open(input_path)
    exif_data = img.info.get('exif')
    width, height = img.size
    left_width = width // 4
    if img.mode == 'P':
        img = img.convert('RGBA')
        black = (0, 0, 0, 255)
    elif img.mode == 'LA':
        black = (0, 255)
    elif img.mode == 'RGBA':
        black = (0, 0, 0, 255)
    elif img.mode == 'CMYK':
        black = (0, 0, 0, 0)
    elif img.mode == '1':
        black = 0
    elif img.mode == 'L':
        black = 0
    elif img.mode == 'RGB':
        black = (0, 0, 0)
    else:
        img = img.convert('RGB')
        black = (0, 0, 0)
    black_rect = Image.new(img.mode, (left_width, height), black)
    img.paste(black_rect, (0, 0))
    save_params = {'format': img.format} if img.format else {}
    if exif_data:
        save_params['exif'] = exif_data
    img.save(output_path, **save_params)
    print(f"Saved modified image to {output_path}")
edit_image("input.jpg")  