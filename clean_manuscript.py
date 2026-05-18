import os
import re # Import the regular expressions library

# --- ⚙️ CONFIGURATION ⚙️ ---
INPUT_FILENAME = "Duncan The Man Hunter - Book 1 (Audio Script).txt"
OUTPUT_FILENAME = "Duncan The Man Hunter - Book 1 (Clean Manuscript).txt"
# ------------------------------------------------------------------


def clean_script_for_publishing(input_file, output_file):
    """Reads an audio script and removes all performance cues ([...]) to create a clean manuscript."""

    print(f"--- Starting Manuscript Cleanup ---")
    
    if not os.path.exists(input_file):
        print(f"❌ ERROR: Input file not found: '{input_file}'")
        return

    print(f"▶️  Reading audio script: '{input_file}'")
    # --- THIS IS THE ONLY LINE THAT HAS CHANGED ---
    # We are now telling Python to use the Windows-1252 encoding.
    with open(input_file, 'r', encoding='cp1252') as f:
        script_content = f.read()

    # This finds all text inside [...] and deletes it.
    clean_content = re.sub(r'\[.*?\]', '', script_content)
    
    # This cleans up extra blank lines.
    clean_content = re.sub(r'\n{3,}', '\n\n', clean_content)

    # Save the new, clean manuscript using the standard UTF-8 encoding
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(clean_content.strip())

    print(f"\n🎉 Success! Clean manuscript saved as '{output_file}' 🎉")


# --- ▶️ SCRIPT EXECUTION ▶️ ---
if __name__ == "__main__":
    clean_script_for_publishing(INPUT_FILENAME, OUTPUT_FILENAME)