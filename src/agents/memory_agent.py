import json
from pathlib import Path
from typing import Any, Dict, List


class MemoryAgent:
    def __init__(self, path: Path):
        self.path = path
        self._ensure_file()

    def _ensure_file(self) -> None:
        if not self.path.exists():
            self.path.write_text(json.dumps({'current_story': None, 'history': []}, indent=2), encoding='utf-8')

    def load(self) -> Dict[str, Any]:
        try:
            memory = json.loads(self.path.read_text(encoding='utf-8'))
            if 'current_story' not in memory:
                memory['current_story'] = None
            if 'history' not in memory:
                memory['history'] = []
            return memory
        except Exception:
            return {'current_story': None, 'history': []}

    def save_current_story(self, current_story: Dict[str, Any]) -> None:
        memory = self.load()
        memory['current_story'] = current_story
        self.path.write_text(json.dumps(memory, indent=2), encoding='utf-8')

    def save_history_item(self, item: Dict[str, Any]) -> None:
        memory = self.load()
        history = memory.get('history', [])
        history.append(item)
        memory['history'] = history
        self.path.write_text(json.dumps(memory, indent=2), encoding='utf-8')

    def save_memory(self, item: Dict[str, Any]) -> None:
        memory = self.load()
        history = memory.get('history', [])
        history.append(item)
        memory['history'] = history
        self.path.write_text(json.dumps(memory, indent=2), encoding='utf-8')

    def get_history(self) -> List[Dict[str, Any]]:
        memory = self.load()
        return memory.get('history', [])

    def clear_history(self) -> None:
        memory = self.load()
        memory['history'] = []
        self.path.write_text(json.dumps(memory, indent=2), encoding='utf-8')

    def clear(self) -> None:
        self.path.write_text(json.dumps({'current_story': None, 'history': []}, indent=2), encoding='utf-8')
