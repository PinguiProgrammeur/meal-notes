import sqlite3

from planner import settings
from planner.crypto import decrypt

for (body,) in sqlite3.connect(settings.DATABASE).execute("SELECT body FROM notes ORDER BY id"):
    print(decrypt(body))
