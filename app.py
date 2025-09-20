import streamlit as st
import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import components
try:
    from models.thought import ThoughtManager
    from components.sidebar import render_sidebar
    from components.network_view import render_network_view
    from components.add_thought_form import render_add_thought_form
    from components.thought_details import render_thought_details
except ImportError as e:
    st.error(f"Import error: {e}")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="ThoughtNet",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load CSS
def load_css():
    css_file = project_root / "static" / "styles.css"
    if css_file.exists():
        with open(css_file) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    else:
        # Enhanced fallback CSS for better layout
        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        }

        /* Header */
        .main-header {
            background: white;
            padding: 1rem 2rem;
            border-bottom: 1px solid #e2e8f0;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
            margin-bottom: 1rem;
            border-radius: 8px;
        }

        .app-title {
            color: #0f172a;
            font-size: 1.8rem;
            font-weight: 600;
            margin: 0;
            text-align: center;
        }

        /* Content areas */
        .content-section {
            background: white;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
            border: 1px solid #e2e8f0;
        }

        .network-container {
            background: white;
            border-radius: 12px;
            padding: 1rem;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            border: 1px solid #e2e8f0;
        }

        .details-panel {
            background: white;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
            border: 1px solid #e2e8f0;
            height: fit-content;
            position: sticky;
            top: 1rem;
        }

        /* Thought cards */
        .thought-card {
            background: white;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 12px;
            margin: 8px 0;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
            transition: all 0.2s ease;
        }

        .thought-card:hover {
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            border-color: #cbd5e1;
            transform: translateY(-1px);
        }

        .thought-card-selected {
            background: #f1f5f9;
            border-color: #3b82f6;
            box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
        }

        .thought-title {
            font-weight: 600;
            font-size: 14px;
            color: #0f172a;
            margin-bottom: 4px;
            line-height: 1.3;
        }

        .thought-meta {
            font-size: 11px;
            color: #64748b;
        }

        /* Section headers */
        .section-header {
            color: #374151;
            font-size: 16px;
            font-weight: 600;
            margin: 1rem 0 0.5rem 0;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #e2e8f0;
        }

        .stats-text {
            color: #6b7280;
            font-size: 13px;
            font-weight: 500;
        }

        /* View buttons */
        .view-buttons {
            display: flex;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }

        /* Empty state */
        .empty-state {
            text-align: center;
            padding: 3rem;
            color: #64748b;
            background: white;
            border-radius: 12px;
            border: 2px dashed #e2e8f0;
            margin: 2rem 0;
        }

        /* Sidebar improvements */
        .sidebar .stSelectbox > div > div {
            background: white;
            border-radius: 6px;
        }

        .sidebar .stTextInput > div > div > input {
            background: white;
            border-radius: 6px;
        }

        /* Button improvements */
        .stButton > button {
            border-radius: 6px;
            font-weight: 500;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        </style>
        """, unsafe_allow_html=True)


# Initialize session state
def initialize_session_state():
    if 'thought_manager' not in st.session_state:
        st.session_state.thought_manager = ThoughtManager()

    if 'selected_thought_id' not in st.session_state:
        st.session_state.selected_thought_id = None

    if 'show_add_form' not in st.session_state:
        st.session_state.show_add_form = False

    if 'search_term' not in st.session_state:
        st.session_state.search_term = ""

    if 'filter_type' not in st.session_state:
        st.session_state.filter_type = "all"

    if 'current_view' not in st.session_state:
        st.session_state.current_view = "network"


def render_header():
    """Render the main header"""
    st.markdown("""
    <div class="main-header">
        <h1 class="app-title">🧠 ThoughtNet - 3D Knowledge Network</h1>
    </div>
    """, unsafe_allow_html=True)


def render_view_selector():
    """Render view selection buttons in sidebar"""
    st.markdown('<h3 class="section-header">Views</h3>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🌐 Network",
                     use_container_width=True,
                     type="primary" if st.session_state.current_view == "network" else "secondary"):
            st.session_state.current_view = "network"
            st.session_state.show_add_form = False
            st.rerun()

    with col2:
        if st.button("➕ Add",
                     use_container_width=True,
                     type="primary" if st.session_state.current_view == "add" else "secondary"):
            st.session_state.current_view = "add"
            st.session_state.show_add_form = True
            st.rerun()


def render_empty_details_panel():
    """Render empty state for details panel"""
    st.markdown("""
    <div class="empty-state">
        <h3>💡 Select a Thought</h3>
        <p>Click on a node in the 3D network or select from the sidebar to view details.</p>
        <p style="font-size: 12px; margin-top: 1rem; opacity: 0.7;">
            🎮 Network Controls:<br>
            • Mouse: Rotate camera<br>
            • Scroll: Zoom in/out<br>
            • Click: Select node
        </p>
    </div>
    """, unsafe_allow_html=True)


def main():
    """Main application function with organized layout"""

    # Load CSS and initialize
    load_css()
    initialize_session_state()

    # Header
    render_header()

    # Main layout: Sidebar + Content
    with st.sidebar:
        # Sidebar content in organized sections
        render_sidebar()

        st.markdown("---")

        # View selector
        render_view_selector()

    # Main content area with proper column layout
    if st.session_state.show_add_form or st.session_state.current_view == "add":
        # Add form view - single column for form
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        render_add_thought_form()
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        # Network view - two columns
        main_col, details_col = st.columns([2.5, 1], gap="large")

        with main_col:
            # Network visualization
            st.markdown('<div class="network-container">', unsafe_allow_html=True)
            render_network_view()
            st.markdown('</div>', unsafe_allow_html=True)

        with details_col:
            # Details panel
            st.markdown('<div class="details-panel">', unsafe_allow_html=True)
            if st.session_state.selected_thought_id:
                render_thought_details()
            else:
                render_empty_details_panel()
            st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()