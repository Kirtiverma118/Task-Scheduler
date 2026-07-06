# Scheduler Rules & Logic

This document explains how the Priority-Based Task Scheduler operates—covering the rules followed, how scheduling decisions are made, and how edge cases are handled.

---

## 1. Priority Levels

The scheduler supports three distinct priority levels:

| Priority | Execution Rank | Description |
| --- | --- | --- |
| `High` | 1 (Highest) | Critical workloads — always executed first |
| `Medium` | 2 (Medium) | Normal tasks — executed after High, but before Low |
| `Low` | 3 (Lowest) | Background tasks — executed after everything else |

---

## 2. Scheduling Rule

**Rule:** Tasks are sorted in ascending order based on their execution rank.

* Rank 1 (High) → Executed first
* Rank 2 (Medium) → Executed in between
* Rank 3 (Low) → Executed last

This rule is implemented using a **stable sort algorithm**. This ensures that if two tasks share the same priority level, they retain the original order in which they were received in the input.

---

## 3. Edge Cases Handled

| Situation | Handling Logic |
| --- | --- |
| Empty task list | Return an error — empty input is invalid |
| Invalid priority string (e.g., "Critical") | Return an error with a descriptive message |
| Input is not a list (e.g., a string is passed) | Return a type error |
| All tasks have the same priority | Maintain the original input order |
| Single task provided | Return the task as-is |

---

## 4. Flow Diagram

```
Input: ["High", "Low", "Medium"]
        │
        ▼
Validation Check (Valid priorities? Is it a list?)
        │
        ├── Invalid ──> Return Error
        │
        └── Valid ──> Sort by Priority Rank (Stable Sort)
                        │
                        ▼
              Output: ["High", "Medium", "Low"]

```

---

## 5. Why Stable Sort?

If a standard, unstable sorting algorithm were used, the final order of tasks with identical priorities could become randomized. Utilizing a stable sort guarantees that if two "High" priority tasks are submitted, the one that arrived first in the input will be executed first. This ensures fair, deterministic, and predictable scheduling behavior.