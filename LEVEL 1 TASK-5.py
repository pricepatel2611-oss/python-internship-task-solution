def is_palindrome(text):
    # Remove spaces and convert to lowercase
    cleaned = text.replace(" ", "").lower()
    
    # Check if the string is the same forward and backward
    return cleaned == cleaned[::-1]


# Example usage
user_input = input("Enter a string: ")

if is_palindrome(user_input):
    print("It is a palindrome")
else:
    print("It is not a palindrome")
