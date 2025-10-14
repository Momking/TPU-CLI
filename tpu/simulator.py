import subprocess

def run(program_path):
    # Run the verilated simulation binary, e.g., ./obj_dir/Vtpu_core
    try:
        result = subprocess.run(
            ["./obj_dir/Vtpu_core", program_path],
            capture_output=True,
            text=True,
            check=True
        )
        print("=== Simulation Output ===")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print("Simulation failed:", e.stderr)

