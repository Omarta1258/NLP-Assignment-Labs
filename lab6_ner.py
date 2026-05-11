# Lab 6: Named Entity Recognition (NER)
import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

text = "Apple Inc. was founded by Steve Jobs in Cupertino on April 1, 1976. " \
       "Microsoft is located in Redmond, Washington. " \
       "Barack Obama was the 44th President of the United States."

# Process the text
doc = nlp(text)

print("Text:", text)
print("\nNamed Entities:")
print(f"{'Entity':<25} {'Type':<15} {'Description'}")
print("-" * 65)

entity_labels = {
    'PERSON': 'Person name',
    'ORG': 'Organization',
    'GPE': 'Country/City/State',
    'DATE': 'Date/Time',
    'MONEY': 'Monetary value',
    'LOC': 'Location',
    'PRODUCT': 'Product'
}

for ent in doc.ents:
    desc = entity_labels.get(ent.label_, ent.label_)
    print(f"{ent.text:<25} {ent.label_:<15} {desc}")

print(f"\nTotal entities extracted: {len(doc.ents)}")
