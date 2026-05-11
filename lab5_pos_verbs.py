# Lab 5: POS Tagging and Verb Extraction
import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

nltk.download('punkt', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

sentence = "The children are playing football in the garden and they love the game"

# Tokenize
tokens = word_tokenize(sentence, preserve_line=True)

# POS tagging
tagged = pos_tag(tokens, lang='eng')

print("Sentence:", sentence)
print("\nPOS Tagging Results:")
print(f"{'Word':<15} {'POS Tag':<10}")
print("-" * 25)
for word, tag in tagged:
    print(f"{word:<15} {tag:<10}")

# Extract verbs (VB, VBD, VBG, VBN, VBP, VBZ)
verb_tags = {'VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ'}
verbs = [(word, tag) for word, tag in tagged if tag in verb_tags]

print("\nExtracted Verbs:")
for word, tag in verbs:
    print(f"  {word} ({tag})")
print(f"\nTotal verbs found: {len(verbs)}")
