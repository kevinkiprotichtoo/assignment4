def modify_file_content(content):
    # Example modification: convert to uppercase
    return content.upper()

try:
    # Ask user for input file name
    input_filename = input("Enter the name of the file to read from: ")

    # Open and read the file
    with open(input_filename, "r") as infile:
        original_content = infile.read()

    # Modify the content
    modified_content = modify_file_content(original_content)

    # Ask user for output file name
    output_filename = input("Enter the name of the file to write to: ")

    # Write modified content to the new file
    with open(output_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f"\n✅ File '{output_filename}' written successfully!")

except FileNotFoundError:
    print("❌ Error: The file you specified does not exist.")
except PermissionError:
    print("❌ Error: You don't have permission to access the file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
