# fix_sqlalchemy.py
# Patches SQLAlchemy to work with Python 3.8+

import os
import sys

# Patch 1: Fix time.clock in compat.py
compat_path = os.path.join(os.path.dirname(__file__), 'venv', 'Lib', 'site-packages', 'sqlalchemy', 'util', 'compat.py')

if os.path.exists(compat_path):
    with open(compat_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'time.clock' in content:
        content = content.replace('time.clock', 'time.perf_counter')
        with open(compat_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ Patched SQLAlchemy compat.py (time.clock → time.perf_counter)")
    else:
        print("ℹ️  compat.py already patched")
else:
    print(f"⚠️  Could not find compat.py at {compat_path}")

# Patch 2: Fix sqlite3.dbapi2.version_info in pysqlite.py
pysqlite_path = os.path.join(os.path.dirname(__file__), 'venv', 'Lib', 'site-packages', 'sqlalchemy', 'dialects', 'sqlite', 'pysqlite.py')

if os.path.exists(pysqlite_path):
    with open(pysqlite_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the problematic line
    old_line = "        sqlite_ver = self.dbapi.version_info"
    new_line = "        sqlite_ver = getattr(self.dbapi, 'version_info', (3, 0, 0))"
    
    if old_line in content:
        content = content.replace(old_line, new_line)
        with open(pysqlite_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ Patched SQLAlchemy pysqlite.py (version_info fallback)")
    else:
        print("ℹ️  pysqlite.py already patched")
else:
    print(f"⚠️  Could not find pysqlite.py at {pysqlite_path}")

print("\n🎉 All patches applied! You can now run the chatbot.")
