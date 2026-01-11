from PIL import Image
import os

def images_to_pdf(image_paths, output_pdf):
    # Open images and ensure they're in RGB mode
    images = [Image.open(img).convert("RGB") for img in image_paths]

    # Save the first image and append the rest
    if images:
        images[0].save(output_pdf, save_all=True, append_images=images[1:])
        print(f"✅ PDF saved as: {output_pdf}")
    else:
        print("⚠️ No images provided.")

if __name__ == "__main__":
    # Example: all .jpg images in current folder
    image_folder = "."
    image_files = [f for f in os.listdir(image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    image_files.sort()  # optional, keeps order consistent

    # Convert to PDF
    images_to_pdf(image_files, "output.pdf")
