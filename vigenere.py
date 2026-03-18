import data
import utils as ut
import frequency as fr
import cesar 

def encrypt(text, key):
    key = ut.clean_text(key)
    text_cr = list(text)
    j = 0
    for i, l in enumerate(text): 
        if l.isalpha():
            upper = False
            if l.isupper():
                upper = True
            clean = l.lower()
            i_key = j % len(key)
            lettre_key = key[i_key]
            shift = data.alphabet.index(lettre_key)
            index = (data.alphabet.index(clean) + shift) % 26
            lettre_cr = data.alphabet[index]
            if upper: 
                lettre_cr = lettre_cr.upper()
            text_cr[i] = lettre_cr
            j += 1
    return ''.join(text_cr)

def decrypt(text, key):
    key = ut.clean_text(key)
    text_cr = list(text)
    j = 0
    for i, l in enumerate(text): 
        if l.isalpha():
            upper = False
            if l.isupper():
                upper = True
            clean = l.lower()
            i_key = j % len(key)
            lettre_key = key[i_key]
            shift = data.alphabet.index(lettre_key)
            index = (data.alphabet.index(clean) - shift) % 26
            lettre_cr = data.alphabet[index]
            if upper: 
                lettre_cr = lettre_cr.upper()
            text_cr[i] = lettre_cr
            j += 1
    return ''.join(text_cr)

def guess_key_length(text): 
    text = ut.clean_text(text)
    max_len = 20
    scores = {}

    for N in range(1, max_len):
        count = 0
        for i in range(len(text) - N):
            if text[i] == text[i + N]:
                count += 1
        scores[N] = count
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    #print(sorted_scores[:10])
    return [x[0] for x in sorted_scores[:5]]

def guess_key(text, length):
    text = ut.clean_text(text)
    key = list()
    for i in range(length): 
            group = text[i::length]
            best_shift = 0
            best_score = float('inf')
            for shift in range(26): 
                decrypted_group = cesar.decrypt(group, shift)  # ← расшифровываем
                score = fr.chi_squared_score(decrypted_group)   # ← считаем score расшифрованного
                if score < best_score: 
                    best_score = score
                    best_shift = shift
            key.append(data.alphabet[best_shift])
    return ''.join(key)

def crack(text):
    text_clean = ut.clean_text(text)
    lengths = guess_key_length(text)
    min_length = min(lengths)
    key = guess_key(text, min_length)
    decrypted = decrypt(text, key)
    return (decrypted, key)

def main():
    text = encrypt("""In the kitchen, I watched him put a pink blob into a metal box. After thirty minutes, it had turned brown. I wanted to smell it, so I opened the glass door. The heat rushed over my face and I shrieked. I didn’t know it was an oven, and I didn’t remember that ovens were hot.
    The doctors told me that I had been very unlucky. It’s common for people to struggle with some memories after brain surgery. But losing all your memories – everything – is extremely rare.""", "key")
    #print(text)
    resp = decrypt(text, "key")
    #print(resp)

    decrypted, key = crack(text)
    print(f"{key} \n {decrypted}")
    

main()

