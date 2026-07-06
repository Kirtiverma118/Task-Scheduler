import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from scheduler import schedule_tasks


#UNIT TESTS: Basic rules

def test_basic_order():
    result = schedule_tasks(["High", "Low", "Medium"])
    assert result["execution_order"] == ["High", "Medium", "Low"]


def test_all_high():
    result = schedule_tasks(["High", "High", "High"])
    assert result["execution_order"] == ["High", "High", "High"]


def test_all_low():
    result = schedule_tasks(["Low", "Low"])
    assert result["execution_order"] == ["Low", "Low"]


def test_single_task():
    result = schedule_tasks(["Medium"])
    assert result["execution_order"] == ["Medium"]


def test_high_always_first():
    result = schedule_tasks(["Low", "Medium", "High"])
    assert result["execution_order"][0] == "High"


def test_low_always_last():
    result = schedule_tasks(["Low", "Medium", "High"])
    assert result["execution_order"][-1] == "Low"


def test_stable_sort_same_priority():
    result = schedule_tasks(["High", "Low", "High"])
    assert result["execution_order"] == ["High", "High", "Low"]


def test_summary_count_is_correct():
    result = schedule_tasks(["High", "Low", "Medium", "High", "Low"])
    assert result["summary"]["High"] == 2
    assert result["summary"]["Medium"] == 1
    assert result["summary"]["Low"] == 2


def test_total_tasks_count():
    result = schedule_tasks(["High", "Low", "Medium"])
    assert result["total_tasks"] == 3


#EDGE CASE TESTS

def test_empty_list_returns_error():
    result = schedule_tasks([])
    assert "error" in result


def test_invalid_priority_returns_error():
    result = schedule_tasks(["High", "Critical", "Low"])
    assert "error" in result


def test_non_list_input_returns_error():
    result = schedule_tasks("High")
    assert "error" in result


def test_large_mixed_input():
    tasks = ["Low", "High", "Medium", "Low", "High", "High", "Medium"]
    result = schedule_tasks(tasks)
    order = result["execution_order"]
    # Verify: pehle sare High, phir Medium, phir Low
    high_indices = [i for i, t in enumerate(order) if t == "High"]
    med_indices  = [i for i, t in enumerate(order) if t == "Medium"]
    low_indices  = [i for i, t in enumerate(order) if t == "Low"]
    assert max(high_indices) < min(med_indices)
    assert max(med_indices) < min(low_indices)


def test_deterministic():
    tasks = ["Medium", "High", "Low"]
    assert schedule_tasks(tasks) == schedule_tasks(tasks)


# SIMULATION TESTS: Full scheduling flows

def test_simulation_all_priorities_mixed():
    tasks = ["Low", "High", "Medium", "High", "Low", "Medium", "High"]
    result = schedule_tasks(tasks)
    order = result["execution_order"]
    assert order.count("High") == 3
    assert order.count("Medium") == 2
    assert order.count("Low") == 2
    assert order[0] == "High"
    assert order[-1] == "Low"


def test_simulation_only_medium_and_low():
    tasks = ["Low", "Medium", "Low", "Medium"]
    result = schedule_tasks(tasks)
    order = result["execution_order"]
    assert order == ["Medium", "Medium", "Low", "Low"]


def test_simulation_critical_workload_scenario():
    tasks = ["Low", "Low", "Low", "High"]
    result = schedule_tasks(tasks)
    assert result["execution_order"][0] == "High"
