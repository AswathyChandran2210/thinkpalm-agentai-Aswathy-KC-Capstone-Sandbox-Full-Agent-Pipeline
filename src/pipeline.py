from agents.orchestrator_agent import OrchestratorAgent


def run_pipeline(story_key):
    orchestrator = OrchestratorAgent()

    jira_data = orchestrator.call_tool('jira', story_key)
    gherkin = orchestrator.call_tool('gherkin', jira_data)
    playwright_script = orchestrator.call_tool('playwright', gherkin)
    coverage = orchestrator.call_tool('coverage', gherkin)

    return {
        'jira': jira_data,
        'gherkin': gherkin,
        'playwright': playwright_script,
        'coverage': coverage,
    }
