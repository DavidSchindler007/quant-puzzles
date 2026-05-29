# April 2026 — Can U Dig It?

**Source:** Jane Street Monthly Puzzle  
**Date:** April 2026  
**Topics:** Word search decoding, combinatorics, digit sum enumeration  
**Answer:** `3599`

---

## Problem

A 14×14 letter grid contains hidden words arranged in U-shaped paths. The task is to
find these words, use them to decode a hidden instruction, then solve the resulting
mathematical problem.

---

## Key Insight — Decoding the Title

The title *"Can U Dig It?"* encodes two layered instructions:

- **CAN** → the word on the *left side* of each U-shape relates to a **can**
  (tin can, soda can, paint can, etc.)
- **U DIGIT** → each pair of words forms a **U-shape** in the grid; the word on the
  *right side* relates to **digits or numbers**

Reframing — CAN U DIG IT → CAN-U-DIGIT — is the central unlock of the puzzle.

---

## Step 1 — The 13 Word Pairs

| Left word (can-related) | Right word (digit-related) |
|-------------------------|----------------------------|
| TIN                     | UNITS                      |
| CAN                     | THUMB                      |
| END                     | RING TOE                   |
| OIL                     | TENS                       |
| JAR                     | PINKY                      |
| FIRE                    | BINARY                     |
| SODA                    | HALLUX                     |
| TRASH                   | APPENDAGE                  |
| SPRAY                   | INTEGER                    |
| PAINT                   | BASE TEN                   |
| OPENER                  | HUNDREDS                   |
| ALUMINUM                | HEXADECIMAL                |
| EGE BAMYASI             | POINTER FINGER             |

> **EGE BAMYASI** is a 1972 album by the band Can — the most obscure reference,
> requiring either broad cultural knowledge or systematic elimination of all other pairs.

---

## Step 2 — The Hidden Message

After removing all 13 U-shaped word pairs from the grid, the remaining letters spell:

> **"find the twentieth smallest number with digits totaling twenty-six"**

---

## Step 3 — Solving the Combinatorial Problem

We need the **20th smallest positive integer** whose **digit sum equals 26**.

### Bounding the search space

- **1-digit:** max digit sum = 9 < 26. No solutions.
- **2-digit:** max digit sum = 9+9 = 18 < 26. No solutions.
- **3-digit:** max digit sum = 9+9+9 = 27 ≥ 26. Solutions exist here.
- **4-digit and above:** many solutions.

### 3-digit solutions (positions 1–3)

For digits (a, b, c) with a ≥ 1 and each digit ≤ 9 summing to 26,
the only partition is {8, 9, 9}. Its arrangements in ascending order:

`899, 989, 998`

### First 20 numbers with digit sum 26

| Position | Number | Digit sum |
|----------|--------|-----------|
| 1  | 899  | 8+9+9 = 26 |
| 2  | 989  | 9+8+9 = 26 |
| 3  | 998  | 9+9+8 = 26 |
| 4  | 1799 | 1+7+9+9 = 26 |
| 5  | 1889 | 1+8+8+9 = 26 |
| 6  | 1898 | 1+8+9+8 = 26 |
| 7  | 1979 | 1+9+7+9 = 26 |
| 8  | 1988 | 1+9+8+8 = 26 |
| 9  | 1997 | 1+9+9+7 = 26 |
| 10 | 2699 | 2+6+9+9 = 26 |
| 11 | 2789 | 2+7+8+9 = 26 |
| 12 | 2798 | 2+7+9+8 = 26 |
| 13 | 2879 | 2+8+7+9 = 26 |
| 14 | 2888 | 2+8+8+8 = 26 |
| 15 | 2897 | 2+8+9+7 = 26 |
| 16 | 2969 | 2+9+6+9 = 26 |
| 17 | 2978 | 2+9+7+8 = 26 |
| 18 | 2987 | 2+9+8+7 = 26 |
| 19 | 2996 | 2+9+9+6 = 26 |
| **20** | **3599** | **3+5+9+9 = 26** |

---

## Answer

**3599**

### Verification
- Digit sum: 3 + 5 + 9 + 9 = **26** ✓
- Position: 20th confirmed by exhaustive enumeration (see `solution.py`) ✓

---

## Dead Ends

My initial hypothesis was that the answer equalled the *count of words found* in the
grid. This was wrong: the word count is the mechanism for decoding the real instruction,
not the output.

The correct path only becomes clear once you notice that the title is a pun on
"CAN U DIGIT" — at which point the structure of the puzzle becomes fully legible.

---

## Files

- [`solution.py`](./solution.py) — generates and verifies the answer programmatically
