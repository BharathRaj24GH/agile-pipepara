import sys

def add_numbers(a, b):
    return a + b

def main():
    if len(sys.argv) != 3:
        print("Usage: python script_name.py <number1> <number2>")
        sys.exit(1)

    try:
        num1 = int(sys.argv[1])
        num2 = int(sys.argv[2])
        
        result = add_numbers(num1, num2)

        print("=================================")
        print("        Addition Result          ")
        print("=================================")
        print(f"First Number  : {num1}")
        print(f"Second Number : {num2}")
        print(f"Sum           : {result}")
        print("=================================")

    except ValueError:
        print("Error: Please provide valid integers as arguments.")
        sys.exit(1)

if __name__ == "__main__":
    main()
