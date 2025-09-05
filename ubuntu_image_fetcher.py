import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt the user for an image URL
    url = input("Please enter the image URL: ").strip()

    try:
        # ✅ Create the directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # ✅ Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error if status code is not 200

        # ✅ Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # fallback if no filename in URL
            filename = "downloaded_image.jpg"

        # ✅ Save the image in binary mode
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as f:
            f.write(response.content)

        # ✅ Success message
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()
