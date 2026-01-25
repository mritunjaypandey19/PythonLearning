def count_letter_occurrences(s, letter):
    return s.count(letter)


# Example usage
text = input("Enter a string: ")
char = input("Enter the letter to count: ")
count = count_letter_occurrences(text, char)
print(f"The letter '{char}' appears {count} times in the string.")

print("Mritunjayiii".count('i'))
