from fastapi import FastAPI
import os
import sqlite3

app = FastAPI()

# Assicura la directory persistente in un path assoluto
os.makedirs("/data", exist_ok=True)
DB_PATH = "/data/repository.db"

@app.get("/")
def read_root():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS counts (id INTEGER PRIMARY KEY, hits INTEGER)")
    cursor.execute("INSERT OR IGNORE INTO counts (id, hits) VALUES (1, 0)")
    cursor.execute("UPDATE counts SET hits = hits + 1 WHERE id = 1")
    conn.commit()
    
    cursor.execute("SELECT hits FROM counts WHERE id = 1")
    hits = cursor.fetchone()[0]
    conn.close()
    
    return {"message": "Database persistente!", "visite": hits}