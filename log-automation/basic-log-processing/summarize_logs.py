from pathlib import Path

# 1. Get the directory where THIS Python script lives
script_dir = Path(__file__).resolve().parent

# 2. Build the paths to the input and output files
log_file = script_dir / "lab_logs" / "system.log"
output_file= script_dir / "lab_logs" / "severity_summary.txt"

# 3. Read the file and maintain count for error and critical logs
error_count = 0
critical_count = 0

with open(log_file, "r", encoding="utf-8") as file:
    for line in file:
        if "ERROR" in line:
            error_count += 1
        elif "CRITICAL" in line:
            critical_count += 1

# 4. Calculate the combined number of alerts
combined_count = error_count + critical_count

# 5. Write the results to txt file
with open(output_file, "w", encoding="utf-8") as out:
    out.write(f"ERROR count: {error_count}\n")
    out.write(f"CRITICAL count: {critical_count}\n")
    out.write(f"Total alerts: {combined_count}\n")

# 6. Read the file and display its contents in the terminal
print(output_file.read_text(encoding="utf-8"), end="")
	    
