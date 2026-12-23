import argparse
import sqlite3
from pathlib import Path

DB = Path.home() / ".recallmesh.sqlite3"

def conn():
    db = sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS memories (id INTEGER PRIMARY KEY, namespace TEXT, text TEXT, score INTEGER DEFAULT 0, created_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
    return db

def add(args):
    with conn() as db:
        db.execute("INSERT INTO memories(namespace, text) VALUES (?, ?)", (args.namespace, args.text))
    print("Memory saved.")

def search(args):
    with conn() as db:
        rows = db.execute("SELECT id, namespace, text, score FROM memories WHERE lower(text) LIKE ? OR lower(namespace) LIKE ? ORDER BY score DESC, id DESC", (f"%{args.query.lower()}%", f"%{args.query.lower()}%")).fetchall()
        for row in rows:
            print(f"{row[0]}\t[{row[1]}]\t{row[2]}\tuses={row[3]}")
        if rows:
            db.executemany("UPDATE memories SET score=score+1 WHERE id=?", ((row[0],) for row in rows))

def list_memories(args):
    with conn() as db:
        for row in db.execute("SELECT id, namespace, text FROM memories ORDER BY id DESC"):
            print(f"{row[0]}\t[{row[1]}]\t{row[2]}")

parser = argparse.ArgumentParser(prog="recallmesh")
subs = parser.add_subparsers(required=True)
p = subs.add_parser("add"); p.add_argument("namespace"); p.add_argument("text"); p.set_defaults(func=add)
p = subs.add_parser("search"); p.add_argument("query"); p.set_defaults(func=search)
p = subs.add_parser("list"); p.set_defaults(func=list_memories)
args = parser.parse_args()
args.func(args)
