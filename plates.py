
def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Check length
    if len(s) < 2 or len(s) > 6:
        return False

    # Check first two characters are letters
    if not s[:2].isalpha():
        return False

    # Check that plate contains only letters and numbers
    if not s.isalnum():
        return False

    # Check numbers
    for i in range(2, len(s)):
        if s[i].isdigit():
            if s[i] == "0" and not s[i - 1].isdigit():
                return False

            if not s[i:].isdigit():
                return False

            break

    return True


if __name__ == "__main__":
    main()
