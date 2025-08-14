import os
import sys
import time
from doctr.io import DocumentFile
from doctr.models import ocr_predictor

def process_image_with_doctr(image_path):
    """
    Takes an image file path, performs OCR using DocTR, and returns the
    extracted text.
    """
    try:

        model = ocr_predictor(pretrained=True)
    except Exception as e:
        print(f"Error: Failed to load DocTR model. Details: {e}")
        return None

    try:

        doc = DocumentFile.from_images([image_path])

        result = model(doc)
    except Exception as e:
        print(f"Error: Failed during image processing with DocTR. Details: {e}")
        return None


    output = result.export()
    full_text = ""
    
    for page in output['pages']:
        for block in page['blocks']:
            for line in block['lines']:
                full_text += " ".join([word['value'] for word in line['words']]) + " "
    
    return full_text.strip()

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Error: No image file path provided.")
        print("Usage: python DocTR_raw.py <path_to_your_image>")
        sys.exit(1)

    input_file_path = sys.argv[1]

    
    if not os.path.exists(input_file_path):
        print(f"Error: The file '{input_file_path}' was not found.")
        sys.exit(1)

    
    extracted_text = process_image_with_doctr(input_file_path)

    if extracted_text is not None:
        # Print the final extracted text to standard output.
        # The Flask app will capture this output.
        print(extracted_text)
