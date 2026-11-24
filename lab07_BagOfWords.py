import re
import json
from collections import defaultdict

class BagOfWords:

    def __init__(self, document):
        if isinstance(document, str):
            text = document
        else:
            text = document.read()

        self.words = defaultdict(int)

        for word in re.findall(r"[^\W\d_]+", text.casefold()):
            self.words[word] += 1

    def __str__(self):
        return ", ".join(f"{word}:{self.words[word]}" for word in self)

    def __contains__(self, word):
        return word.casefold() in self.words

    def __iter__(self):
        return iter(sorted(
            self.words,
            key=lambda word: (-self.words[word], word)
        ))

    def __add__(self, other):
        result = BagOfWords("")
        result.words = self.words.copy()

        for word, count in other.words.items():
            result.words[word] += count

        return result

    def __getitem__(self, word):
        return self.words.get(word.casefold(), 0)

    def __setitem__(self, word, count):
        self.words[word.casefold()] = count

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.words, file, ensure_ascii=False, indent=4)

    @classmethod
    def load(cls, filename):
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        result = cls("")
        result.words.update(data)

        return result

with open("hamlet.txt", encoding="utf-8") as file:
    bow = BagOfWords(file)

print("Hamlet:", bow["hamlet"])

for word in list(bow)[:10]:
    print(word, bow[word])

################################################################
print("-" * 40)
################################################################]

# Pickle (task 3)

import pickle

with open("hamlet.txt", encoding="utf-8") as file:
    bow = BagOfWords(file)

# Saving
with open("hamlet.pkl", "wb") as file:
    pickle.dump(bow, file)

# Loading
with open("hamlet.pkl", "rb") as file:
    loaded_bow = pickle.load(file)

print(loaded_bow["hamlet"])

for word in list(loaded_bow)[:10]:
    print(word, loaded_bow[word])

################################################################
print("-" * 40)
################################################################

# JSON (task 5)

bow = BagOfWords("ala ma kota ala ma ala")

bow.save("words.json")

loaded_bow = BagOfWords.load("words.json")

print(loaded_bow)
print(loaded_bow["ala"])
print(bow.words == loaded_bow.words)