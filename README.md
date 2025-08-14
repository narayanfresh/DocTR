# DocTR OCR Pipeline

A Flask-based web service that provides OCR (Optical Character Recognition) capabilities using the DocTR library. This service can process multiple images and extract text with latency measurements.

## Features

- **Multi-image Processing**: Upload and process multiple images simultaneously
- **RESTful API**: Simple HTTP POST endpoint for OCR processing
- **Latency Measurement**: Track processing time for each image
- **Error Handling**: Robust error handling for individual file failures
- **Multiple Format Support**: Supports PNG, JPG, JPEG, GIF, TIFF, and BMP formats

## Installation

1. Clone the repository:
```bash
git clone <your-repository-url>
cd docTR_pipeline
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Flask Application

Start the Flask server:
```bash
python app.py
```

The server will start on `http://localhost:5000` by default.

### API Endpoint

**POST** `/ocr`

Upload images for OCR processing.

**Request:**
- Content-Type: `multipart/form-data`
- Body: Form data with key `files[]` containing image files

**Example using curl:**
```bash
curl -X POST -F "files[]=@image1.png" -F "files[]=@image2.jpg" http://localhost:5000/ocr
```

**Response:**
```json
[
  {
    "filename": "image1.png",
    "ocr_output": "Extracted text from the image...",
    "latency_ms": 1250.45
  },
  {
    "filename": "image2.jpg",
    "ocr_output": "More extracted text...",
    "latency_ms": 980.32
  }
]
```

### Standalone OCR Script

You can also use the OCR functionality directly:

```bash
python ocr_main.py path/to/your/image.jpg
```

This will output the extracted text to stdout.

## Project Structure

```
docTR_pipeline/
├── app.py              # Flask web application
├── ocr_main.py         # Standalone OCR script
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── uploads/           # Directory for uploaded images (created automatically)
```

## Dependencies

- **Flask**: Web framework for the API
- **DocTR**: OCR library for text extraction
- **PyTorch**: Deep learning framework (required by DocTR)
- **OpenCV**: Image processing
- **Pillow**: Image handling
- **NumPy**: Numerical computing

## Error Handling

The service handles various error scenarios:
- Invalid file types
- Missing files in request
- OCR processing failures
- File upload errors

Each error is reported individually, allowing successful processing of other files even if some fail.

## Performance

- Processing time is measured and reported for each image
- Latency is reported in milliseconds
- The service can handle multiple images in a single request

## Development

To run in development mode:
```bash
python app.py
```

The Flask app runs in debug mode by default for development purposes.

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]
