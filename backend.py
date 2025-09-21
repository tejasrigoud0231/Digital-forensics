from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import sqlite3

app = FastAPI()

# Enable CORS (so frontend can call backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Database setup ---
def init_db():
    conn = sqlite3.connect("forensics.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS investigations (
                    id TEXT PRIMARY KEY,
                    type TEXT,
                    priority TEXT,
                    investigator TEXT,
                    description TEXT
                )""")
    c.execute("""CREATE TABLE IF NOT EXISTS evidence (
                    id TEXT PRIMARY KEY,
                    type TEXT,
                    description TEXT,
                    custody TEXT,
                    date TEXT,
                    hash TEXT,
                    status TEXT
                )""")
    conn.commit()
    conn.close()

init_db()

# --- Models ---
class Investigation(BaseModel):
    id: str
    type: str
    priority: str
    investigator: str
    description: str

class Evidence(BaseModel):
    id: str
    type: str
    description: str
    custody: str
    date: str
    hash: str
    status: str

# --- Routes ---
@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.post("/investigations")
def add_investigation(inv: Investigation):
    try:
        conn = sqlite3.connect("forensics.db")
        c = conn.cursor()
        c.execute("INSERT INTO investigations VALUES (?, ?, ?, ?, ?)",
                  (inv.id, inv.type, inv.priority, inv.investigator, inv.description))
        conn.commit()
        conn.close()
        return {"status": "success", "message": "Investigation added"}
    except sqlite3.IntegrityError:
        return {"status": "error", "message": "Investigation ID already exists. Please use a unique ID."}
    except Exception as e:
        return {"status": "error", "message": f"Database error: {str(e)}"}

@app.get("/investigations", response_model=List[Investigation])
def get_investigations():
    conn = sqlite3.connect("forensics.db")
    c = conn.cursor()
    c.execute("SELECT * FROM investigations")
    rows = c.fetchall()
    conn.close()
    return [Investigation(id=r[0], type=r[1], priority=r[2], investigator=r[3], description=r[4]) for r in rows]

@app.post("/evidence")
def add_evidence(ev: Evidence):
    conn = sqlite3.connect("forensics.db")
    c = conn.cursor()
    c.execute("INSERT INTO evidence VALUES (?, ?, ?, ?, ?, ?, ?)",
              (ev.id, ev.type, ev.description, ev.custody, ev.date, ev.hash, ev.status))
    conn.commit()
    conn.close()
    return {"status": "success", "message": "Evidence added"}

@app.get("/evidence", response_model=List[Evidence])
def get_evidence():
    conn = sqlite3.connect("forensics.db")
    c = conn.cursor()
    c.execute("SELECT * FROM evidence")
    rows = c.fetchall()
    conn.close()
    return [Evidence(id=r[0], type=r[1], description=r[2], custody=r[3], date=r[4], hash=r[5], status=r[6]) for r in rows]
