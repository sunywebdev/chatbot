# setup_nltk.py
# Downloads required NLTK data for ChatterBot

import nltk

print("Downloading required NLTK data...")
print()

# Download required NLTK packages
packages = ['punkt', 'punkt_tab', 'averaged_perceptron_tagger', 'stopwords', 'wordnet']

for package in packages:
    print(f"Downloading {package}...")
    try:
        nltk.download(package, quiet=False)
    except Exception as e:
        print(f"  Warning: {e}")

print()
print("✅ NLTK data download complete!")
