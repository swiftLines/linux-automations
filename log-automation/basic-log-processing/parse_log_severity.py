from pathlib import Path

script_directory = Path(__file__).resolve().parent

log_file = script_directory  / "lab_logs" / "severity_test.log"
summary_output_file = script_directory / "lab_logs" / "parsed_severity_summary.txt" 

info_count = 0
warning_count = 0
error_count = 0
critical_count = 0

with open(log_file, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.split(maxsplit=3)
        severity = parts[2]    
	
        if severity == "INFO":
            info_count += 1
        elif severity == "WARNING":
            warning_count += 1
        elif severity == "ERROR":
            error_count += 1
        elif severity == "CRITICAL":
            critical_count += 1

total_events = info_count + warning_count + error_count + critical_count

with open(summary_output_file, "w", encoding="utf-8") as out:
    out.write("SYSTEM LOG SEVERITY REPORT\n")
    out.write("--------------------------\n")
    out.write(f"INFO: {info_count}\n")
    out.write(f"WARNING: {warning_count}\n")
    out.write(f"ERROR: {error_count}\n")
    out.write(f"CRITICAL: {critical_count}\n\n")

    out.write(f"Total events: {total_events}\n")
    out.write(f"Total alerts: {error_count + critical_count}\n")
	
print(summary_output_file.read_text(encoding="utf-8"), end="")

