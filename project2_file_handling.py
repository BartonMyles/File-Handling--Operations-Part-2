def part1_write_file():
    with open("data.txt", "w") as f:
        f.write("HelloWorld\nThis is Part 1\n")
    print("✅ File created and initial content written.")

def part1_read_first_line():
    with open("data.txt", "r") as f:
        line = f.readline()
    print("📄 First line:", line)

def part1_read_all_lines():
    with open("data.txt", "r") as f:
        lines = f.readlines()
    print("📄 All lines:")
    for line in lines:
        print(line, end="")

def part1_read_first_five_chars():
    with open("data.txt", "r") as f:
        chars = f.read(5)
    print("📄 First 5 characters:", chars)


def part2_append_file():
    with open("data.txt", "a") as f:
        f.write("\nThis line is appended in Part 2.")
    print("✅ Text appended successfully.")

def part2_read_full_file():
    with open("data.txt", "r") as f:
        content = f.read()
    print("📄 Full file content:\n", content)

def part2_read_first_n_chars(n):
    with open("data.txt", "r") as f:
        chars = f.read(n)
    print(f"📄 First {n} characters:", chars)


def main():
    while True:
        print("\n=== File Handling Project (Part 1 & Part 2) ===")
        print("1. Write initial content (overwrite)")
        print("2. Read first line")
        print("3. Read all lines")
        print("4. Read first 5 characters")
        print("5. Append new content")
        print("6. Read full file content")
        print("7. Read first N characters")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            part1_write_file()
        elif choice == "2":
            part1_read_first_line()
        elif choice == "3":
            part1_read_all_lines()
        elif choice == "4":
            part1_read_first_five_chars()
        elif choice == "5":
            part2_append_file()
        elif choice == "6":
            part2_read_full_file()
        elif choice == "7":
            n = int(input("Enter number of characters to read: "))
            part2_read_first_n_chars(n)
        elif choice == "8":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
