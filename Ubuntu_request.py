import os
import requests
from urllib.parse import urlparse
import uuid

def get_image_filename(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    if not filename or '.' not in filename:
        filename = f"image_{uuid.uuid4().hex}.jpg"
    return filename

def fetch_images():
    # Prompt user for multiple URLs (comma separated)
    urls = input("Enter one or more image URLs (separated by commas): ").split(",")

    # Create directory if it doesn't exist
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    for url in [u.strip() for u in urls]:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Check headers
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"⚠️ Skipping {url} (not an image)")
                continue

            # Extract filename or generate one
            filename = get_image_filename(url)
            file_path = os.path.join(folder, filename)

            # Prevent duplicates
            if os.path.exists(file_path):
                print(f"ℹ️ Skipping {url} (duplicate found: {filename})")
                continue

            # Save the image
            with open(file_path, "wb") as f:
                f.write(response.content)

            print(f"✅ Image saved as {file_path}")

        except requests.exceptions.RequestException as e:
            print(f"⚠️ Could not fetch {url}. Error: {e}")
        except Exception as e:
            print(f"⚠️ Unexpected error for {url}: {e}")

if __name__ == "__main__":
    fetch_images()