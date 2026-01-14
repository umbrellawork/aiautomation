# aiautomation

AI related automation

## File Translation to Hindi

This script translates text files to Hindi and saves them with "_hindi" appended to the filename.

### Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Usage

#### Command Line

```bash
python translate_to_hindi.py <file_path>
```

#### Example

```bash
python translate_to_hindi.py document.txt
```

This will create `document_hindi.txt` in the same folder.

#### As a Module

You can also import and use the function in your own Python code:

```python
from translate_to_hindi import translate_file_to_hindi

# Translate a file
output_path = translate_file_to_hindi("path/to/your/file.txt")
```

### Features

- Automatically detects the source language
- Handles large files by splitting into chunks (with proper data preservation)
- Preserves file encoding (UTF-8)
- Creates output file in the same directory with "_hindi" appended before the extension
- Consistent error handling - falls back to original text on translation errors
- No data loss when chunking large files

### Notes

- The script uses Google Translate API (via deep-translator library)
- Large files are automatically split into chunks for translation
- The output file uses UTF-8 encoding to properly display Hindi characters
- Error handling ensures no data loss - original text is preserved if translation fails
