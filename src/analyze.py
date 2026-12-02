import os
import re

# Patterns to look for in crash memos
ERROR_PATTERNS = {
    "Memory Leak/OOM": r"(Out of memory|oom-killer|allocation failed)",
    "Segmentation Fault": r"(segfault|Segmentation fault|invalid opcode)",
    "Interrupt Conflict": r"(irq\s+\d+:\s+.+too many interrupts|interrupt conflict)",
    "Kernel Panic": r"(Kernel panic|Fatal exception)",
}

def analyze_memo(file_path):
    print(f"Analyzing {file_path}...")
    with open(file_path, 'r') as f:
        content = f.read()

    findings = []
    for error_name, pattern in ERROR_PATTERNS.items():
        if re.search(pattern, content, re.IGNORECASE):
            findings.append(error_name)

    return findings

def analyze_all():
    memo_dir = "memos/"
    if not os.path.exists(memo_dir):
        print("No memos directory found.")
        return

    files = [f for f in os.listdir(memo_dir) if f.endswith(".txt")]
    if not files:
        print("No memo files to analyze.")
        return

    print(f"Found {len(files)} memos. Scanning for issues...\n")
    for file in sorted(files):
        path = os.path.join(memo_dir, file)
        results = analyze_memo(path)
        if results:
            print(f"[{file}] Findings: {', '.join(results)}")
        else:
            print(f"[{file}] No common patterns found.")

if __name__ == "__main__":
    analyze_all()
