import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for image URL
    image_url = input("Enter the image URL: ").strip()

    # Directory to save images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)  # Create directory if not exists

    try:
        # Fetch image from the URL
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise error for HTTP issues

        # Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # Generate unique filename if missing
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full file path
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image downloaded successfully: {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include 'http://' or 'https://'.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
