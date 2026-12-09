import subprocess
import os

def resize_images(image_filenames: list[str], input_dir: str, output_dir: str, target_width: int, target_height: int) -> list[str]:
    """
    Resizes a list of images using ImageMagick's 'convert' command.

    Args:
        image_filenames: A list of filenames (e.g., 'img1.jpg').
        input_dir: The directory containing the original images.
        output_dir: The directory where resized images will be saved.
        target_width: The desired width in pixels.
        target_height: The desired height in pixels.

    Returns:
        A list of the filenames of the resized images.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    resized_filenames = []
    for filename in image_filenames:
        input_path = os.path.join(input_dir, filename)
        base_name = os.path.splitext(filename)[0]
        output_filename = f"{base_name}_resized.jpg"  # Assuming output format is JPG
        output_path = os.path.join(output_dir, output_filename)

        # Command: convert input_path -resize WxH output_path
        command = ['convert', input_path, '-resize', f'{target_width}x{target_height}', output_path]

        try:
            # Execute the command
            result = subprocess.run(command, check=True, capture_output=True, text=True)
            # print(f"Successfully resized {filename}. Output: {output_filename}")
            resized_filenames.append(output_filename)
        except FileNotFoundError:
            print("Error: 'convert' command (ImageMagick) not found. Please ensure ImageMagick is installed and in your PATH.")
            return []
        except subprocess.CalledProcessError as e:
            print(f"Error resizing {filename}: {e.stderr}")
            # Optionally append the original name or handle the error differently
            resized_filenames.append(f"{base_name}_failed.jpg")

    return resized_filenames
