try:
    with open("sample.txt", "rt") as file:
        content = file.readlines()
        print("Reading file content:")
        for line in content:
            lineStrip = line.strip()
            print(f"Line {content.index(line) + 1}: {lineStrip}")
except FileNotFoundError:
    print("ERROR: The file 'sample.txt' was not found.")