def main():
    print("=== Python File CLI ===")
    print("1. Open a file")
    print("2. Read a file")
    print("3. Edit content and save to a new file")
    print("0. Exit")

    filename = None
    content = None

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            filename = input("Enter filename to open: ").strip()
            try:
                with open(filename, "rb") as f:
                    content = f.read()
                print(f"✅ File '{filename}' opened successfully!")
            except FileNotFoundError:
                print("❌ Error: File not found.")
                filename = None
                content = None
            except PermissionError:
                print("❌ Error: Permission denied.")
                filename = None
                content = None
            except Exception as e:
                print("❌ Unexpected error:", e)
                filename = None
                content = None

        elif choice == "2":
            if content is None:
                print("⚠️ No file opened yet. Use option 1 first.")
            else:
                try:
                    # Try to decode as text for display
                    print("\n--- File Content ---")
                    print(content.decode(errors="replace"))
                    print("--- End of File ---")
                except Exception:
                    print("⚠️ Cannot display binary file content.")

        elif choice == "3":
            if content is None:
                print("⚠️ No file opened yet. Use option 1 first.")
            else:
                try:
                    # Ask user for modification text
                    modification = input("Enter text to append to new file: ")

                    # Split name + extension manually
                    if "." in filename:
                        parts = filename.rsplit(".", 1)
                        base, ext = parts[0], "." + parts[1]
                    else:
                        base, ext = filename, ""

                    new_filename = base + "_modified" + ext

                    with open(new_filename, "wb") as f:
                        f.write(content)
                        f.write(b"\n")
                        f.write(modification.encode())

                    print(f"✅ Modified file saved as '{new_filename}'")
                except Exception as e:
                    print("❌ Error writing modified file:", e)

        elif choice == "0":
            print("👋 Exiting CLI. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
