import re


def clean_text(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    # Remove extra spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Remove multiple blank lines
    text = re.sub(r"\n+", "\n", text)

    # Remove unwanted characters
    text = re.sub(r"[^\w\s.,!?;:'\"()\-]", "", text)

    # Remove spaces at beginning and end
    text = text.strip()

    return text