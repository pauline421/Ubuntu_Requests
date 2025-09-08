import requests
import os
from urllib.parse import urlparse

def main():
    url = input("Please enter the image URL: ").strip()
    try:
        os.makedirs("Fetched_Images", exist_ok=True)
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or "." not in filename:
            filename = "images.jpg"
        
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, "wb") as f:
            f.write(response.content)
            
        print(f"Image successfully fetched: {filename}")
        print(f"Image saved to {filepath}")
    except requests.exceptions.ConnectionError:
        print("Connection error!!. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later!")  
    except requests.exceptions.MissingSchema:
        print("Invalid URL! Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP protocol error: {e}")
    except Exception as e:
        print(f"Please try again! An unexpected error occurred: {e}")

main()
