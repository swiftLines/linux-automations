from pathlib import Path
from datetime import datetime


# 1. Create a working directory (mirrors: mkdir -p ./lab_logs)
log_dir = Path("lab_logs")
log_dir.mkdir(exist_ok=True)

raw_log = log_dir / "system.log"
alert_report = log_dir / "alerts_summary.txt"

# 2. Generate sample Linux service log entries
sample_logs = [
    "2026-12-14 08:01:12 INFO systemd: Started OpenSSH server daemon.",
    "2026-12-14 08:05:44 WARNING kernel: High memory usage detected on worker-01.",
    "2026-12-14 08:12:03 ERROR nginx: Failed to bind to port 80 (Address already in use).",
    "2026-12-14 08:15:19 INFO cron: Backup job completed successfully.",
    "2026-12-14 08:22:51 CRITICAL sshd: Multiple failed root login attempts from 192.168.1.55.",
    "2026-12-14 08:30:00 ERROR systemd: Unit postgresql.service entered failed state.",
]
raw_log.write_text("\n".join(sample_logs) + "\n")

# 3. Filter error/critical events (mirrors: grep -E "ERROR|CRITICAL" system.log)
alert_lines = [
	line for line in raw_log.read_text().splitlines()
	if "ERROR" in line or "CRITICAL" in line
]

# 4. Write summary report (mirrors: > alerts_summary.txt)
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
report_lines = [
    f"Alert Summary Generated: {timestamp}",
    f"Total Critical/Error Events: {len(alert_lines)}",
    "-" * 50,
    *alert_lines,
]
alert_report.write_text("\n".join(report_lines) + "\n")

print(alert_report.read_text())

