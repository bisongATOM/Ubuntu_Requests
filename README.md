[README (1).md](https://github.com/user-attachments/files/22235661/README.1.md)

# Image Fetcher

A simple Python script that downloads an image from a provided URL and saves it into a `Fetched_Images` directory.

## Features
- Prompts the user for an image URL.
- Creates a `Fetched_Images` directory if it doesn't exist.
- Downloads the image using the `requests` library.
- Extracts the filename from the URL or generates one if missing.
- Saves the image in binary mode.
- Handles errors gracefully (invalid URL, HTTP errors, timeouts, connection errors).

## Requirements
- Python 3.x
- `requests` library

## Installation
1. Clone or download this repository.
2. Install the required library:
   ```bash
   pip install requests
   ```

## Usage
Run the script:
```bash
python fetch_image.py
```
Enter a valid image URL when prompted. The image will be saved in the `Fetched_Images` folder.

## Example
```text
Enter the image URL: https://example.com/sample.jpg
✅ Image downloaded successfully: Fetched_Images/sample.jpg
```

## Error Handling
The script handles:
- Invalid URL format
- HTTP errors (404, 500, etc.)
- Connection issues
- Timeouts
- Unexpected errors

## License
This project is licensed under the MIT License.
