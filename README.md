# Simple Python Chatbot with ChatterBot

This is a simple chatbot built following the Real Python tutorial on ChatterBot. The chatbot learns from conversational data and can respond to user inputs.

## Files

### Main Files
- **bot.py** - Basic chatbot with minimal training
- **bot_trained.py** - Enhanced chatbot trained on WhatsApp chat data
- **cleaner.py** - Data cleaning utilities for preprocessing chat exports
- **chat.txt** - Sample WhatsApp chat export for training

### Setup Files
- **requirements.txt** - Python dependencies
- **setup_all.py** - Automated setup script (runs patches + NLTK download)
- **setup_nltk.py** - Downloads required NLTK data packages
- **fix_sqlalchemy.py** - Applies compatibility patches for Python 3.8+

### Generated Files (after running)
- **db.sqlite3** - Chatbot's learning database
- **db.sqlite3-shm**, **db.sqlite3-wal** - SQLite temporary files

## Setup

### Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/macOS

# 2. Install dependencies
python -m pip install -r requirements.txt

# 3. Run automated setup (patches + NLTK data)
python setup_all.py

# 4. Start chatting!
python bot.py
```

### Prerequisites

**Note:** ChatterBot 1.0.4 was designed for Python 3.7, but with the included patches (`fix_sqlalchemy.py`), it works with Python 3.8+ including Python 3.14.

The patches fix:
- `time.clock` → `time.perf_counter` (removed in Python 3.8)
- SQLite `version_info` compatibility issue

### Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows PowerShell: `venv\Scripts\activate`
   - Linux/macOS: `source venv/bin/activate`

3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

4. Apply compatibility patches (for Python 3.8+):
   ```bash
   python fix_sqlalchemy.py
   ```

5. Download NLTK data:
   ```bash
   python setup_nltk.py
   ```

## Usage

### Basic Chatbot

Run the basic chatbot with minimal training:

```bash
python bot.py
```

This chatbot has very limited responses initially but will learn from your interactions.

### Trained Chatbot

Run the chatbot trained on the sample chat data:

```bash
python bot_trained.py
```

This version is trained on the WhatsApp conversation data about houseplants.

### Interacting with the Chatbot

1. Type your message and press Enter
2. The chatbot will respond with 🪴 emoji
3. To exit, type `:q`, `quit`, or `exit`

Example conversation:
```
> hi
🪴 Welcome, friend 🤗
> are you a plant?
🪴 No, I'm the pot below the plant!
> quit
```

## Training with Your Own Data

To train the chatbot with your own WhatsApp chat:

1. Export a WhatsApp conversation (without media)
2. Save it as `chat.txt` in the project directory
3. Run `bot_trained.py`

The `cleaner.py` module will automatically:
- Remove date/time stamps
- Remove usernames
- Filter out non-message content

## How It Works

- **ChatterBot** uses machine learning to learn from conversations
- It stores data in a SQLite database (`db.sqlite3`)
- Uses the BestMatch logic adapter with Levenshtein distance
- Improves responses over time with more training data

## Features

- Command-line interface
- Learns from user interactions
- Can be trained on custom conversation data
- Automatic data cleaning for WhatsApp exports
- Persistent storage of learned conversations

## Next Steps

- Add more training data for better responses
- Integrate with a web interface (Django/Flask)
- Add custom logic adapters
- Include time/math logic adapters
- Build custom preprocessors

## License

This is a tutorial project. Feel free to use and modify as needed.
