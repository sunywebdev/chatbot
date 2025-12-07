# setup_all.py
# Complete setup script for the chatbot

import subprocess
import sys
import os

def run_command(description, command):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=False, text=True)
        print(f"✅ {description} - Success!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed!")
        print(f"   Error: {e}")
        return False

def main():
    print("\n🤖 ChatterBot Setup Script")
    print("=" * 60)
    
    # Check if we're in a virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("\n⚠️  Warning: You don't appear to be in a virtual environment!")
        print("   It's recommended to run this from within the activated venv.")
        response = input("\n   Continue anyway? (y/n): ")
        if response.lower() != 'y':
            print("   Exiting. Please activate your virtual environment first:")
            print("   venv\\Scripts\\activate  (Windows)")
            print("   source venv/bin/activate  (Linux/macOS)")
            return
    
    # Step 1: Apply SQLAlchemy patches
    if not run_command("Applying SQLAlchemy compatibility patches", f"{sys.executable} fix_sqlalchemy.py"):
        print("\n❌ Setup failed at patching step!")
        return
    
    # Step 2: Download NLTK data
    if not run_command("Downloading NLTK data", f"{sys.executable} setup_nltk.py"):
        print("\n⚠️  NLTK download had issues, but continuing...")
    
    # Done!
    print("\n" + "="*60)
    print("🎉 Setup Complete!")
    print("="*60)
    print("\nYou can now run the chatbot:")
    print("  python bot.py            (basic chatbot)")
    print("  python bot_trained.py    (chatbot with training data)")
    print("\nTo exit the chatbot, type: :q, quit, or exit")
    print()

if __name__ == "__main__":
    main()
