# Error Handling Lab 🧪
# This program asks the user for a filename and handles errors if it doesn’t exist or can’t be read.

def main():
    # Ask the user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the file
        with open(filename, "r") as infile:
            content = infile.read()
        print("\n✅ File content successfully read:\n")
        print(content)

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
