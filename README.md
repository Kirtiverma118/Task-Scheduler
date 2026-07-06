# Priority-Based Task Scheduler

## 📌 Overview

This module implements a **Priority-Based Task Scheduler** that processes tasks in order of their importance — High priority tasks always execute first, followed by Medium, and then Low priority tasks.

- **Assigned To:** Kirti
- **Module:** Load Balancing & Scheduling Algorithms
- **Difficulty:** Medium
- **Duration:** 2–3 Days
- **Reporting To:** Nithin Goli

---

## 🎯 Objective

Learn how priority queues schedule important tasks before others. Critical workloads must receive resources before low-priority tasks.

---

## 👩‍💻 What I Did

For this task, I implemented the complete Priority-Based Task Scheduler module end-to-end:

1. **Designed the scheduling logic** — I defined a priority rank mapping (`High=1`, `Medium=2`, `Low=3`) and wrote the core `schedule_tasks()` function that takes a list of task priorities and returns them sorted in the correct execution order.

2. **Used stable sort** — I ensured that tasks of the same priority maintain their original input order (fair and predictable behaviour), using Python's built-in `sorted()` which is stable by default.

3. **Added input validation** — The scheduler validates every input before processing:
   - Rejects empty lists
   - Rejects invalid priority strings (anything other than "High", "Medium", "Low")
   - Rejects non-list inputs
   - Returns a clear error message for all invalid inputs instead of crashing.

4. **Built the API endpoint** — I wrapped the scheduling logic in a Flask app with a `POST /schedule` route that accepts a JSON list of tasks and returns the sorted execution order along with a summary count.

5. **Wrote the scheduler rules document** — scheduler-rules.md explains the priority levels, sorting rule, edge case handling, and includes a flow diagram.

6. **Wrote and ran the full test suite**:
   - Basic ordering tests (High first, Low last, stable sort)
   - Summary and count verification
   - Edge case tests (empty list, invalid priority, non-list input)
   - Simulation tests (real-world mixed flows, critical workload scenario)
   - Determinism check (same input always gives same output)
   - All test cases passed before submission.

---

## 🛠️ How It Works

**Input (JSON):**
```json
{
  "tasks": ["High", "Low", "Medium"]
}
```

**Output (JSON):**
```json
{
  "execution_order": ["High", "Medium", "Low"],
  "summary": { "High": 1, "Medium": 1, "Low": 1 },
  "total_tasks": 3
}
```

---

## ✅ Acceptance Criteria

- [x] High priority tasks execute first — verified by tests
- [x] Python Implementation complete
- [x] README included
- [x] Test Results — all tests pass
