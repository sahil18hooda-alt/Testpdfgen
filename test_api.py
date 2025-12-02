import requests
import time

def test_api():
    url = "http://localhost:8000/generate-pdf"
    payload = {
        "text": "This is a sample text for the PDF generation API.\nIt should have multiple lines.\nAnd a watermark.\nAnd page numbers."
    }
    
    # Wait for server to start
    time.sleep(2)
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        print(f"Success! Response: {data}")
        
        # Verify file exists
        download_url = data["download_url"]
        print(f"Download URL: {download_url}")
        
        # Try to download the file
        file_response = requests.get(download_url)
        file_response.raise_for_status()
        print("File downloaded successfully.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_api()
