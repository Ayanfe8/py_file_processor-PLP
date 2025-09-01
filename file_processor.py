def process_file():
    # Ask the user for the input filename
    filename = input("Enter the filename to process: ")

    try:
        # Try to open and read the file
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except PermissionError:
        print(f"Error: Permission denied. Cannot read this file.")
    except IOError:
        print(f"Error: Could not read file '{filename}'.")
    except Exception as e:
        print(f"Error: An unexpected error occurred while processing '{filename}': {e}")

    # Count words
    words = content.split()
    word_count = len(words)

    # Convert to uppercase
    processed_content = content.upper()

    # Write processed content to output.txt
    try:
        with open("output.txt", "w", encoding='utf-8') as out:
            out.write("PROCESSED TEXT:\n")
            out.write(processed_content + "\n\n")
            out.write(f"WORD COUNT: {word_count}\n")
        print("✅ Success! The file 'output.txt' has been created.")
    except IOError:
        print("Error: Could not write to 'output.txt'.")

if __name__ == "__main__":
    process_file()
        
    


