def calculator():
    print("=== Simple Calculator ===")
    print("Operations: + (add), - (subtract), * (multiply), / (divide)")
    
    while True:
        try:
            # Get input from user
            num1 = float(input("\nEnter the first number: "))
            num2 = float(input("Enter the second number: "))
            
            op = input("Enter the operation (+, -, *, /): ").strip()
            
            # Perform calculation based on operation
            if op == '+':
                result = num1 + num2
                print(f"{num1} + {num2} = {result}")
            
            elif op == '-':
                result = num1 - num2
                print(f"{num1} - {num2} = {result}")
            
            elif op == '*':
                result = num1 * num2
                print(f"{num1} * {num2} = {result}")
            
            elif op == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed")
                else:
                    result = num1 / num2
                    print(f"{num1} / {num2} = {result}")
            
            else:
                print("Invalid operation! Please choose +, -, *, or /.")
                continue  # Skip asking for another calculation if input was invalid
            
            # Ask if user wants to do another calculation
            again = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
            if again != 'yes' and again != 'y':
                print("Thank you for using the calculator. Goodbye")
                break
                
        except ValueError:
            print("Invalid input Please enter valid numbers.")

# Run the calculator
if __name__ == "__main__":
    calculator()