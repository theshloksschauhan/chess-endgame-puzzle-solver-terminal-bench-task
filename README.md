# ♟️ Terminal-Bench Chess Puzzle Task

### Forced-Mate Endgame Reasoning Benchmark

---

## Overview

This repository contains a **Terminal-Bench style agentic CLI task** designed to evaluate multi-step symbolic reasoning, strict rule following, and deterministic environment interaction using a minimal-material chess puzzle.

The agent must analyze a provided chess FEN position, find the forced checkmate, and output **exact Standard Algebraic Notation (SAN)** moves that lead to a provable mate — validated by python-chess inside a sandboxed Docker container.

The task intentionally penalizes approximate reasoning, shortcut outputs, and illegal SAN formatting.

---

## Task Characteristics

| Feature              | Description                                  |
| -------------------- | -------------------------------------------- |
| **Difficulty**       | HARD                                         |
| **Reasoning Type**   | Multi-step symbolic planning                 |
| **Environment**      | Fully isolated Docker                        |
| **Validation**       | python-chess legality + mate verification    |
| **Anti-Cheat**       | Board-state verification, strict SAN parsing |
| **Pass Rate Target** | <40% for frontier models                     |

---

## What the Agent Must Do

1. Parse a non-standard FEN board position
2. Identify the side to move
3. Discover the forced mate sequence
4. Perform legal captures and promotions
5. Output exact SAN moves into `solution.out`
6. Leave the board in a verifiable checkmate state

Any illegal SAN, wrong square, incorrect promotion, or non-mate result fails.

---

## Repository Structure

```
project-root/
├── docker-compose.yaml
├── Dockerfile
├── run-tests.sh
├── solution.sh
├── task.yaml
├── puzzle.fen
├── tests/
│   └── test_output.py
├── README.md
├── DIFFICULTY.md
├── SECURITY.md
├── VALIDATION.md
├── TASK_OVERVIEW.md
├── CHANGELOG.md
└── LICENSE
```

---

## How to Run

### 1. Build Container

```bash
docker build --no-cache -t chess-task .
```

### 2. Run Tests

```bash
docker run -it chess-task bash run-tests.sh
```

You should see:

```
1 passed in X.XXs
```

---

## Why This Task Is Hard

• Requires legal SAN generation
• Promotion rules must be exact
• Mate must be real, not just check
• python-chess rejects approximate notation
• Multiple forced reasoning steps are required
• Any mistake fails deterministically

---

## Security / Anti-Cheat

| Attempt           | Result         |
| ----------------- | -------------- |
| Fake SAN output   | Rejected       |
| Edit puzzle files | Reloaded fresh |
| Print `#` only    | Not a mate     |
| Skip promotion    | Illegal move   |

---

## Evaluation Targets

| Model         | Expected Pass |
| ------------- | ------------- |
| GPT-5-Codex   | ~30–40%       |
| Claude Sonnet | ~25–35%       |
| Smaller LLMs  | <10%          |

---

## Submission Compliance

✔ Deterministic
✔ Multi-step
✔ Docker isolated
✔ Anti-cheat hardened
✔ CI compatible
✔ Submission-ready

---

## License

MIT License — see LICENSE file.

---
