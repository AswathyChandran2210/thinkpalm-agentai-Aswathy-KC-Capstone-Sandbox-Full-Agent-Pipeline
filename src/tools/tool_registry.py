import os
from agents.coverage_agent import CoverageAgent
from agents.gherkin_agent import GherkinAgent
from agents.jira_agent import JiraAgent
from agents.playwright_agent import PlaywrightAgent


def fetch_jira_tool(story_key):
    if not story_key:
        raise ValueError('Jira Story ID is required for Jira fetch')

    jira_base_url = os.getenv('JIRA_BASE_URL', 'https://your-domain.atlassian.net')
    jira_api_key = os.getenv('JIRA_API_KEY', '')
    jira_user_email = os.getenv('JIRA_USER_EMAIL', '')

    if not jira_api_key:
        raise ValueError('JIRA_API_KEY is not configured in environment variables.')

    jira_agent = JiraAgent()
    return jira_agent.fetch_story(jira_base_url, jira_api_key, story_key, jira_user_email)


def generate_gherkin_tool(jira_data):
    if not isinstance(jira_data, dict):
        raise ValueError('Jira data must be a dictionary.')

    story_title = jira_data.get('summary') or jira_data.get('key', 'PARABANK Feature')
    story_summary = jira_data.get('summary', '')
    story_description = jira_data.get('description', '')

    gherkin_agent = GherkinAgent()
    return gherkin_agent.generate_bdd(story_title, story_summary, story_description)


def generate_playwright_tool(gherkin):
    if not isinstance(gherkin, str):
        raise ValueError('Gherkin input must be a string.')

    feature_title = 'PARABANK Test Script'
    for line in gherkin.splitlines():
        if line.startswith('Feature:'):
            feature_title = line.replace('Feature:', '').strip() or feature_title
            break

    playwright_agent = PlaywrightAgent()
    return playwright_agent.generate_script(feature_title, gherkin, '', screenshot_dir=None)


def generate_coverage_tool(gherkin):
    if not isinstance(gherkin, str):
        raise ValueError('Gherkin input must be a string.')

    coverage_agent = CoverageAgent()
    return coverage_agent.analyze_gaps(gherkin, '')


TOOLS = {
    'jira': fetch_jira_tool,
    'gherkin': generate_gherkin_tool,
    'playwright': generate_playwright_tool,
    'coverage': generate_coverage_tool,
}
