PRIORITY_ORDER = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

VALID_PRIORITIES = set(PRIORITY_ORDER.keys())


def validate_tasks(tasks):
    """
    Returns: (is_valid: bool, error_message: str or None)
    """
    if not isinstance(tasks, list):
        return False, "Input must be a list of task priorities."

    if len(tasks) == 0:
        return False, "Task list cannot be empty."

    for task in tasks:
        if task not in VALID_PRIORITIES:
            return False, f"Invalid priority '{task}'. Allowed values: High, Medium, Low."

    return True, None


def schedule_tasks(tasks: list) -> dict:
    """

    Parameters
    ----------
    tasks : list
        List of task priorities. Each task should be one of "High", "Medium", or "Low".
    Returns
    -------
    dict
        {
          "execution_order": ["High", "Medium", "Low"],
          "summary": { "High": 1, "Medium": 1, "Low": 1 },
          "total_tasks": 3
        }
    """
    is_valid, error = validate_tasks(tasks)
    if not is_valid:
        return {"error": error}

    sorted_tasks = sorted(tasks, key=lambda t: PRIORITY_ORDER[t])

    summary = {"High": 0, "Medium": 0, "Low": 0}
    for task in tasks:
        summary[task] += 1

    return {
        "execution_order": sorted_tasks,
        "summary": summary,
        "total_tasks": len(sorted_tasks)
    }
