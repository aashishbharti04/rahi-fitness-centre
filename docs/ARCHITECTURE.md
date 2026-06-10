# Architecture

RAHI Fitness Centre follows a **layered architecture**. Each layer has one job and only
talks to the layer directly beneath it. This keeps the code testable, swappable and easy
to reason about.

```
┌──────────────────────────────────────────────────────────────┐
│                          cli.py (App)                         │  ← orchestration / control flow
│              menus, routing, session lifecycle                │
└───────────────┬───────────────────────────┬──────────────────┘
                │                            │
        ┌───────▼────────┐           ┌───────▼────────┐
        │     ui.py      │           │  services.py   │  ← business logic
        │ (presentation) │           │ Auth / Member  │
        │   rich, theme  │           │  / Equipment   │
        └────────────────┘           └───────┬────────┘
                                             │
                              ┌──────────────▼──────────────┐
                              │       repositories.py        │  ← data access (SQL)
                              │  User / Member / Equipment   │
                              └──────────────┬──────────────┘
                                             │
                              ┌──────────────▼──────────────┐
                              │         database.py          │  ← connection + backend
                              │   SQLite  ·  MySQL  (DB-API) │
                              └─────────────────────────────┘

      Cross-cutting: config.py · models.py · security.py · validators.py · exceptions.py
```

## Layer responsibilities

| Layer | Module(s) | Responsibility | May import |
|-------|-----------|----------------|------------|
| **Presentation** | `ui.py` | Render banners, menus, tables, spinners, footer; read input. The **only** place that imports `rich`. | `models` |
| **Orchestration** | `cli.py` | Wire UI to services, drive menu flow & session lifecycle. | `ui`, `services`, `repositories`, `database`, `config` |
| **Business logic** | `services.py` | Validate input, hash passwords, coordinate repositories. No SQL, no `rich`. | `repositories`, `security`, `validators`, `models` |
| **Data access** | `repositories.py` | Intention-revealing CRUD methods; the only place with SQL strings. | `database`, `models` |
| **Persistence** | `database.py` | Open connections, run parameterised queries, create schema, abstract SQLite vs MySQL. | `config` |
| **Cross-cutting** | `config`, `models`, `security`, `validators`, `exceptions` | Settings, typed data, hashing, validation, error types. | — |

## Key design decisions

- **Pluggable backend.** `database.py` hides the SQLite/MySQL difference behind one small
  interface and a `?`→`%s` placeholder translator. Queries are written once.
- **Repository pattern.** SQL lives in exactly one layer, so the rest of the code is
  database-agnostic and trivially testable against in-memory SQLite.
- **Services over fat controllers.** Business rules (validation, hashing, uniqueness) live
  in `services.py`, independent of any terminal, so they can be unit-tested directly.
- **Typed domain models.** `dataclasses` replace raw tuples (`row[0]`), making data
  self-documenting and statically checkable.
- **Isolated presentation.** All `rich` usage is confined to `ui.py`; swapping the UI (or
  adding a web front-end) would not touch business logic.
- **12‑factor config.** Secrets come from the environment, never source code.

## Request flow (example: adding a member)

1. `cli.App._add_member` collects input via `ui.ask`.
2. It calls `MemberService.add_member`, which **validates** the fields.
3. The service calls `MemberRepository.add`, which runs a **parameterised** INSERT.
4. `Database.execute` commits and returns the new id.
5. `cli` shows a success state via `ui.success`.

A failure at any step raises a `FitnessCentreError` subclass, which `cli` catches and
renders as a friendly **error state** — the app never crashes on bad input.
