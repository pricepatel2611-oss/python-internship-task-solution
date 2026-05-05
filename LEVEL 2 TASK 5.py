import string

def count_words(filename):
    word_count = {}

    try:
        with open(filename, 'r') as file:
            text = file.read().lower()

            # Remove punctuation
            text = text.translate(str.maketrans('', '', string.punctuation))

            words = text.split()

            # Count each word
            for word in words:
                word_count[word] = word_count.get(word, 0) + 1

        # Display results in alphabetical order
        for word in sorted(word_count):
            print(f"{word}: {word_count[word]}")

    except FileNotFoundError:
        print("File not found. Please check the file name.")


# Example usage
filename = input("Enter the file name: ")
count_words(filename)
