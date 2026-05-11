# Lab 3: Stemming and Lemmatization Comparison
import nltk
from nltk.stem import PorterStemmer, LancasterStemmer, SnowballStemmer
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

words = ["running", "flies", "better", "studies", "loving", "children", "was", "ate"]

# Initialize stemmers and lemmatizer
porter = PorterStemmer()
lancaster = LancasterStemmer()
snowball = SnowballStemmer("english")
lemmatizer = WordNetLemmatizer()

print(f"{'Word':<12} {'Porter':<12} {'Lancaster':<12} {'Snowball':<12} {'Lemma':<12}")
print("-" * 62)

for word in words:
    p = porter.stem(word)
    l = lancaster.stem(word)
    s = snowball.stem(word)
    lem = lemmatizer.lemmatize(word, pos='v')  # treat as verb first
    if lem == word:
        lem = lemmatizer.lemmatize(word)  # fallback to noun
    print(f"{word:<12} {p:<12} {l:<12} {s:<12} {lem:<12}")
