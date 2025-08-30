# Ask user for a filename
filename = input("Enter the filename to read: ")

try:
    # Open and read the file
    file = open(filename, "r")
    data = file.read()
    file.close()

    print("\nOriginal File Content:\n")
    print(data)

    # Modify the content (example: uppercase everything)
    modified_data = data.upper()

    # Write modified content into a new file
    new_filename = "modified_" + filename
    new_file = open(new_filename, "w")
    new_file.write(modified_data)
    new_file.close()

    print(f"\n✅ Modified content written to {new_filename}")

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ Unexpected error: {e}")
