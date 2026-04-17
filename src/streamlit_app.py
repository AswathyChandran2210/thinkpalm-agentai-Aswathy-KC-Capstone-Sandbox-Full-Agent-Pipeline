import glob
import os
import json
import pathlib
from datetime import datetime
import streamlit as st
from agents.jira_agent import JiraAgent
from agents.gherkin_agent import GherkinAgent
from agents.playwright_agent import PlaywrightAgent
from agents.coverage_agent import CoverageAgent
from agents.memory_agent import MemoryAgent
from utils.paths import ENV_FILE, load_dotenv, MEMORY_FILE, SCREENSHOTS_DIR
from pipeline import run_pipeline




def load_custom_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        html, body, [class*="css"], .stApp {
            font-family: 'Inter', 'Segoe UI', sans-serif;
            background: #f3f8ff;
            color: #192a45;
        }

        .block-container {
            padding: 1.5rem 1.5rem 2rem;
            max-width: 1440px;
        }

        .page-header {
            text-align: center;
            padding: 2rem 1rem 1rem;
        }

        .page-header h1 {
            font-size: 3rem;
            letter-spacing: -0.04em;
            margin-bottom: 0.5rem;
            color: #152b49;
        }

        .page-header p {
            color: #5f738f;
            font-size: 1.05rem;
            margin: 0 auto;
            max-width: 760px;
            line-height: 1.75;
        }

        .dashboard-card,
        .sidebar-card {
            background: #ffffff;
            border-radius: 22px;
            border: 1px solid rgba(115, 138, 180, 0.16);
            box-shadow: 0 22px 50px rgba(17, 53, 97, 0.08);
            padding: 24px 26px;
            margin-bottom: 1.5rem;
        }

        .dashboard-card .card-title,
        .sidebar-card .card-title {
            font-size: 1.1rem;
            font-weight: 700;
            margin-bottom: 0.9rem;
            color: #17406d;
        }

        .dashboard-card .card-subtitle,
        .sidebar-card .card-subtitle {
            color: #607492;
            font-size: 0.93rem;
            margin-bottom: 1.4rem;
            line-height: 1.65;
        }

        .dashboard-card .section-label,
        .sidebar-card .section-label {
            display: block;
            margin-bottom: 0.5rem;
            color: #4a637e;
            font-size: 0.95rem;
            font-weight: 600;
        }

        .dashboard-card .stTextInput>div>div>input,
        .dashboard-card .stTextArea>div>div>textarea,
        .stTextInput>div>div>input,
        .stTextArea>div>div>textarea {
            border-radius: 14px !important;
            border: 1px solid rgba(82, 114, 221, 0.18) !important;
            box-shadow: inset 0 2px 12px rgba(82, 114, 221, 0.08);
            min-height: 46px;
            padding: 0.85rem 1rem !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        .stTextInput>div>div>input:focus,
        .stTextArea>div>div>textarea:focus {
            border-color: #3f75f7 !important;
            box-shadow: 0 0 0 3px rgba(63, 117, 247, 0.16) !important;
            outline: none !important;
        }

        .stButton>button {
            border-radius: 12px !important;
            background: linear-gradient(135deg, #4d8dff 0%, #3565de 100%) !important;
            color: #ffffff !important;
            border: none !important;
            padding: 0.95rem 1.5rem !important;
            min-height: 48px;
            font-weight: 700 !important;
            box-shadow: 0 16px 30px rgba(77, 141, 255, 0.18);
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }

        .stForm button {
            background: linear-gradient(135deg, #4d8dff 0%, #3565de 100%) !important;
            color: #ffffff !important;
            border: none !important;
        }

        .stForm button:hover {
            background: linear-gradient(135deg, #5c9dff 0%, #4576ea 100%) !important;
        }

        .stButton>button:hover {
            transform: translateY(-1px) scale(1.01);
            box-shadow: 0 22px 40px rgba(77, 141, 255, 0.28);
            background: linear-gradient(135deg, #3d78ff 0%, #2d5cd8 100%) !important;
        }

        .stSidebar {
            background: #e7effb !important;
            padding: 24px !important;
            border-radius: 24px !important;
            border: 1px solid rgba(112, 138, 188, 0.18) !important;
        }

        .sidebar-section {
            margin-bottom: 1.35rem;
        }

        .section-card {
            background: #ffffff;
            border-radius: 18px;
            box-shadow: 0 18px 40px rgba(17, 56, 105, 0.08);
            padding: 24px;
            margin-bottom: 20px;
            border: 1px solid rgba(115, 138, 180, 0.14);
        }

        .section-title {
            font-size: 1.45rem;
            font-weight: 700;
            color: #17385a;
            margin-bottom: 0.45rem;
        }

        .section-subtitle {
            color: #5a6e8f;
            font-size: 0.98rem;
            margin-bottom: 1.4rem;
            line-height: 1.7;
        }

        .section-card .stTextInput>div>div>input,
        .section-card .stTextArea>div>div>textarea,
        .stTextInput>div>div>input,
        .stTextArea>div>div>textarea {
            border-radius: 14px !important;
            border: 1px solid rgba(82, 114, 221, 0.18) !important;
            box-shadow: inset 0 2px 12px rgba(82, 114, 221, 0.06);
            min-height: 48px;
            padding: 0.9rem 1rem !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        .stTextInput>div>div>input:focus,
        .stTextArea>div>div>textarea:focus {
            border-color: #3f75f7 !important;
            box-shadow: 0 0 0 3px rgba(63, 117, 247, 0.14) !important;
            outline: none !important;
        }

        .stButton>button {
            width: 100% !important;
            border-radius: 12px !important;
            background: linear-gradient(135deg, #4b82ff 0%, #3368d9 100%) !important;
            color: #ffffff !important;
            border: none !important;
            padding: 0.95rem 1rem !important;
            min-height: 48px;
            font-weight: 700 !important;
            box-shadow: 0 16px 32px rgba(77, 141, 255, 0.16);
            transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
            margin-bottom: 0.85rem !important;
        }

        .stButton>button:hover {
            transform: translateY(-1px) scale(1.01);
            box-shadow: 0 22px 42px rgba(77, 141, 255, 0.24);
            background: linear-gradient(135deg, #3c78ff 0%, #2c5cd4 100%) !important;
        }

        .divider {
            height: 1px;
            border: none;
            background: rgba(91, 112, 148, 0.16);
            margin: 1rem 0 1.4rem;
        }

        @media (max-width: 960px) {
            .block-container {
                padding: 1rem 1rem 1.5rem;
            }
            .stButton>button {
                width: 100% !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

load_dotenv(ENV_FILE)

PROJECT_NAME = 'PARABANK INTELLIGENT QA'
TARGET_APP = 'https://parabank.parasoft.com/parabank/index.htm'
GROQ_MODEL = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
GROQ_PROVIDER = os.getenv('GROQ_PROVIDER', 'Groq')


def load_memory():
    memory = MemoryAgent(MEMORY_FILE)
    return memory.load()


def save_current_story(story):
    memory = MemoryAgent(MEMORY_FILE)
    memory.save_current_story(story)


def append_history_entry(story_key: str, action_type: str, content: str, jira_url: str = ''):
    memory = MemoryAgent(MEMORY_FILE)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    entry = {
        'story_key': story_key,
        'action_type': action_type,
        'content': content,
        'timestamp': timestamp,
    }
    if jira_url:
        entry['jira_url'] = jira_url
    memory.save_history_item(entry)


def get_history():
    memory = MemoryAgent(MEMORY_FILE)
    return memory.get_history()


def clear_history():
    memory = MemoryAgent(MEMORY_FILE)
    memory.clear_history()


def create_screenshot_dir(story_key: str) -> str:
    safe_key = story_key.strip() or 'UNKNOWN_STORY'
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    screenshot_path = SCREENSHOTS_DIR / safe_key / timestamp
    screenshot_path.mkdir(parents=True, exist_ok=True)
    return str(screenshot_path)


def sanitize_filename(name: str) -> str:
    safe_name = ''.join(
        c if c.isalnum() or c in (' ', '_', '-') else '_'
        for c in name
    )
    return safe_name.strip().replace(' ', '_') or 'screenshot'


def capture_page_screenshot(url: str, screenshot_dir: str, step_name: str) -> str:
    screenshot_name = sanitize_filename(step_name)
    screenshot_path = pathlib.Path(screenshot_dir) / f"{screenshot_name}.png"
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        try:
            from PIL import ImageGrab
            image = ImageGrab.grab()
            image.save(str(screenshot_path), 'PNG')
            return str(screenshot_path)
        except Exception:
            return ''

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url)
            page.wait_for_load_state('networkidle')
            page.screenshot(path=str(screenshot_path), full_page=True)
            browser.close()
        return str(screenshot_path)
    except Exception:
        try:
            from PIL import ImageGrab
            image = ImageGrab.grab()
            image.save(str(screenshot_path), 'PNG')
            return str(screenshot_path)
        except Exception:
            return ''


def clear_memory():
    memory = MemoryAgent(MEMORY_FILE)
    memory.clear()


def display_sidebar():
    st.sidebar.markdown('<div class="sidebar-card">', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="card-title">📌 Overview</div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="card-subtitle">Use the Jira setup section to fetch a story and generate outputs.</div>', unsafe_allow_html=True)
    st.sidebar.markdown(f'**Project:** {PROJECT_NAME}')
    st.sidebar.markdown(f'**Target app:** [{TARGET_APP}]({TARGET_APP})')
    st.sidebar.markdown('<hr class="divider" />', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-section"><h3>🧠 Memory Status</h3></div>', unsafe_allow_html=True)
    memory = load_memory()
    current_story = memory.get('current_story') or {}
    story_key = current_story.get('key', 'No story loaded yet')
    st.sidebar.markdown(f'**Current story:** {story_key}')
    if current_story.get('summary'):
        st.sidebar.markdown(f'**Summary:** {current_story.get("summary")}')

    if st.sidebar.button('📜 View History'):
        st.session_state.show_history = True

    if st.sidebar.button('🗑 Clear History'):
        clear_history()
        st.sidebar.success('History cleared.')

    st.sidebar.markdown('</div>', unsafe_allow_html=True)


def build_download_button(label, value, file_name, mime='text/plain'):
    if value:
        return st.download_button(label, value.encode('utf-8'), file_name=file_name, mime=mime)
    return False


def main():
    st.set_page_config(page_title=PROJECT_NAME, layout='wide')
    load_custom_styles()
    display_sidebar()

    if 'current_story' not in st.session_state:
        st.session_state.current_story = None
    if 'gherkin_output' not in st.session_state:
        st.session_state.gherkin_output = None
    if 'playwright_output' not in st.session_state:
        st.session_state.playwright_output = None
    if 'playwright_screenshot_dir' not in st.session_state:
        st.session_state.playwright_screenshot_dir = None
    if 'gherkin_screenshot_dir' not in st.session_state:
        st.session_state.gherkin_screenshot_dir = None
    if 'coverage_screenshot_dir' not in st.session_state:
        st.session_state.coverage_screenshot_dir = None
    if 'fetch_screenshot_dir' not in st.session_state:
        st.session_state.fetch_screenshot_dir = None
    if 'coverage_output' not in st.session_state:
        st.session_state.coverage_output = None
    if 'pipeline_result' not in st.session_state:
        st.session_state.pipeline_result = None
    if 'show_history' not in st.session_state:
        st.session_state.show_history = False

    st.markdown(
        '<div class="page-header">'
        f'  <h1>{PROJECT_NAME}</h1>'
        '  <p>A premium single-column dashboard for Jira-driven Parabank test generation.</p>'
        '  <hr class="divider" />'
        '</div>',
        unsafe_allow_html=True,
    )

    jira_base_url = os.getenv('JIRA_BASE_URL', 'https://your-domain.atlassian.net')
    jira_user_email = os.getenv('JIRA_USER_EMAIL', '')
    jira_issue_key = os.getenv('JIRA_ISSUE_KEY') or os.getenv('JIRA_STORY_ID', '')
    fetch_story = False

    # Section 1: Project Details
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📁 Project Details</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Project configuration details for the Parabank Intelligent QA pipeline.</div>', unsafe_allow_html=True)
    st.markdown(f'**Project name:** {PROJECT_NAME}')
    st.markdown(f'**Target application:** [Open Parabank]({TARGET_APP})')
    st.markdown('</div>', unsafe_allow_html=True)

    # Section 2: Jira Setup
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🔗 Jira Setup</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Enter your Jira story details to fetch the current test story.</div>', unsafe_allow_html=True)
    with st.form('jira_setup_form'):
        jira_base_url = st.text_input('Jira Base URL', value=jira_base_url)
        jira_user_email = st.text_input('Jira User Email', value=jira_user_email)
        jira_issue_key = st.text_input('Jira Story ID', value=jira_issue_key)
        fetch_story = st.form_submit_button('Fetch Jira story')
    st.markdown('</div>', unsafe_allow_html=True)

    if fetch_story:
        try:
            jira_api_key = os.getenv('JIRA_API_KEY', '')
            if not jira_api_key:
                st.error('JIRA_API_KEY not configured in environment or .env file.')
            elif not jira_issue_key:
                st.error('Jira Story ID is required.')
            else:
                jira_agent = JiraAgent()
                story = jira_agent.fetch_story(jira_base_url, jira_api_key, jira_issue_key, jira_user_email)
                story_key = story.get('key', jira_issue_key)
                story_title = story.get('summary', '')
                story_summary = story.get('summary', '')
                story_description = story.get('description', '')
                current_story = {
                    'key': story_key,
                    'title': story_title,
                    'summary': story_summary,
                    'description': story_description,
                }
                st.session_state.current_story = current_story
                st.session_state.gherkin_output = None
                st.session_state.playwright_output = None
                st.session_state.coverage_output = None
                screenshot_dir = create_screenshot_dir(story_key)
                st.session_state.fetch_screenshot_dir = screenshot_dir
                screenshot_path = capture_page_screenshot(TARGET_APP, screenshot_dir, f'fetch_story_{story_key}')
                save_current_story(current_story)
                append_history_entry(
                    story_key,
                    'fetch_story',
                    f'Fetched Jira story: {story_title or story_key}',
                    jira_url=jira_base_url,
                )
                st.success('Jira story fetched successfully.')
                if screenshot_path:
                    st.success('Screenshot captured successfully.')
                else:
                    st.warning('Screenshot capture failed for story fetch.')
        except Exception as exc:
            st.error(f'Unable to fetch Jira story: {exc}')

    if st.session_state.current_story:
        story_key = st.session_state.current_story.get('key', '')
        story_title = st.session_state.current_story.get('title', '')
        story_summary = st.session_state.current_story.get('summary', '')
        story_description = st.session_state.current_story.get('description', '')
    else:
        story_key = ''
        story_title = ''
        story_summary = ''
        story_description = ''

    if st.session_state.current_story:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📌 Jira Story Data</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Current Jira story loaded and ready for generation.</div>', unsafe_allow_html=True)
        story_table = [
            {
                'Story ID': story_key,
                'Story Title': story_title,
                'Description': story_description,
            }
        ]
        st.table(story_table)
        st.markdown('</div>', unsafe_allow_html=True)

    # Section 3: Generate Outputs
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🚀 Generate Outputs</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Create BDD testcases, Playwright scripts, and coverage gap analysis from the fetched Jira story.</div>', unsafe_allow_html=True)

    btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 1], gap='large')
    with btn_col1:
        if st.button('Generate testcases using Gherkin'):
            if not st.session_state.current_story:
                st.error('Please fetch a Jira story first.')
            else:
                gherkin_agent = GherkinAgent()
                screenshot_dir = create_screenshot_dir(story_key)
                st.session_state.gherkin_screenshot_dir = screenshot_dir
                st.session_state.gherkin_output = gherkin_agent.generate_bdd(story_title, story_summary, story_description)
                screenshot_path = capture_page_screenshot(TARGET_APP, screenshot_dir, f'gherkin_{story_key}')
                append_history_entry(
                    story_key,
                    'gherkin',
                    st.session_state.gherkin_output,
                    jira_url=jira_base_url,
                )
                st.success('Gherkin testcases generated.')
                if screenshot_path:
                    st.success('Screenshot captured successfully.')
                else:
                    st.warning('Screenshot capture failed for Gherkin generation.')
    with btn_col2:
        if st.button('Generate Playwright Python testscript'):
            if not st.session_state.current_story:
                st.error('Please fetch a Jira story first.')
            else:
                playwright_agent = PlaywrightAgent()
                screenshot_dir = create_screenshot_dir(story_key)
                st.session_state.playwright_screenshot_dir = screenshot_dir
                st.session_state.playwright_output = playwright_agent.generate_script(
                    story_title,
                    story_summary,
                    story_description,
                    screenshot_dir=screenshot_dir,
                )
                screenshot_path = capture_page_screenshot(TARGET_APP, screenshot_dir, f'playwright_{story_key}')
                append_history_entry(
                    story_key,
                    'playwright',
                    st.session_state.playwright_output,
                    jira_url=jira_base_url,
                )
                st.success('Playwright script generated.')
                if screenshot_path:
                    st.success('Screenshot captured successfully.')
                else:
                    st.warning('Screenshot capture failed for Playwright generation.')
    with btn_col3:
        if st.button('Generate coverage gaps'):
            if not st.session_state.current_story:
                st.error('Please fetch a Jira story first.')
            else:
                coverage_agent = CoverageAgent()
                screenshot_dir = create_screenshot_dir(story_key)
                st.session_state.coverage_screenshot_dir = screenshot_dir
                st.session_state.coverage_output = coverage_agent.analyze_gaps(story_summary, story_description)
                screenshot_path = capture_page_screenshot(TARGET_APP, screenshot_dir, f'coverage_{story_key}')
                append_history_entry(
                    story_key,
                    'coverage',
                    st.session_state.coverage_output,
                    jira_url=jira_base_url,
                )
                st.success('Coverage gaps generated.')
                if screenshot_path:
                    st.success('Screenshot captured successfully.')
                else:
                    st.warning('Screenshot capture failed for coverage generation.')

    if st.session_state.current_story:
        if st.button('🚀 Run Full Pipeline'):
            try:
                if not story_key:
                    st.error('Please fetch a Jira story first.')
                else:
                    os.environ['JIRA_BASE_URL'] = jira_base_url
                    os.environ['JIRA_USER_EMAIL'] = jira_user_email
                    result = run_pipeline(story_key)
                    st.session_state.pipeline_result = result
                    st.session_state.gherkin_output = result['gherkin']
                    st.session_state.playwright_output = result['playwright']
                    st.session_state.coverage_output = result['coverage']

                    memory = MemoryAgent(MEMORY_FILE)
                    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    memory.save_memory({
                        'story_key': story_key,
                        'action_type': 'pipeline',
                        'jira': result['jira'],
                        'gherkin': result['gherkin'],
                        'playwright': result['playwright'],
                        'coverage': result['coverage'],
                        'timestamp': timestamp,
                    })
                    append_history_entry(
                        story_key,
                        'pipeline',
                        'Full pipeline executed and outputs saved.',
                        jira_url=jira_base_url,
                    )
                    st.success('Full pipeline executed successfully.')
            except Exception as exc:
                st.error(f'Unable to run full pipeline: {exc}')

    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.pipeline_result:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">⚙️ Full Pipeline Result</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Pipeline-generated outputs from Jira data, Gherkin, Playwright, and coverage analysis.</div>', unsafe_allow_html=True)
        st.subheader('Gherkin')
        st.code(st.session_state.pipeline_result.get('gherkin', ''), language='text')
        st.subheader('Playwright Script')
        st.code(st.session_state.pipeline_result.get('playwright', ''), language='python')
        st.subheader('Coverage Report')
        st.code(st.session_state.pipeline_result.get('coverage', ''), language='text')
        st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.current_story:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📊 Generated Outputs</div>', unsafe_allow_html=True)
        tab_gherkin, tab_playwright, tab_coverage = st.tabs(['Gherkin BDD', 'Playwright Script', 'Coverage Gap Analysis'])

        with tab_gherkin:
            st.markdown('### 🧾 Generated Gherkin BDD Testcases')
            if st.session_state.gherkin_output:
                st.text_area('Gherkin scenarios', st.session_state.gherkin_output, height=260)
                build_download_button('Download BDD testcases', st.session_state.gherkin_output, 'parabank_testcases.feature')
            else:
                st.info('Generate Gherkin testcases to view them here.')

        with tab_playwright:
            st.markdown('### 🧪 Generated Playwright Python Test Script')
            if st.session_state.playwright_output:
                st.text_area('Playwright script', st.session_state.playwright_output, height=260)
                build_download_button('Download Playwright script', st.session_state.playwright_output, 'test_parabank_playwright.py')
            else:
                st.info('Generate a Playwright script to view it here.')

        with tab_coverage:
            st.markdown('### 📊 Coverage Gap Analysis')
            if st.session_state.coverage_output:
                st.text_area('Coverage gaps', st.session_state.coverage_output, height=260)
                build_download_button('Download coverage analysis', st.session_state.coverage_output, 'coverage_gaps.txt')
            else:
                st.info('Generate coverage gaps to view them here.')

        st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.get('show_history'):
        history_data = get_history()
        filter_type = st.selectbox('Filter by Type', ['All', 'fetch_story', 'gherkin', 'playwright', 'coverage'])
        if filter_type != 'All':
            history_data = [m for m in history_data if m.get('action_type') == filter_type]
        history_data = list(reversed(history_data))

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📜 History</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Review your Jira story fetches and generated outputs in a timestamped timeline.</div>', unsafe_allow_html=True)

        if not history_data:
            st.info('No history entries available yet.')
        else:
            for index, item in enumerate(history_data):
                with st.container():
                    st.markdown('<div class="section-card">', unsafe_allow_html=True)
                    if index == 0:
                        st.markdown('<div style="font-weight:700; color:#1c3b72; margin-bottom:0.5rem;">Latest entry</div>', unsafe_allow_html=True)
                    st.markdown(f'### 🧾 Story: {item.get("story_key", "Unknown")}', unsafe_allow_html=True)
                    st.markdown(
                        f'**⏱ Time:** {item.get("timestamp", "-")}  \n**🔹 Type:** {item.get("action_type", "-")}',
                        unsafe_allow_html=True,
                    )
                    if item.get('jira_url'):
                        st.markdown(f'**🔗 Jira URL:** [{item.get("jira_url")}]({item.get("jira_url")})', unsafe_allow_html=True)
                    with st.expander('View Details'):
                        st.code(item.get('content', ''))
                    st.markdown('---')
                    st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == '__main__':
    main()
