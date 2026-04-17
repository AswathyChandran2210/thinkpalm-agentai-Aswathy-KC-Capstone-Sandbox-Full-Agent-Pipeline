from agents.model_agent import ModelAgent


class CoverageAgent:
    def __init__(self):
        self.model_name = ModelAgent().model_name

    def analyze_gaps(self, story_summary: str, story_description: str) -> str:
        text = ' '.join([story_summary or '', story_description or '']).lower()
        flows = [
            ('login', 'Login and account overview'),
            ('transfer', 'Fund transfer'),
            ('payment', 'Bill payment'),
            ('bill pay', 'Bill payment'),
            ('register', 'User registration'),
            ('sign up', 'User registration'),
        ]
        covered = []
        for keyword, label in flows:
            if keyword in text and label not in covered:
                covered.append(label)

        details = (
            f'Coverage analysis generated with GROQ_MODEL={self.model_name}\n\n'
            'The following assessment is based on the current Jira story flow:\n'
        )

        if covered:
            coverage_lines = [f'- This story appears focused on: {", ".join(covered)}.']
            coverage_lines.append('- Verify acceptance criteria and edge cases for the identified flow.')
        else:
            coverage_lines = [
                '- The current story flow could not be clearly identified from the summary or description.',
                '- Review the Jira story and ensure the key flow is expressed clearly for coverage analysis.',
            ]

        return details + '\n'.join(coverage_lines)
