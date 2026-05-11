# NLP Assignment Labs

A small set of standalone Python scripts demonstrating common NLP tasks (regex extraction, tokenization, stopword removal, stemming/lemmatization, n-grams, POS tagging, NER, corpus tagging, and a simple end-to-end pipeline).

## Requirements

- Python 3.9+ (3.10/3.11 recommended)
- Packages:
  - `nltk`
  - `spacy` (only needed for Lab 6)
  - spaCy model: `en_core_web_sm` (only needed for Lab 6)

## Setup

### 1) Create and activate a virtual environment (recommended)

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Windows (cmd):

```bat
python -m venv .venv
.\.venv\Scripts\activate
```

### 2) Install dependencies

```bash
pip install -U pip
pip install nltk spacy
```

### 3) Download the spaCy English model (Lab 6 only)

```bash
python -m spacy download en_core_web_sm
```

### Notes on NLTK data

Several labs call `nltk.download(..., quiet=True)` at runtime to fetch required datasets/taggers (e.g., `punkt`, `stopwords`, `wordnet`, `brown`). The first run may take a moment and requires internet access.

If you’re offline, run the scripts once while online to cache the data, or download NLTK resources ahead of time using the NLTK downloader.

## Running the labs

Each lab is a single script you can run directly:

```bash
python lab1_date_extraction.py
python lab2_tokenization_stopwords.py
python lab3_stemming_lemmatization.py
python lab4_trigrams.py
python lab5_pos_verbs.py
python lab6_ner.py
python lab7_brown_tagging.py
python lab8_nlp_pipeline.py
```

## What each lab does

- **Lab 1 — Date extraction (regex)** (`lab1_date_extraction.py`)
  - Extracts date-like strings in `DD-MM-YYYY` or `MM/DD/YYYY` formats using a regex.

- **Lab 2 — Tokenization + stopword removal (NLTK)** (`lab2_tokenization_stopwords.py`)
  - Tokenizes a sentence into words and removes English stopwords.

- **Lab 3 — Stemming vs lemmatization (NLTK)** (`lab3_stemming_lemmatization.py`)
  - Compares Porter/Lancaster/Snowball stemmers and WordNet lemmatization on a small word list.

- **Lab 4 — Trigrams (NLTK)** (`lab4_trigrams.py`)
  - Tokenizes a sentence and generates all trigrams.

- **Lab 5 — POS tagging + verb extraction (NLTK)** (`lab5_pos_verbs.py`)
  - POS-tags tokens and extracts common verb tags (VB, VBD, VBG, VBN, VBP, VBZ).

- **Lab 6 — Named Entity Recognition (spaCy)** (`lab6_ner.py`)
  - Runs NER on a short text and prints detected entities and labels.

- **Lab 7 — Brown corpus tagging + simple stats (NLTK)** (`lab7_brown_tagging.py`)
  - Samples words from the Brown corpus, POS-tags them, and prints basic noun/verb counts.

- **Lab 8 — Simple NLP pipeline (NLTK)** (`lab8_nlp_pipeline.py`)
  - Demonstrates a basic pipeline: tokenization → stopword removal → stemming → POS tagging.

## Troubleshooting

- **spaCy model not found** (Lab 6):
  - Run: `python -m spacy download en_core_web_sm`

- **NLTK resource not found** (Labs 2–5, 7–8):
  - Re-run the script while online (it downloads required resources automatically), or open a Python REPL and use `nltk.download('resource_name')`.
