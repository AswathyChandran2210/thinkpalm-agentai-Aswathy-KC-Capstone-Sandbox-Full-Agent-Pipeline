import os
import sys
import unittest
from pathlib import Path

# Ensure the project src directory is importable for tests.
ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / 'src'
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from agents.playwright_agent import PlaywrightAgent


class PlaywrightAgentTest(unittest.TestCase):
    def test_generate_script_contains_playwright_import(self):
        agent = PlaywrightAgent()
        output = agent.generate_script(
            story_title='PARABANK login and transfer',
            story_summary='Login and transfer funds using Parabank',
            story_description='User logs in and transfers money to a saved account.',
            screenshot_dir=str(ROOT / 'tmp_screenshots'),
        )

        self.assertIn('from playwright.sync_api import sync_playwright', output)
        self.assertIn('def test_parabank_story_flow():', output)
        self.assertIn('page.goto("https://parabank.parasoft.com/parabank/index.htm")', output)
        self.assertIn('take_screenshot(page, screenshot_dir, "step0_homepage")', output)
        self.assertIn('step2_transfer_complete', output)

    def test_generate_script_uses_default_screenshot_dir(self):
        agent = PlaywrightAgent()
        output = agent.generate_script(
            story_title='PARABANK registration',
            story_summary='Registration flow for new user',
            story_description='The user signs up for a new account and verifies success.',
        )

        self.assertIn('screenshot_dir = os.path.join("screenshots", "default")', output)
        self.assertIn('step3_registration_complete', output)


if __name__ == '__main__':
    unittest.main()
