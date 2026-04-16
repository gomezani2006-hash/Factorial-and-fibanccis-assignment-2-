def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def main():
    print("Factorial Calculator - Enter 'q' to quit")
    while True:
        user_input = input("\nEnter a non-negative integer or 'q' to quit: ")
        
        if user_input.lower() == 'q':
            print("Goodbye!")
            break
            
        try:
            num = int(user_input)
            print(f"Factorial of {num} is: {factorial(num)}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception:
            print("Error: Please enter a valid integer or 'q' to quit")

if __name__ == "__main__":
    main()