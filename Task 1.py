filename = "sample.txt"

try:
    with open(filename, "r") as file:
        print("Reading file content:")
        for line_no, line in enumerate(file, start=1):
            print(f"Line {line_no}: {line.strip()}")

except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
