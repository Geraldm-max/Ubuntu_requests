import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url: str) -> str:
    """
    Extracts filename from URL.
    If missing, generates a unique name using a hash.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:  # If URL doesn't end with a file
        hash_name = hashlib.md5(url.encode()).hexdigest()[:10]
        filename = f"image_{hash_name}.jpg"
    
    return filename

def download_image(url: str, save_dir: str = "Fetched_Images") -> None:
    """
    Downloads an image from the given URL and saves it in the save_dir folder.
    Handles errors gracefully, prevents duplicates, and respects Ubuntu values.
    """
    try:
        # Ensure directory exists
        os.makedirs(save_dir, exist_ok=True)
        
        # Fetch the image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise error if bad status
        
        # Check content type for safety
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ The URL does not point to an image: {url}")
            return
        
        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)
        
        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"⚠ Skipped (already exists): {filename}")
            return
        
        # Save image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Accept multiple URLs separated by space
    urls = input("Please enter one or more image URLs (separated by space): ").split()
    
    for url in urls:
        download_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
