# ubuntu_image_fetcher.py

import requests   # Library for making HTTP requests to fetch images
import os         # Library for handling directory and file paths
from urllib.parse import urlparse  # To extract filename from a URL

def main():
    # Step 1: Friendly welcome message
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Step 2: Ask user for the image URL
    url = input("Please enter the image URL: ")
    
    try:
        # Step 3: Create a directory named "Fetched_Images" if it doesn’t exist already
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Step 4: Send a GET request to fetch the image
        response = requests.get(url, timeout=10)
        
        # Step 5: Check if the response status is OK (200)
        response.raise_for_status()  # If not OK, it will raise an error
        
        # Step 6: Extract the filename from the given URL
        parsed_url = urlparse(url)  # Breaks URL into components
        filename = os.path.basename(parsed_url.path)  # Get the file name part
        
        # Step 7: If URL does not contain a filename, give a default name
        if not filename:
            filename = "downloaded_image.jpg"
            
        # Step 8: Build the complete path to save inside "Fetched_Images" folder
        filepath = os.path.join("Fetched_Images", filename)
        
        # Step 9: Save the image in binary mode to preserve data
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        # Step 10: Print success message to the user
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
    
    # Step 11: Handle connection-related errors (e.g., no internet, bad URL)
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    
    # Step 12: Handle any other type of unexpected error
    except Exception as e:
        print(f"✗ An error occurred: {e}")

# Step 13: Run the program if this script is executed directly
if __name__ == "__main__":
    main()
