# Lab 2: Word Tokenization and Stop Word Removal
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK data (only needed once)
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

sentence = "The quick brown fox jumps over the lazy dog, and it was very happy!"

# Step 1: Word tokenization
tokens = word_tokenize(sentence, preserve_line=True)
print("Original Sentence:")
print(sentence)
print("\nTokens:")
print(tokens)

# Step 2: Remove stop words
stop_words = set(stopwords.words('english'))
filtered_words = [word for word in tokens if word.lower() not in stop_words]

print("\nAfter Stop Word Removal:")
print(filtered_words)
print(f"\nOriginal token count: {len(tokens)}")
print(f"After stop word removal: {len(filtered_words)}")
