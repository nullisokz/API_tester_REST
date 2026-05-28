import subprocess
import os

TEST_SUITE = [
    {"framework": "gin",     "type": "get",  "script": "k6_get_test.js"},
    {"framework": "gin",     "type": "post", "script": "k6_post_test.js"},
    {"framework": "dotnet",  "type": "get",  "script": "k6_get_test.js"},
    {"framework": "dotnet",  "type": "post", "script": "k6_post_test.js"},
    {"framework": "fastapi", "type": "get",  "script": "k6_get_test.js"},
    {"framework": "fastapi", "type": "post", "script": "k6_post_test.js"},
]

def run_benchmark():
    os.makedirs("results", exist_ok=True)

    for test in TEST_SUITE:
        framework = test["framework"]
        test_type = test["type"]
        script = test["script"]

        output_filename = f"results/{framework}_{test_type}.json"

        print("\n" + "=" * 60)
        print(f"STARTAR TEST: {framework.upper()} ({test_type.upper()})")
        print(f"SCRIPT: {script}")
        print(f"OUTPUT: {output_filename}")
        print("=" * 60)

        input(f"\nSäkerställ att {framework.upper()} kör på :8000 → Enter för att starta...\n")

        cmd = [
            "k6", "run",
            "--out", f"json={output_filename}",
            script
        ]

        try:
            subprocess.run(cmd, check=True)
            print(f"\n✓ KLART: {output_filename}\n")

        except subprocess.CalledProcessError as e:
            if e.returncode == 99:
                print(f"\n⚠ Threshold bröts (data sparad i {output_filename})\n")
            else:
                print(f"\n✗ FEL vid körning: {e}\n")

if __name__ == "__main__":
    run_benchmark()