import sys
from pathlib import Path

# Add src to sys.path
sys.path.append(str(Path.cwd() / 'src'))

from agents.playwright_agent import PlaywrightAgent

def test_generate_script():
    agent = PlaywrightAgent()
    try:
        output = agent.generate_script("Test Title", "Summary", "Description")
        print("Success! Output generated.")
        print(f"Output length: {len(output)}")
        # Check if it contains the header and the script content
        if "test_parabank_core_flows" in output:
            print("Verified: output contains expected function.")
    except NameError as e:
        print(f"Failed: NameError encountered - {e}")
    except Exception as e:
        print(f"Failed: An error occurred - {e}")

if __name__ == "__main__":
    test_generate_script()
