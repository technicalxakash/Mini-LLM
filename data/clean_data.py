
import re

# paths
RAW_PATH = "data/raw/data.txt"
CLEAN_PATH = "data/processed/train.txt"

# read raw text
with open(RAW_PATH, "r", encoding="utf-8") as f:
    text = f.read()

# remove URLs
text = re.sub(r"http\S+", "", text)

# remove HTML tags
text = re.sub(r"<.*?>", "", text)

# remove emojis and non-text symbols
text = re.sub(r"[^\x00-\x7F]+", " ", text)

# normalize spaces
text = re.sub(r"\s+", " ", text)

# strip start/end spaces
text = text.strip()

# write clean text
with open(CLEAN_PATH, "w", encoding="utf-8") as f:
    f.write(text)

print("✅ train.txt created successfully")
