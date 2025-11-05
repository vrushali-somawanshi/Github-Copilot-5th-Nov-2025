#This is a demo Python application
def is_even(number):
    """
    Check if a given number is even.
    
    Args:
        number (int): The number to check
    
    Returns:
        bool: True if number is even, False if odd
    """
    return number % 2 == 0

def main():
    """
    Main function to interact with the user.
    
    Prompts the user to enter a number using input(), checks if the number is even or odd,
    and prints the result.
    """
    try:
        # Get input from user
        num = int(input("Enter a number: "))
        
        # Check if number is even or odd
        if is_even(num):
            print(f"{num} is an even number")
        else:
            print(f"{num} is an odd number")
            
    except ValueError:
        print("Please enter a valid integer number")

if __name__ == "__main__":
    main()