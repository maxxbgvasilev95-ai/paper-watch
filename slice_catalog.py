from PIL import Image
import os

def slice_image(image_path, output_dir):
    try:
        img = Image.open(image_path)
        width, height = img.size
        
        # Grid dimensions: 2 rows, 4 columns
        rows = 2
        cols = 4
        
        item_width = width // cols
        item_height = height // rows
        
        # Ensure output directory exists
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        count = 1
        for row in range(rows):
            for col in range(cols):
                left = col * item_width
                upper = row * item_height
                right = left + item_width
                lower = upper + item_height
                
                box = (left, upper, right, lower)
                cropped_img = img.crop(box)
                
                output_path = os.path.join(output_dir, f"model-{count}.jpg")
                cropped_img.save(output_path)
                print(f"Saved {output_path}")
                count += 1
                
    except Exception as e:
        print(f"Error processing image: {e}")

if __name__ == "__main__":
    slice_image("product-images/catalog-source.jpg", "product-images/")
