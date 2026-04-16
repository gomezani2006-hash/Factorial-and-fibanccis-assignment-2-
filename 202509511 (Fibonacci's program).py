def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative positions")
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

def main():
    print("Fibonacci Calculator - Enter 'q' to quit")
    while True:
        user_input = input("\nEnter a position n to get the nth Fibonacci number or 'q' to quit: ")
        
        if user_input.lower() == 'q':
            print("Goodbye!")
            break
            
        try:
            num = int(user_input)
            result = fibonacci(num)
            print(f"Fibonacci({num}) = {result}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception:
            print("Error: Please enter a valid integer or 'q' to quit")

if __name__ == "__main__":
    main()