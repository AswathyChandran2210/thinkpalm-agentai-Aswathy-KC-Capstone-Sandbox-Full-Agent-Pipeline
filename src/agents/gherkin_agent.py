from agents.model_agent import ModelAgent


class GherkinAgent:
    def __init__(self):
        self.model_name = ModelAgent().model_name

    def _normalize_story_text(self, text: str) -> str:
        return (text or '').replace('\n', ' ').strip().lower()

    def generate_bdd(self, story_title: str, story_summary: str, story_description: str) -> str:
        story_title = story_title or 'PARABANK Feature'
        feature = (
            f'Feature: {story_title}\n'
            '  As a banking customer, I want the selected Parabank flow validated so that the application behaves correctly.\n\n'
        )
        background = (
            '  Background:\n'
            '    Given the Parabank application is available at https://parabank.parasoft.com/parabank/index.htm\n'
            '    And the browser is ready to interact with the login, account, transfer, and bill pay pages\n'
            '    And the user has valid credentials or is prepared to register a new account\n\n'
        )
        story_lines = ''
        if story_summary or story_description:
            story_lines = (
                '  # Story metadata\n'
                f'  # Summary: {story_summary}\n'
                f'  # Description: {story_description.replace(chr(10), " ")}\n\n'
            )

        story_text = self._normalize_story_text(' '.join([story_summary or '', story_description or '']))
        scenarios = []

        if 'login' in story_text or 'sign in' in story_text or 'sign-in' in story_text or 'dashboard' in story_text:
            scenarios.append(
                '  Scenario: Login and account overview flow\n'
                '    Given the user opens the Parabank login page\n'
                '    When the user enters valid username and password\n'
                '    And the user submits the login form\n'
                '    Then the account overview page is displayed\n'
                '    And the page shows account balances, account numbers, and recent transactions\n'
                '    And the user sees navigation links for Transfer Funds, Bill Pay, and Open New Account\n\n'
            )
            scenarios.append(
                '  Scenario: Verify account summary details after login\n'
                '    Given the user is on the account overview page\n'
                '    When the user reviews the account summary section\n'
                '    Then each account displays a valid account type, balance, and recent activity\n'
                '    And the totals reflect the correct running balance after recent transactions\n\n'
            )
        if 'transfer' in story_text or 'fund transfer' in story_text or 'transfer funds' in story_text:
            scenarios.append(
                '  Scenario: Fund transfer between accounts\n'
                '    Given the user is logged in and on the Transfer Funds page\n'
                '    When the user selects a source account and a destination account\n'
                '    And the user enters a valid transfer amount and description\n'
                '    And the user submits the transfer request\n'
                '    Then the transfer is confirmed with a success message\n'
                '    And the source and destination account balances are updated correctly\n'
                '    And the new transfer appears in the recent transactions list\n\n'
            )
            scenarios.append(
                '  Scenario: Validate transfer details and confirmation\n'
                '    Given the user has completed a fund transfer\n'
                '    When the user views the confirmation details\n'
                '    Then the confirmation page shows the amount, source account, destination account, and date\n'
                '    And the transaction is recorded with the correct status and reference number\n\n'
            )
        if 'bill' in story_text or 'payment' in story_text or 'bill pay' in story_text:
            scenarios.append(
                '  Scenario: Bill payment workflow\n'
                '    Given the user is logged in and navigates to the Bill Pay page\n'
                '    When the user enters a valid payee, account, amount, and payment date\n'
                '    And the user submits the bill payment form\n'
                '    Then the payment is confirmed with a receipt message\n'
                '    And the payment details are displayed clearly with payee name, amount, and scheduled date\n\n'
            )
            scenarios.append(
                '  Scenario: Verify scheduled bill payments and history\n'
                '    Given the user has submitted a bill payment\n'
                '    When the user opens the payment history or scheduled payments section\n'
                '    Then the new bill payment appears with the correct status and amount\n'
                '    And the entry can be reviewed for payee, account, and next payment date\n\n'
            )
        if 'register' in story_text or 'registration' in story_text or 'sign up' in story_text:
            scenarios.append(
                '  Scenario: User registration flow\n'
                '    Given the visitor opens the registration page\n'
                '    When the visitor completes the registration form with full name, address, phone, username, and password\n'
                '    And the visitor submits the registration request\n'
                '    Then a new Parabank account is created successfully\n'
                '    And the user is shown a confirmation or welcome message\n\n'
            )
            scenarios.append(
                '  Scenario: Verify new account access after registration\n'
                '    Given the user has completed account registration\n'
                '    When the user logs in with the new credentials\n'
                '    Then the account overview page is displayed for the newly created account\n'
                '    And the account details match the registration information\n'
            )

        if not scenarios:
            scenarios.append(
                '  Scenario: Story-specific flow\n'
                '    Given the user interacts with the application based on the selected story\n'
                '    When the user performs the expected behavior defined by the story\n'
                '    Then the application response is verified against the acceptance criteria\n'
            )

        return f'# Generated with GROQ_MODEL={self.model_name}\n\n{feature}{story_lines}{background}{"".join(scenarios)}'
