try:
    with open("output.txt", "a") as file:
        firstInput = input("Enter text to write to the file: ")
        file.write(firstInput + "\n")
        print("Data successfully written to output.txt.\n")

        secondInput = input("Enter additional text to append: ")
        file.write(secondInput + "\n")
        print("Data successfully appended.\n")

    print("Final content of output.txt:")
    with open("output.txt", "r") as file:
        for line in file:
            print(line.strip())

except Exception as e:
    print(f"An error occurred: {e}")
