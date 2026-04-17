from pathlib import Path

correct = '''from agents.model_agent import ModelAgent


class PlaywrightAgent:
    def __init__(self):
        self.model_name = ModelAgent().model_name

    def generate_script(self, story_title: str, story_summary: str, story_description: str) -> str:
        title = story_title or 'PARABANK Test Script'
        header = (
            f'"""\nGenerated Playwright Python script for {title}\n'
            f'Using model: {self.model_name}\n"""\n\n'
        )
        script = """from playwright.sync_api import sync_playwright


def test_parabank_core_flows():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://parabank.parasoft.com/parabank/index.htm")

        # Login & account overview flow
        page.fill("input[name=uname]", "testuser")
        page.fill("input[name=password]", "testpass")
        page.click("input[value='Log In']")
        assert page.locator("text=Accounts Overview").is_visible()

        # Fund transfer flow
        page.click("text=Transfer Funds")
        page.fill("input[name=fromAccountId]", "12345")
        page.fill("input[name=toAccountId]", "54321")
        page.fill("input[name=amount]", "50")
        page.click("input[value='Transfer']")
        assert page.locator("text=Transfer Complete!").is_visible()

        # Bill payment flow
        page.click("text=Bill Pay")
        page.fill("input[name=payee.name]", "Electric Company")
        page.fill("input[name=payee.address.street]", "123 Main St")
        page.fill("input[name=payee.phoneNumber]", "555-1234")
        page.fill("input[name=payee.accountNumber]", "98765")
        page.fill("input[name=amount]", "75")
        page.click("input[value='Send Payment']")
        assert page.locator("text=Bill Payment Complete").is_visible()

        # User registration flow
        page.goto("https://parabank.parasoft.com/parabank/register.htm")
        page.fill("input[name=customer.firstName]", "Sam")
        page.fill("input[name=customer.lastName]", "Tester")
        page.fill("input[name=customer.address.street]", "1 Test Ave")
        page.fill("input[name=customer.city]", "Testville")
        page.fill("input[name=customer.state]", "TX")
        page.fill("input[name=customer.zipCode]", "75001")
        page.fill("input[name=customer.phoneNumber]", "555-5678")
        page.fill("input[name=customer.ssn]", "123-45-6789")
        page.fill("input[name=customer.username]", "newuser")
        page.fill("input[name=customer.password]", "SecurePass123")
        page.fill("input[name=confirmPassword]", "SecurePass123")
        page.click("input[value='Register']")
        assert page.locator("text=Your account was created successfully").is_visible()

        browser.close()
"""
        return header + script
'''
Path('agents/playwright_agent.py').write_text(correct, encoding='utf-8')
print('rewritten')
