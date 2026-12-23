# RecallMesh

RecallMesh is a lightweight, local-first memory store for AI coding agents.

Inspired by agent memory systems, it adds namespaced memories, usage scoring, and relevance-ranked retrieval in a single SQLite database.

```bash
python recallmesh.py add project_decision "Use PostgreSQL for the write model"
python recallmesh.py search postgres
python recallmesh.py list
```
