import data
import frequency as fr
import utils as ut

def encrypt(text, shift): 
    """
    Encrypts a text using the Caesar cipher.

    Args:
        text: string to encrypt, can contain spaces, symbols and uppercase letters
        shift: integer between 0 and 25, number of positions to shift

    Returns:
        str: encrypted text, preserving spaces, symbols and original case
    """
    text_cr = list(text)
    for i, l in enumerate(text): 
        if l.isalpha():
            upper = False
            if l.isupper():
                upper = True
            clean = l.lower()
            index = (data.alphabet.index(clean) + shift) % 26
            lettre_cr = data.alphabet[index]
            if upper: 
                lettre_cr = lettre_cr.upper()
            text_cr[i] = lettre_cr
    return ''.join(text_cr)

def decrypt(text, shift): 
    """
    Decrypts a Caesar cipher text given the shift key.

    Args:
        text: encrypted string, can contain spaces, symbols and uppercase letters
        shift: integer between 0 and 25, number of positions to shift back

    Returns:
        str: decrypted text, preserving spaces, symbols and original case
    """
    text_cr = list(text)
    for i, l in enumerate(text): 
        if l.isalpha():
            upper = False
            if l.isupper():
                upper = True
            clean = l.lower()
            index = (data.alphabet.index(clean) - shift) % 26
            lettre_cr = data.alphabet[index]
            if upper: 
                lettre_cr = lettre_cr.upper()
            text_cr[i] = lettre_cr
    return ''.join(text_cr)

def crack(text): 
    """
    Attempts to crack a Caesar cipher without knowing the shift key.
    Tries all 25 possible shifts and scores each result using
    chi-squared frequency analysis against standard English.

    Args:
        text: encrypted string to crack

    Returns:
        tuple: (decrypted_text, best_shift) where best_shift is the most
               likely key based on English letter frequency analysis
    """
    score_min = float('inf')
    best_shift = 0
    decrypted_text = text
    for shift in range(26): 
        text_cr = decrypt(text, shift)
        text_cr_formated = ut.clean_text(text_cr)
        score = fr.chi_squared_score(text_cr_formated)
        if score < score_min: 
            score_min = score
            best_shift = shift
            decrypted_text = text_cr
    return (decrypted_text, best_shift)
            
    
def main(): 
    text = "Hello Word"
    text_cryp = encrypt(text, 3)
    print(text_cryp)
    decrypted_text,best_shift = crack("Khoor Zrug")
    print(f"result is {decrypted_text} with {best_shift}")
    return 0