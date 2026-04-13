import re

# Part 1: Extract Email Addresses
def extract_emails(text):
    # Use re.findall() to find all email addresses and return them as a list.
    email_pattern = r'\b[a-zA-Z0-9]+(?:[._%+-][a-zA-Z0-9]+)*@[a-zA-Z0-9][a-zA-Z0-9.-]*\.[a-zA-Z]{2,}\b'
    return re.findall(email_pattern, text)

# Part 2: Validate Phone Numbers
def validate_phone_numbers(phone_numbers):
    # Use re.match() to check if each phone number is valid and return a list of valid phone numbers.
    phone_pattern = r'^(?:\d{10}|\(?\d{3}\)?[\s\-]*\d{3}[\s\-]*\d{4})$'
    valid_numbers = [number for number in phone_numbers if re.match(phone_pattern, number)]
    return valid_numbers

# Part 3: Find Dates
def find_dates(text):
    # Use re.finditer() to find all date occurrences and return them as a list.
    date_pattern = r'\d{2}/\d{2}/\d{4}'
    return list(re.finditer(date_pattern, text))

# Part 4: Replace Names
def format_phone_numbers(text):
    # TODO: Write a regex pattern to find phone numbers and replace them with format (xxx) xxx-xxxx
    # Use re.sub() to perform the substitution and return the modified text.
    def format_match(match):
        digits = re.sub(r'\D', '', match.group())
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        return match.group()
    phone_pattern = r'\b\d{10}\b|\(?\d{3}\)?[\s\-]*\d{3}[\s\-]*\d{4}'
    return re.sub(phone_pattern, format_match, text)

# Testing your functions
if __name__ == "__main__":
    sample_text = """
    John Doe's email is john@example.com, and he has two phone numbers: 123-456-7890 and 987-654-3210.
    Some important dates are 01/25/2023 and 12/31/2023.
    """

    # Test Part 1: Extract Email Addresses
    email_addresses = extract_emails(sample_text)
    print("Email Addresses:", email_addresses)

    # Test Part 2: Validate Phone Numbers
    phone_numbers = ["123-456-7890", "987-654-3210", "555-5555", "1-800-123-4567"]
    valid_numbers = validate_phone_numbers(phone_numbers)
    print("Valid Phone Numbers:", valid_numbers)

    # Test Part 3: Find Dates
    date_occurrences = find_dates(sample_text)
    print("Date Occurrences:", [match.group() for match in date_occurrences])

    # Test Part 4: Format Phone Numbers
    formatted_text = format_phone_numbers(sample_text)
    print("Formatted Text:")
    print(formatted_text)
