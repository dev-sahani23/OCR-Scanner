# OCR Scanner

A modern GUI application for extracting text from images using Python, Tesseract OCR, and CustomTkinter.

![OCR Scanner Screenshot](screenshot/OCR%20project.png)

## Features
- **Modern UI**: Built with `customtkinter` for a clean, dark-mode friendly interface.
- **Image Preview**: View the selected image before processing.
- **Text Extraction**: Uses Tesseract OCR to extract text from images.
- **Clipboard Support**: Easily copy extracted text to the clipboard.
- **Theme Support**: Toggle between Light, Dark, and System appearance modes.

## Prerequisites

1.  **Python 3.x**
2.  **Tesseract-OCR**: This application requires Tesseract to be installed on your system.
    -   **Windows**: Download and install from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
    -   *Note*: The app expects Tesseract at `C:\Program Files\Tesseract-OCR\tesseract.exe`. If you install it elsewhere, update the path in `ocr.py`.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/ocr-scanner.git
    cd ocr-scanner
    ```

2.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the application:
```bash
python ocr.py
```

1.  Click **Select Image** to choose an image file (PNG, JPG, BMP, etc.).
2.  Wait for the processing to complete.
3.  View the extracted text in the text box.
4.  Click **Copy Text** to copy the result to your clipboard.

## License
MIT
