#!/usr/bin/env python3
"""
File Translation Script to Hindi
Takes a file as input, translates the entire text to Hindi,
and saves it with "_hindi" appended before the file extension.
"""

import os
import sys
from pathlib import Path
from deep_translator import GoogleTranslator


def translate_file_to_hindi(file_path):
    """
    Translates a file's content to Hindi and saves it with "_hindi" appended.
    
    Args:
        file_path (str): Path to the file to translate
        
    Returns:
        str: Path to the translated file, or None if error occurred
    """
    try:
        # Convert to Path object for easier manipulation
        file_path = Path(file_path)
        
        # Check if file exists
        if not file_path.exists():
            print(f"Error: File '{file_path}' does not exist.")
            return None
        
        # Check if file is readable
        if not file_path.is_file():
            print(f"Error: '{file_path}' is not a valid file.")
            return None
        
        # Read the file content
        print(f"Reading file: {file_path}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            # Try with different encoding if UTF-8 fails
            print("UTF-8 encoding failed, trying with latin-1...")
            with open(file_path, 'r', encoding='latin-1') as f:
                content = f.read()
        
        if not content.strip():
            print("Warning: File is empty. Creating empty translated file.")
        
        # Translate content to Hindi
        print("Translating to Hindi...")
        translator = GoogleTranslator(source='auto', target='hi')
        
        # Handle large files by splitting into chunks if needed
        # Google Translate has character limits, so we'll split if content is too long
        max_chunk_size = 5000  # Safe chunk size for translation
        translated_parts = []
        
        if len(content) > max_chunk_size:
            print(f"File is large ({len(content)} characters). Translating in chunks...")
            # Fixed: Use index-based approach instead of character-by-character iteration
            # to avoid data loss when splitting chunks
            chunks = []
            start_idx = 0
            
            while start_idx < len(content):
                end_idx = min(start_idx + max_chunk_size, len(content))
                
                # If not at the end, try to find a good break point
                if end_idx < len(content):
                    # Look for sentence endings or newlines within the last 20% of the chunk
                    search_start = max(start_idx, end_idx - int(max_chunk_size * 0.2))
                    chunk_text = content[start_idx:end_idx]
                    
                    # Try to break at sentence end (period followed by space/newline)
                    last_period = chunk_text.rfind('. ')
                    if last_period == -1:
                        last_period = chunk_text.rfind('.\n')
                    if last_period == -1:
                        last_period = chunk_text.rfind('.\r\n')
                    
                    # Try to break at newline if no period found
                    if last_period == -1:
                        last_newline = chunk_text.rfind('\n')
                        if last_newline > max_chunk_size * 0.7:  # Only use if it's a good break point
                            last_period = last_newline
                    
                    # Adjust end_idx if we found a good break point
                    if last_period > max_chunk_size * 0.7:
                        end_idx = start_idx + last_period + 1
                
                # Extract chunk and move to next
                chunk = content[start_idx:end_idx]
                chunks.append(chunk)
                start_idx = end_idx
            
            # Translate each chunk
            for i, chunk in enumerate(chunks):
                print(f"Translating chunk {i+1}/{len(chunks)}...")
                try:
                    translated_chunk = translator.translate(chunk)
                    translated_parts.append(translated_chunk)
                except Exception as e:
                    print(f"Error translating chunk {i+1}: {e}")
                    # Consistent error handling: fall back to original text
                    translated_parts.append(chunk)
        else:
            # Translate entire content at once
            try:
                translated_content = translator.translate(content)
                translated_parts.append(translated_content)
            except Exception as e:
                print(f"Error during translation: {e}")
                # Consistent error handling: fall back to original text instead of returning None
                print("Falling back to original text due to translation error.")
                translated_parts.append(content)
        
        # Combine translated parts
        translated_content = "".join(translated_parts)
        
        # Create output filename with "_hindi" appended before extension
        file_stem = file_path.stem
        file_suffix = file_path.suffix
        output_filename = f"{file_stem}_hindi{file_suffix}"
        output_path = file_path.parent / output_filename
        
        # Write translated content to new file
        print(f"Saving translated file: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(translated_content)
        
        print(f"Translation complete! Output saved to: {output_path}")
        return str(output_path)
        
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
        return None


def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        print("Usage: python translate_to_hindi.py <file_path>")
        print("Example: python translate_to_hindi.py document.txt")
        sys.exit(1)
    
    file_path = sys.argv[1]
    result = translate_file_to_hindi(file_path)
    
    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
