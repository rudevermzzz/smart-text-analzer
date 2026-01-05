def clean_text(text):
    return text.lower().replace(" ", "")

def word_count(text):
    return len(text.split())

def sentence_count(text):
    return text.count('.') + text.count('!') + text.count('?')

def most_common_word(text):
    words = text.lower().split()
    freq = {}

    for w in words:
        freq[w] = freq.get(w, 0) + 1

    return max(freq, key=freq.get)

def is_palindrome(text):
    cleaned = clean_text(text)
    return cleaned == cleaned[::-1]

text = input("Enter some text: ")

print("\n--- Analysis ---")
print("Characters:", len(text))
print("Words:", word_count(text))
print("Sentences:", sentence_count(text))
print("Most common word:", most_common_word(text))
print("Reversed text:", text[::-1])
print("Is palindrome:", is_palindrome(text))
