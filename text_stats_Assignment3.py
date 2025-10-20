# Task 1 program setup
text = "Cats asn dogs are fun, butcats are definately funnier than dogs."

def main():
    print(text)

if __name__ == "__main":
    main()

# Task 2 Prepare the text

def main():
    text = "Cats and dog are fun, but cats are definately funnier than dogs."

    # convert text to lowercase
    text = text.lower()

    # Remove punctuation
    for p in [",", "."]:
        text = text.replace(p, "")

    # split text into words
    words = text.split()

    print(words)


# Task 3 Calculate the statistics

def get_unique_word_count(words):
    return len(set(words))

def get_longest_word(words):
    return max(words, key=len)

from collections import counter
def get_most_common_word(words):
    return counter(words).most_common(1)[0][0]

import string 
def get_letter_frequencies(words):
    text = ''.join(words).lower()
    freqs = {ch: 0 for ch in string.ascii_lowecase}
    for c in text:
        if c in freqs:
            freqs[c] += 1
    return freqs

# Task 4 Display the Results

def main():
    text = "Cats and dogs are fun, but cats are definitely funnier than dogs."

    words = prepare_text(text)
    unique_word_count = get_unique_word_count(words)
    longest_word = get_longest_word(words)
    most_common_word, most_common_count = get_most_common_word(words)
    letter_freq = get_letter_frequencies(text)

    print(f"INPUT_TEXT: {text}")
    print(f"UNIQUE_WORDS: {unique_word_count}")
    print(f"LONGEST_WORD: {longest_word}")
    print(f"MOST_COMMON_WORD: {most_common_word}")
    print(f"MOST_COMMON_WORD_COUNT: {most_common_count}")
    print("LETTER_FREQUENCIES:")
    for letter, count in letter_freq.items():
        print(f"{letter}: {count}")
        