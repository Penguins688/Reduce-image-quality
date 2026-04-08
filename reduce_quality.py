from PIL import Image
import sys

if (len(sys.argv) < 4): 
    print("Usage: python3 reduce_quality.py <input_path> <output_path> <scale>")
    sys.exit(1)

def reduce_image_quality(input_path, output_path, scale=1):
    image = Image.open(input_path)
    image = image.convert("P", palette=Image.ADAPTIVE, colors=16)

    image = image.resize((image.width//scale, image.height//scale), Image.Resampling.NEAREST)

    image.save(output_path)

    print(f"Saved reduced image to {output_path}")


reduce_image_quality(sys.argv[1], sys.argv[2], scale=int(sys.argv[3]))
