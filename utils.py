def clean_text(text): 
    """
    Cleans the text by removing spaces and symbols, and converting to lowercase.

    Args:
        text: string to be cleaned
    Returns:
        string: cleaned text
    """
    text_lowercase = [x.lower() for x in text if x.isalpha() ]
    return ''.join(text_lowercase)
