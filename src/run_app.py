import os
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

from utils.paths import ENV_FILE, load_dotenv

EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def open_in_edge(url: str) -> None:
    for path in EDGE_PATHS:
        if os.path.exists(path):
            webbrowser.register('edge', None, webbrowser.BackgroundBrowser(path))
            webbrowser.get('edge').open_new(url)
            return
    print('Microsoft Edge executable not found in standard locations. Opening default browser instead.')
    webbrowser.open_new(url)




if __name__ == '__main__':
    port = 8501
    url = f'http://localhost:{port}'
    load_dotenv(ENV_FILE)

    env = os.environ.copy()
    env.setdefault('GROQ_MODEL', 'llama-3.3-70b-versatile')
    env.setdefault('GROQ_PROVIDER', 'Groq')

    try:
        process = subprocess.Popen(
            [sys.executable, '-m', 'streamlit', 'run', 'streamlit_app.py', '--server.port', str(port)],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            env=env,
        )
    except FileNotFoundError as exc:
        print('Unable to start Streamlit. Is it installed?')
        raise exc

    time.sleep(3)
    print(f'Opening Streamlit UI in Microsoft Edge at {url}')
    open_in_edge(url)
    process.wait()
