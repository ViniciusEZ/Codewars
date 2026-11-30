def vowel_indices(word):
    vowels = []
    for i in range(0, len(word)):
        if word[i].lower() in "aeiouy":
            vowels.append(i+1)
    return vowels



print(vowel_indices("UNDISARMED"))