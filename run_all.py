import os
import json
import subprocess

DATASET = []

for folder in sorted(os.listdir(".")):
    if not folder.startswith("day"):
        continue

    day_path = os.path.join(".", folder)
    if not os.path.isdir(day_path):
        continue

    day_nr = int(folder.replace("day", ""))
    print(f"day_nr: {day_nr}")
    script_path = os.path.join(day_path, "script.py")
    input_path = os.path.join(day_path, "input.txt")
    result_path = os.path.join(day_path, "result.txt")
    prompt_path = os.path.join(day_path, "gpt_prompt.txt")

    if not all(os.path.exists(p) for p in [script_path, input_path, prompt_path]):
        print(f"Skipping {folder} (missing files)")
        continue

    # Run solution and capture output
    with open(input_path, "r") as infile:
        result = subprocess.run(
            ["python3", script_path],
            stdin=infile,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

    output = result.stdout.strip()

    # Save result.txt
    with open(result_path, "w") as f:
        f.write(output)

    # Load prompt & solution
    with open(prompt_path, "r") as f:
        solution_prompt = f.read()

    with open(script_path, "r") as f:
        solution_code = f.read()

    DATASET.append({
        "solved": True,
        "advent_day": day_nr,
        "puzzle_nr": 1,
        "solution_prompt": solution_prompt,
        "solution_result": solution_code
    })

# Save  dataset
with open("dataset.json", "w") as f:
    json.dump(DATASET, f, indent=2)

print("✅ All days executed. Results saved. Dataset written to dataset.json")
