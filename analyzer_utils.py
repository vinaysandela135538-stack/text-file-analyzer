"""User-defined module: word cleaning, counting and email extraction."""
import re
import string

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"


def extract_emails(text):
    """Return a list of email IDs found in the text."""
    return re.findall(EMAIL_PATTERN, text)


def remove_emails(text):
    """Return the text with all email IDs removed."""
    return re.sub(EMAIL_PATTERN, " ", text)


def clean_words(text):
    """Lower-case, remove emails, strip punctuation; return list of words."""
    text = remove_emails(text).lower()
    words = []
    for token in text.split():
        word = token.strip(string.punctuation)
        if word:
            words.append(word)
    return words


def count_lines(text):
    return len(text.splitlines())


def count_words(text):
    return len(clean_words(text))


def count_characters(text):
    """Characters including spaces and newlines."""
    return len(text)


def unique_words(text):
    return sorted(set(clean_words(text)))


def word_frequency(text):
    freq = {}
    for word in clean_words(text):
        freq[word] = freq.get(word, 0) + 1
    return freq


def top_words(freq, n=5):
    """Most frequent words; ties broken alphabetically."""
    return sorted(freq.items(), key=lambda item: (-item[1], item[0]))[:n]


def search_word(text, word):
    """Return (cleaned word, number of occurrences)."""
    word = word.strip().lower().strip(string.punctuation)
    return word, word_frequency(text).get(word, 0)
