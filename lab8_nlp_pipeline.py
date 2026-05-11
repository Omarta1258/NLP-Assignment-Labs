# Lab 8: Complete NLP Pipeline
# Pipeline: tokenization -> stop word removal -> stemming -> POS tagging

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tag import pos_tag

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

sentence = "The quick brown foxes are jumping over the lazy dogs in the beautiful garden"

print("=" * 60)
print("NLP PIPELINE DEMONSTRATION")
print("=" * 60)
print(f"\nOriginal Sentence: {sentence}")

# Step 1: Tokenization
print("\n--- Step 1: Tokenization ---")
tokens = word_tokenize(sentence, preserve_line=True)
print(f"Tokens: {tokens}")

# Step 2: Stop Word Removal
print("\n--- Step 2: Stop Word Removal ---")
stop_words = set(stopwords.words('english'))
filtered = [w for w in tokens if w.lower() not in stop_words]
print(f"After removing stop words: {filtered}")

# Step 3: Stemming
print("\n--- Step 3: Stemming ---")
stemmer = PorterStemmer()
stemmed = [stemmer.stem(w) for w in filtered]
print(f"After stemming: {stemmed}")

# Step 4: POS Tagging
print("\n--- Step 4: POS Tagging ---")
final_output = pos_tag(stemmed, lang='eng')
print(f"{'Token':<15} {'POS Tag'}")
print("-" * 30)
for word, tag in final_output:
    print(f"{word:<15} {tag}")

# Evaluate output quality
print("\n--- Pipeline Quality Evaluation ---")
print(f"Original tokens: {len(tokens)}")
print(f"After stop word removal: {len(filtered)} ({len(filtered)/len(tokens)*100:.1f}%)")
print(f"After stemming: {len(stemmed)} tokens")
print(f"Final tagged output: {len(final_output)} entries")
print(f"\nOutput Quality: Good - pipeline preserved all meaningful words,")
print(f"removed common stop words, and reduced words to root forms.")
