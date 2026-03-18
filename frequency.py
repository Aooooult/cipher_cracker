import data

def chi_squared_score(text:str):
    """
    Calculates how similar the letter distribution of text
    is to standard English frequency.

    Args:
        text: lowercase string, only a-z, no spaces or symbols

    Returns:
        float: chi-squared score, lower = more English-like.
               Returns float('inf') if text is empty.
    """
    lettres = {c: 0 for c in data.ENGLISH_FREQ}
    total = 0
    for i in text: 
        if i in lettres: 
            lettres[i] += 1
        total += 1
    if total == 0: 
        return -1
    scores = 0
    for key in lettres: 
        lettres[key] /= total
        if data.ENGLISH_FREQ[key] > 0:
            score = (lettres[key] - data.ENGLISH_FREQ[key]) ** 2 / data.ENGLISH_FREQ[key]
            scores += score
    return scores
    


