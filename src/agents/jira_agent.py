import base64
import requests
from typing import Dict, Any


class JiraAgent:
    def __init__(self):
        self.base_url = None
        self.api_key = None
        self.issue_key = None
        self.email = None

    def fetch_story(self, jira_base_url: str, jira_api_key: str, jira_issue_key: str, jira_user_email: str = None) -> Dict[str, Any]:
        self.base_url = jira_base_url.rstrip('/')
        self.api_key = jira_api_key
        self.issue_key = jira_issue_key
        self.email = jira_user_email

        if not self.base_url or not self.api_key or not self.issue_key:
            raise ValueError('Jira base URL, API key, and issue key are required.')

        url = f'{self.base_url}/rest/api/3/issue/{self.issue_key}'
        headers = {'Accept': 'application/json'}

        if self.email:
            token = base64.b64encode(f'{self.email}:{self.api_key}'.encode()).decode()
            headers['Authorization'] = f'Basic {token}'
        else:
            headers['Authorization'] = f'Bearer {self.api_key}'

        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        payload = response.json()
        fields = payload.get('fields', {})
        summary = fields.get('summary', '')
        description = self._extract_description(fields.get('description'))

        return {
            'key': self.issue_key,
            'summary': summary,
            'description': description,
            'type': fields.get('issuetype', {}).get('name', ''),
        }

    def _extract_description(self, description_field):
        if description_field is None:
            return ''
        if isinstance(description_field, str):
            return description_field
        if isinstance(description_field, dict):
            if description_field.get('type') == 'doc':
                lines = []
                for block in description_field.get('content', []):
                    if block.get('type') == 'paragraph':
                        text = ''.join(
                            item.get('text', '')
                            for item in block.get('content', [])
                            if item.get('type') == 'text'
                        )
                        lines.append(text)
                return '\n\n'.join(lines)
            return description_field.get('plain', '') or str(description_field)
        return str(description_field)
