# TROUBLESHOOTING.md

## Common Issues and Solutions

### Installation Issues

#### Issue: `AttributeError: module 'time' has no attribute 'clock'`
**Solution:** Run the patch script:
```bash
python fix_sqlalchemy.py
```

This fixes SQLAlchemy compatibility with Python 3.8+.

---

#### Issue: `AttributeError: module 'sqlite3.dbapi2' has no attribute 'version_info'`
**Solution:** Run the patch script:
```bash
python fix_sqlalchemy.py
```

The script patches both `time.clock` and SQLite compatibility issues.

---

#### Issue: `LookupError: Resource punkt_tab not found`
**Solution:** Download NLTK data:
```bash
python setup_nltk.py
```

Or manually in Python:
```python
import nltk
nltk.download('punkt_tab')
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('stopwords')
nltk.download('wordnet')
```

---

### Runtime Issues

#### Issue: Chatbot gives nonsensical responses
**Causes:**
- Insufficient training data
- Training data is too conversational/informal
- Bot needs more diverse examples

**Solutions:**
1. Add more training data to `chat.txt`
2. Train with industry-specific conversations
3. Use cleaner, more structured Q&A pairs
4. Let the bot learn over time from interactions

---

#### Issue: Chatbot always gives the same response
**Cause:** Limited training data

**Solution:** Add more varied training examples:
```python
trainer.train([
    "Hello",
    "Hi there! How can I help?",
])
trainer.train([
    "How are you?",
    "I'm doing great, thanks for asking!",
])
```

---

#### Issue: Database errors or corrupted data
**Solution:** Delete the database files and retrain:
```bash
# Delete database files (Windows)
del db.sqlite3 db.sqlite3-shm db.sqlite3-wal

# Delete database files (Linux/macOS)
rm db.sqlite3 db.sqlite3-shm db.sqlite3-wal

# Then run the bot again
python bot.py
```

---

### Python Version Issues

#### Issue: "ChatterBot requires Python < 3.8"
**Note:** This is outdated information. With our patches, ChatterBot works with Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, and 3.14.

Just make sure to run:
```bash
python fix_sqlalchemy.py
```

---

### Virtual Environment Issues

#### Issue: "No module named 'chatterbot'"
**Cause:** Virtual environment not activated or packages not installed in venv

**Solution:**
1. Activate the virtual environment:
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS
   source venv/bin/activate
   ```

2. Reinstall packages:
   ```bash
   python -m pip install -r requirements.txt
   ```

---

### Training Data Issues

#### Issue: WhatsApp export has wrong format
**Symptoms:** Cleaner script fails or gives errors

**Solution:** Make sure your WhatsApp export:
- Is exported WITHOUT media
- Has the format: `MM/DD/YY, HH:MM - Username: Message`
- Is saved as a `.txt` file
- Is named `chat.txt` in the project directory

Example format:
```
9/15/22, 14:49 - John: Hello!
9/15/22, 14:50 - Jane: Hi there!
```

---

## Need More Help?

1. Check the [ChatterBot documentation](https://chatterbot.readthedocs.io/)
2. Review the [Real Python tutorial](https://realpython.com/build-a-chatbot-python-chatterbot/)
3. Check for issues on the [ChatterBot GitHub](https://github.com/gunthercox/ChatterBot/issues)

---

## Quick Fixes Summary

**Full reset and setup:**
```bash
# 1. Delete old environment
rm -rf venv  # or: rmdir /s venv (Windows)

# 2. Create fresh environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/macOS

# 3. Install dependencies
python -m pip install -r requirements.txt

# 4. Apply patches and download data
python setup_all.py

# 5. Test
python bot.py
```
