# Lab 4: Generate Trigrams from a Sentence
import nltk
from nltk import trigrams
from nltk.tokenize import word_tokenize

nltk.download('punkt', quiet=True)

sentence = "The quick brown fox jumps over the lazy dog in the garden"

# Tokenize
tokens = word_tokenize(sentence, preserve_line=True)
print("Sentence:", sentence)
print("Tokens:", tokens)

# Generate trigrams
trigram_list = list(trigrams(tokens))
print("\nTrigrams:")
for i, tri in enumerate(trigram_list, 1):
    print(f"  {i}. {tri}")

print(f"\nTotal trigrams generated: {len(trigram_list)}")
print(f"\nAccuracy note: All {len(trigram_list)} possible trigrams were successfully")
print(f"generated from {len(tokens)} tokens (expected: {max(0, len(tokens) - 2)} trigrams).")
