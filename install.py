import subprocess
import sys

packages = ['audio-recorder-streamlit', 'SpeechRecognition']

for pkg in packages:
    print(f"Installing {pkg}...")
    result = subprocess.run([sys.executable, '-m', 'pip', 'install', pkg], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    print("-" * 50)

# Verify
print("\nVerifying installations:")
for pkg in packages:
    result = subprocess.run([sys.executable, '-m', 'pip', 'show', pkg], capture_output=True, text=True)
    if "Name:" in result.stdout:
        print(f"✓ {pkg} installed")
    else:
        print(f"✗ {pkg} NOT installed")

