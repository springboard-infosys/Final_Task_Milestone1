import os
import csv
import spacy
import pandas as pd

# === 1️⃣ SET YOUR FILE PATHS HERE ===
CSV_PATH = r"C:\Users\91984\Downloads\extended_famous_discoveries.csv"  # your dataset file
OUTPUT_DIR = r"C:\Users\91984\New folder\Clean_NLP_Project\output"         # folder to save results
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_ENTITIES = os.path.join(OUTPUT_DIR, "entities_extracted.csv")
OUTPUT_TRIPLETS = os.path.join(OUTPUT_DIR, "triplets_extracted.csv")

# === 2️⃣ CHECK IF CSV EXISTS ===
if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"❌ CSV file not found at: {CSV_PATH}")
else:
    print(f"✅ Found dataset: {CSV_PATH}")

# === 3️⃣ LOAD THE DATA ===
print("📂 Loading data...")
df = pd.read_csv(CSV_PATH, header=None, names=["text"])
print(f"✅ Loaded {len(df)} rows from CSV.\n")

# === 4️⃣ LOAD SPACY MODEL ===
print("⚙️ Loading spaCy model (en_core_web_sm)...")
nlp = spacy.load("en_core_web_sm")

# === 5️⃣ EXTRACT ENTITIES & TRIPLETS ===
entities_data = []
triplets_data = []

print("🔍 Extracting entities and subject–predicate–object triplets...")

for _, row in df.iterrows():
    text = str(row["text"]).strip()
    if not text:
        continue
    doc = nlp(text)

    # Extract entities
    for ent in doc.ents:
        entities_data.append({
            "Entity Text": ent.text,
            "Entity Label": ent.label_,
            "Sentence": text
        })

    # Extract triplets
    for sent in doc.sents:
        subj, obj, verb = "", "", ""
        for token in sent:
            if "subj" in token.dep_:
                subj = token.text
            if "obj" in token.dep_:
                obj = token.text
            if token.pos_ == "VERB":
                verb = token.lemma_
        if subj and obj and verb:
            triplets_data.append({
                "Subject": subj,
                "Predicate": verb,
                "Object": obj,
                "Sentence": sent.text
            })

# === 6️⃣ SAVE OUTPUT FILES ===
df_entities = pd.DataFrame(entities_data)
df_triplets = pd.DataFrame(triplets_data)

df_entities.to_csv(OUTPUT_ENTITIES, index=False, quoting=csv.QUOTE_ALL)
df_triplets.to_csv(OUTPUT_TRIPLETS, index=False, quoting=csv.QUOTE_ALL)

# === 7️⃣ DISPLAY RESULTS IN SENTENCE FORM ===
print("\n🧠 Sample Extracted Entities:")
if not df_entities.empty:
    for i, row in df_entities.head(5).iterrows():
        print(f"👉 In sentence: \"{row['Sentence']}\" → Found entity \"{row['Entity Text']}\" ({row['Entity Label']})")
else:
    print("⚠️ No entities found.")

print("\n🔗 Sample Extracted Triplets:")
if not df_triplets.empty:
    for i, row in df_triplets.head(5).iterrows():
        print(f"👉 {row['Subject']} {row['Predicate']} {row['Object']}.")
else:
    print("⚠️ No triplets found.")

# === 8️⃣ FINAL MESSAGE ===
print(f"\n✅ Entities saved to: {OUTPUT_ENTITIES}")
print(f"✅ Triplets saved to: {OUTPUT_TRIPLETS}")
print("\n🎯 Extraction complete — entities and triplets saved successfully!")