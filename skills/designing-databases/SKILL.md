---
name: designing-databases
description: Designs and evolves databases - choosing relational, document, key-value or vector storage, modelling tables and relationships, constraints, indexes, safe migrations, backups and access rules, with personal data minimized and protected. Use when the user needs to store data, design a schema, choose a database, write SQL, add a table or column, speed up slow queries, migrate data, set up backups, or build a RAG/vector store. Romanian, for example "bază de date", "tabele", "schema".
license: MIT
metadata:
  author: "Rozi"
  category: creation
  version: "1.0.0"
  portable: "any-llm"
  last-reviewed: "2026-12-01"
---

# Designing databases

Data outlives code. A sloppy schema is cheap today and very expensive in a year; a careless migration can lose data in a second.

## Procedure

1. **List the questions the app must answer** ("all bookings for a coach this week"). The schema exists to answer them.
2. **Choose the storage type:**
   - relational (PostgreSQL, SQLite, MySQL): default for almost everything with relationships
   - document (MongoDB, Firestore): truly variable, nested records with few relations
   - key-value / cache (Redis): sessions, counters, queues
   - vector (pgvector, a vector DB): similarity search for AI retrieval; often an extension of the relational DB is enough
   - time series / analytics: when you store many events and aggregate them
3. **Model entities and relationships** (one-to-many, many-to-many via join tables). Draw an ER diagram (Mermaid `erDiagram`).
4. **Constraints are free correctness:** primary keys, foreign keys, `NOT NULL`, `UNIQUE`, `CHECK`. Use proper types (dates as dates, money as integer cents or decimal, never float).
5. **Indexes** for the columns you filter, join and sort on in the listed questions. Verify with the query plan (`EXPLAIN`).
6. **Migrations**, never manual edits: one migration per change, reversible when possible. For risky changes: add new column -> backfill -> switch code -> remove old column later.
7. **Backups and restore test**: automatic backups and at least one practiced restore before going live.
8. **Access**: the app connects with a least-privilege user; admins use separate credentials.

## Example

Bookings app:

```sql
CREATE TABLE coaches  (id INTEGER PRIMARY KEY, display_name TEXT NOT NULL);
CREATE TABLE sessions (
  id INTEGER PRIMARY KEY,
  coach_id INTEGER NOT NULL REFERENCES coaches(id),
  starts_at TIMESTAMP NOT NULL,
  capacity INTEGER NOT NULL CHECK (capacity > 0)
);
CREATE TABLE bookings (
  session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
  member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE CASCADE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (session_id, member_id)
);
CREATE INDEX idx_sessions_coach_time ON sessions (coach_id, starts_at);
```

## Privacy & security

- **Minimize:** store only the personal fields a feature needs; add a retention period and a deletion path (GDPR "right to erasure").
- Separate sensitive data (contacts, health, payments) into its own table with stricter access; encrypt at rest; consider field-level encryption for the most sensitive values.
- Never store passwords in plain text (slow hash) or card numbers (use a payment provider).
- Use parameterized queries only. Never paste production rows into prompts; describe the schema and use synthetic rows.
- Development and test databases use generated data, never a copy of production unless it is anonymized.
- Destructive migrations (`DROP`, `DELETE`, type changes) need a backup and the user's explicit confirmation first.

## Self-check

- [ ] Schema answers the listed questions
- [ ] Keys, constraints and correct types in place
- [ ] Indexes justified by real queries
- [ ] Migration is reversible or backed up; restore tested
- [ ] Personal data minimized, protected, deletable
