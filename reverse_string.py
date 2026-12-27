def reverse_string(s: str) -> str:
    """Return the reversed version of the given string."""
    return s[::-1]


if __name__ == "__main__":
    text = input("Enter a string: ")
    print("Reversed string:", reverse_string(text))
