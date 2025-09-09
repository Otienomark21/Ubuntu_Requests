import requests
import os
from urllib.parse import urlparse
from datetime import datetime

def main():
    """
    Main function to run the Ubuntu Image Fetcher program.
    """
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URL: ")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image with a timeout to respect the remote server
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Extract filename from URL or generate a unique one with a timestamp
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename is available in the URL, create a unique, timestamped name
        if not filename or '.' not in filename:
            file_extension = ".jpg"  # Default to jpg if no extension is found
            filename = f"image_{datetime.now().strftime('%Y%m%d%H%M%S')}{file_extension}"
        
        # Define the full path to save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        # Save the image in binary write mode
        # Using response.content loads the whole image into memory, suitable for smaller files
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"\n✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        print(f"\n✗ Connection error: {e}")
        print("Please check the URL or your network connection.")
    except Exception as e:
        print(f"\n✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
