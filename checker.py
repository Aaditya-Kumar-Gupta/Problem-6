import subprocess
import glob
import sys

print("Compiling Main.java...")

compile_result = subprocess.run(
    ["javac", "Main.java"],
    capture_output=True,
    text=True
)

if compile_result.returncode != 0:
    print("Compilation Failed")
    print(compile_result.stderr)
    sys.exit(1)

print("Compilation Successful")

tests = sorted(glob.glob("tests/input*.txt"))

passed = 0

for input_file in tests:

    output_file = input_file.replace("input", "output")

    print(f"Running {input_file}")

    with open(input_file) as f:
        input_data = f.read()

    result = subprocess.run(
        ["java", "Main"],
        input=input_data,
        text=True,
        capture_output=True
    )

    actual = result.stdout.strip()

    with open(output_file) as f:
        expected = f.read().strip()

    if actual == expected:
        print("PASS")
        passed += 1
    else:
        print("FAIL")
        print("----------------------")
        print("Expected")
        print(expected)
        print("----------------------")
        print("Actual")
        print(actual)
        sys.exit(1)

print()
print("==============================")
print(f"Passed {passed}/{len(tests)}")
print("==============================")
