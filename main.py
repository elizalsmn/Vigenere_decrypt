import math
x = "BEZRLEKVUPVKHQWZFPVZMHDJMSHNHCVKHQWZFPVZMHDJMSHRZPRWPTVUHXLKPLVKAPDXXZIWHZOZLSQVLDLKPLVKAPHGHNKFYMHCBPIZMHDJMSHVIZFYHQLEVCHUNWLKY"

ENGLISH_FREQ = [
    0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 
    0.02228, 0.02015, 0.06094, 0.06966, 0.00153, 
    0.00772, 0.04025, 0.02406, 0.06749, 0.07507, 
    0.01929, 0.00095, 0.05987, 0.06327, 0.09056, 
    0.02758, 0.00978, 0.02360, 0.00150, 0.01974, 
    0.00074
]

def chi_squared(text):
    counts = [0]*26
    for c in text:
        if 'A' <= c <= 'Z':
            counts[ord(c) - ord('A')] += 1
    n = sum(counts)
    if n == 0:
        return 9999.0
    chi2 = 0.0
    for i in range(26):
        observed = counts[i]
        expected = ENGLISH_FREQ[i] * n
        chi2 += (observed - expected)**2 / (expected + 1e-12)
    return chi2

def vigenere_key(x, key_length):
    columns = [[] for _ in range(key_length)]
    for i, c in enumerate(x):
        columns[i % key_length].append(c)
    key = []
    for col in columns:
        col_text = "".join(col)
        best_shift = 0
        best_chi2 = math.inf
        for shift in range(26):
            trial_plain = []
            for ch in col_text:
                if 'A' <= ch <= 'Z':
                    p_val = (ord(ch) - ord('A') - shift) % 26
                    trial_plain.append(chr(p_val + ord('A')))
                else:
                    trial_plain.append(ch)
            c2 = chi_squared("".join(trial_plain))
            if c2 < best_chi2:
                best_chi2, best_shift = c2, shift
        key_letter = chr(best_shift + ord('A'))
        key.append(key_letter)
    return "".join(key)

def decrypt_vigenere(ciphertext, key):
    plaintext = []
    k_len = len(key)
    for i, c in enumerate(ciphertext):
        if 'A' <= c <= 'Z':
            shift = ord(key[i % k_len]) - ord('A')
            # Decrypt: p_i = (c_i - k_i) mod 26
            p_val = (ord(c) - ord('A') - shift) % 26
            plaintext.append(chr(p_val + ord('A')))
        else:
            plaintext.append(c)
    return "".join(plaintext)

key = vigenere_key(x, 4)
print(key)
print (decrypt_vigenere(x, key))