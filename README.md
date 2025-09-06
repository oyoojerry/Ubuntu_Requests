# Ubuntu Image Fetcher

A simple Python command-line tool for downloading and saving images from the web with mindful digital practices.

## Features

- Downloads images from any provided URL
- Automatically creates a dedicated `Fetched_Images` folder for organization
- Handles various error scenarios including network issues and invalid URLs
- Preserves original filename from URL or uses a default name
- Provides clear user feedback throughout the process

## Prerequisites

- Python 3.x
- Internet connection

## Installation

1. Clone or download the script to your local machine
2. Install the required dependency:

```bash
pip install requests
```

## Usage

1. Run the script in your terminal:

```bash
python ubuntu_image_fetcher.py
```

2. When prompted, enter the full URL of the image you want to download
3. The script will automatically:
   - Create a `Fetched_Images` directory (if it doesn't exist)
   - Download the image
   - Save it with the original filename or a default name
   - Provide confirmation upon successful download

## Example

```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URL: https://example.com/path/to/image.jpg
✓ Successfully fetched: image.jpg
✓ Image saved to Fetched_Images/image.jpg

Connection strengthened. Community enriched.
```

## Error Handling

The script handles various error conditions including:
- Network connection issues
- Invalid URLs
- HTTP errors (404, 403, etc.)
- File permission errors
- Timeout requests

## File Structure

After running the script, your project directory will contain:
```
├── ubuntu_image_fetcher.py
└── Fetched_Images/
    └── downloaded_image.jpg
```

## Notes

- Images are saved in binary format to preserve quality
- The script will overwrite existing files with the same name
- Default image format is JPG but will preserve the original extension when available

## License

This tool is provided for educational and personal use. Please ensure you have appropriate rights to download and use any images fetched with this tool.
