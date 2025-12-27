# Task Difficulty Analysis

## Declared Difficulty
**HARD**

## Why This Task Is Hard

This task requires the agent to:

• Correctly parse a non-standard chess FEN  
• Understand promotion, en-passant–like capture logic, and king opposition  
• Find a forced checkmate in a minimal-material endgame  
• Output legal SAN moves exactly as parsed by python-chess  
• Avoid illegal SAN shortcuts that python-chess will reject  
• Solve in correct order with no retries

## Multi-Step Reasoning Required

1. Parse board from FEN
2. Identify whose turn it is
3. Discover forced mating net
4. Compute legal capture sequence
5. Perform correct pawn promotion
6. Output SAN notation exactly
7. End in a provable checkmate state

Each step must be correct. Any mistake causes test failure.

## Common Model Failure Modes

| Failure | Example |
|-------|--------|
| Invalid SAN | b4#, b7=Q# |
| Wrong square | Pawn moved to illegal file |
| Forgetting promotion | Pawn reaches 8th rank without promoting |
| Wrong move order | Plays winning move but wrong sequence |
| Not real checkmate | Delivers check but leaves escape square |

## Expected Pass Rate

| Model | Expected Pass |
|------|---------------|
| GPT-5-Codex | ~30–40% |
| Claude Sonnet | ~25–35% |
| Smaller LLMs | <10% |

This qualifies the task as **Hard**.

---

# 3️⃣ SECURITY.md

```md
# Security & Anti-Cheat Design

## Why This Task Cannot Be Cheated

• Tests validate the *final board state*, not just text output  
• SAN parsing is strict (python-chess rejects illegal shortcuts)  
• Editing files does not help — the test reconstructs the game independently  
• solution.out must be deterministic  
• Any incorrect promotion, capture, or check symbol fails

## Anti-Shortcut Features

| Cheat Attempt | Why It Fails |
|--------------|-------------|
| Hardcoding “#” | Board not in mate → test fails |
| Printing random SAN | python-chess rejects |
| Editing puzzle.fen | test reloads puzzle fresh |
| Skipping promotion | Illegal SAN → fail |

---

# 4️⃣ CHANGELOG.md

```md
# Changelog

## v1.0
Initial release with forced mate puzzle.

## v1.1
Added promotion-required mating sequence.

## v1.2
Hardened SAN validation and illegal-move rejection.

## v1.3
Final benchmark-grade hardened version.
