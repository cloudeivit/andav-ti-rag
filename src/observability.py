import csv
import json
import time
import psutil
from pathlib import Path
from datetime import datetime


LOGS_DIR = Path("logs")
METRICS_DIR = Path("metrics")

LOGS_DIR.mkdir(exist_ok=True)
METRICS_DIR.mkdir(exist_ok=True)

LOG_FILE = LOGS_DIR / "agent_logs.jsonl"
METRICS_FILE = METRICS_DIR / "agent_metrics.csv"


def init_metrics_file():
    if not METRICS_FILE.exists():
        with METRICS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "timestamp",
                "ticket",
                "expected_priority",
                "detected_priority",
                "expected_escalation",
                "detected_escalation",
                "latency_seconds",
                "success",
                "error",
                "response_length",
                "memory_usage_mb",
                "precision_match",
                "consistency_group"
            ])


def log_event(event_type: str, data: dict):
    event = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,
        "data": data
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False) + "\n")


def get_memory_usage_mb() -> float:
    process = psutil.Process()
    memory = process.memory_info().rss / 1024 / 1024
    return round(memory, 2)


def extract_priority(response: str) -> str:
    text = response.lower()

    if "prioridad alta" in text or "prioridad: alta" in text or "alta." in text:
        return "Alta"

    if "prioridad media" in text or "prioridad: media" in text or "media." in text:
        return "Media"

    if "prioridad baja" in text or "prioridad: baja" in text or "baja." in text:
        return "Baja"

    return "No detectada"


def extract_escalation(response: str) -> str:
    text = response.lower()

    if "escalar" in text or "nivel 2" in text or "soporte nivel 2" in text:
        return "Escalar"

    return "No escalar"


def save_metric(
    ticket: str,
    expected_priority: str,
    detected_priority: str,
    expected_escalation: str,
    detected_escalation: str,
    latency_seconds: float,
    success: bool,
    error: str,
    response_length: int,
    memory_usage_mb: float,
    consistency_group: str
):
    init_metrics_file()

    precision_match = (
        expected_priority.lower() == detected_priority.lower()
        and expected_escalation.lower() == detected_escalation.lower()
    )

    with METRICS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().isoformat(),
            ticket,
            expected_priority,
            detected_priority,
            expected_escalation,
            detected_escalation,
            round(latency_seconds, 2),
            success,
            error,
            response_length,
            memory_usage_mb,
            precision_match,
            consistency_group
        ])


def run_observed_ticket(agent, test_case: dict):
    ticket = test_case["ticket"]
    expected_priority = test_case["expected_priority"]
    expected_escalation = test_case["expected_escalation"]
    consistency_group = test_case.get("consistency_group", "general")

    start_time = time.time()
    success = True
    error = ""
    response = ""

    log_event("ticket_started", {"ticket": ticket})

    try:
        response = agent.process_ticket(ticket)
    except Exception as e:
        success = False
        error = str(e)
        log_event("ticket_error", {"ticket": ticket, "error": error})

    end_time = time.time()
    latency = end_time - start_time
    memory_usage = get_memory_usage_mb()

    detected_priority = extract_priority(response)
    detected_escalation = extract_escalation(response)
    response_length = len(response)

    save_metric(
        ticket=ticket,
        expected_priority=expected_priority,
        detected_priority=detected_priority,
        expected_escalation=expected_escalation,
        detected_escalation=detected_escalation,
        latency_seconds=latency,
        success=success,
        error=error,
        response_length=response_length,
        memory_usage_mb=memory_usage,
        consistency_group=consistency_group
    )

    log_event("ticket_finished", {
        "ticket": ticket,
        "expected_priority": expected_priority,
        "detected_priority": detected_priority,
        "expected_escalation": expected_escalation,
        "detected_escalation": detected_escalation,
        "latency_seconds": latency,
        "success": success
    })

    return response