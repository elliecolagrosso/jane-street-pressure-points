# Jane Street – Pressure Points

**November 2026 Puzzle | Python 3**

A Python-based solution to Jane Street's November 2026 puzzle, *Pressure Points*.

## Overview

This program uses Python's `Counter` from the `collections` module to compare letter bags against four-word groups. It systematically searches for valid combinations of letter bags, identifies added and missing letters, and extracts the final puzzle answer.

## Approach

- **Letter Comparison:** Uses character frequency counts to identify extra, missing, and exact letters.
- **Group Validation:** Checks that each group contains one extra letter, one missing letter, and two exact matches.
- **Combination Search:** Searches for four unique letter bags that satisfy the puzzle's constraints.
- **Final Extraction:** Collects the gained and lost letters in emoji order to reveal the final clues.

## Final Answer

Antwerpsche Diamantkring

## Technologies

- Python 3
- `collections.Counter`
