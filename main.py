
import sys
from A10_TLib import bubbleSort, readValues, displayValues


def main():
    print("Program starting.")

    # Get filename from CLI or user input
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        print(f"The filename '{filename}' was passed via CLI.")
    else:
        filename = input("Insert filename: ")

    # Read values from file
    values = readValues(filename)

    # Display original values
    displayValues(filename, values, "Raw")

    # Ascending order
    ascending_values = values.copy()
    bubbleSort(ascending_values, True)
    displayValues(filename, ascending_values, "Ascending")

    # Descending order
    descending_values = values.copy()
    bubbleSort(descending_values, False)
    displayValues(filename, descending_values, "Descending")


if __name__ == "__main__":
    main()
