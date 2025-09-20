import streamlit as st
from utils.constants import THOUGHT_TYPES, TYPE_COLORS, TYPE_ICONS


def render_sidebar():
    """Render the organized sidebar with search, filters, and thought list"""

    # Search & Filter Section
    render_search_section()

    # Quick Stats
    render_stats_section()

    # Thoughts List
    render_thoughts_section()

    # Quick Actions (if no thoughts exist)
    thoughts = st.session_state.thought_manager.get_all_thoughts()
    if len(thoughts) == 0:
        render_quick_start_section()


def render_search_section():
    """Render search and filter controls"""

    st.markdown('<h3 class="section-header">🔍 Search & Filter</h3>', unsafe_allow_html=True)

    # Search input
    search_term = st.text_input(
        "Search thoughts",
        value=st.session_state.search_term,
        placeholder="Search by title, tags, description...",
        key="search_input",
        label_visibility="collapsed"
    )
    st.session_state.search_term = search_term

    # Type filter with better styling
    filter_options = ["all"] + [t["value"] for t in THOUGHT_TYPES]
    filter_labels = ["All Types"] + [f"{t['icon']} {t['label']}" for t in THOUGHT_TYPES]

    selected_filter = st.selectbox(
        "Filter by type",
        options=filter_options,
        format_func=lambda x: filter_labels[filter_options.index(x)],
        index=filter_options.index(st.session_state.filter_type),
        label_visibility="collapsed"
    )
    st.session_state.filter_type = selected_filter


def render_stats_section():
    """Render quick statistics"""

    st.markdown('<h3 class="section-header">📊 Network Stats</h3>', unsafe_allow_html=True)

    stats = st.session_state.thought_manager.get_statistics()

    # Display stats in organized layout
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Thoughts",
            value=stats['total_thoughts'],
            help="Total number of thoughts in your network"
        )

    with col2:
        st.metric(
            label="Connections",
            value=stats['total_connections'],
            help="Total connections between thoughts"
        )

    # Additional stats if we have thoughts
    if stats['total_thoughts'] > 0:
        col3, col4 = st.columns(2)

        with col3:
            st.metric(
                label="Recent",
                value=stats.get('recent_thoughts', 0),
                help="Thoughts added in last 7 days"
            )

        with col4:
            # Network density
            max_possible = stats['total_thoughts'] * (stats['total_thoughts'] - 1) // 2
            density = stats['total_connections'] / max_possible if max_possible > 0 else 0
            st.metric(
                label="Density",
                value=f"{density:.1%}",
                help="How connected your network is"
            )


def render_thoughts_section():
    """Render the organized thoughts list"""

    st.markdown('<h3 class="section-header">💭 Your Thoughts</h3>', unsafe_allow_html=True)

    # Get filtered thoughts
    if st.session_state.search_term or st.session_state.filter_type != "all":
        filtered_thoughts = st.session_state.thought_manager.search_thoughts(
            st.session_state.search_term,
            st.session_state.filter_type
        )
    else:
        filtered_thoughts = st.session_state.thought_manager.get_all_thoughts()

    # Sort thoughts by weight (most important first)
    if filtered_thoughts:
        filtered_thoughts.sort(
            key=lambda t: t.calculate_weight(st.session_state.thought_manager.thoughts),
            reverse=True
        )

    # Display thoughts or empty state
    if filtered_thoughts:
        # Show count
        st.caption(f"Showing {len(filtered_thoughts)} thought(s)")

        # Render thought cards
        for thought in filtered_thoughts:
            render_thought_card(thought)
    else:
        if st.session_state.search_term or st.session_state.filter_type != "all":
            st.markdown("""
            <div style="text-align: center; padding: 1rem; color: #64748b; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;">
                <p>🔍 No thoughts match your search</p>
                <p style="font-size: 12px;">Try different keywords or clear filters</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="text-align: center; padding: 1rem; color: #64748b; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;">
                <p>🌱 No thoughts yet</p>
                <p style="font-size: 12px;">Start building your knowledge network</p>
            </div>
            """, unsafe_allow_html=True)


def render_thought_card(thought):
    """Render an individual thought card with enhanced styling"""

    # Determine if this thought is selected
    is_selected = st.session_state.selected_thought_id == thought.id

    # Calculate visual properties
    weight = thought.calculate_weight(st.session_state.thought_manager.thoughts)

    # Create card with dynamic styling
    card_class = "thought-card-selected" if is_selected else "thought-card"

    # Get type icon and color
    icon = TYPE_ICONS.get(thought.thought_type, "📄")
    color = TYPE_COLORS.get(thought.thought_type, "#6b7280")

    with st.container():
        st.markdown(f"""
        <div class="{card_class}" style="border-left: 3px solid {color};">
            <div class="thought-title">
                {icon} {thought.title}
            </div>
            <div class="thought-meta">
                {thought.category if thought.category else 'No category'} • 
                {len(getattr(thought, 'connections', []))} connections • 
                Weight: {weight:.1f}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Select button with better styling
        if st.button(
                "👁️ View Details",
                key=f"select_{thought.id}",
                help=f"View details for {thought.title}",
                use_container_width=True
        ):
            st.session_state.selected_thought_id = thought.id
            st.session_state.current_view = "network"  # Switch to network view
            st.rerun()


def render_quick_start_section():
    """Render quick start section when no thoughts exist"""

    st.markdown("---")
    st.markdown('<h3 class="section-header">🚀 Quick Start</h3>', unsafe_allow_html=True)

    # Sample data button
    if st.button("🎲 Create Sample Network", use_container_width=True, type="primary"):
        count = create_sample_data()
        st.success(f"Created {count} sample thoughts!")
        st.rerun()

    st.caption("Create sample data to explore the 3D network features")

    # Or add manually
    st.markdown("**Or start fresh:**")
    if st.button("✏️ Add Your First Thought", use_container_width=True):
        st.session_state.current_view = "add"
        st.session_state.show_add_form = True
        st.rerun()


def create_sample_data():
    """Create sample thoughts for demonstration"""
    from models.thought import Thought

    sample_thoughts = [
        ("Machine Learning Basics", "idea", "AI", ["python", "neural", "data", "learning"]),
        ("React Component Design", "task", "Web Dev", ["javascript", "frontend", "ui", "react"]),
        ("Weekly Team Meeting", "person", "Work", ["collaboration", "planning", "weekly", "team"]),
        ("Project Deadline March", "task", "Work", ["urgent", "milestone", "delivery", "deadline"]),
        ("Python Tutorial Notes", "note", "Education", ["programming", "tutorial", "practice", "python"]),
        ("Database Architecture", "idea", "Tech", ["database", "architecture", "design", "scalability"]),
        ("Client Presentation", "task", "Work", ["presentation", "client", "slides", "important"]),
        ("Personal Growth Plan", "note", "Personal", ["goals", "growth", "self-improvement", "planning"]),
        ("Bug Fix: Login Issue", "task", "Tech", ["bug", "urgent", "login", "authentication"]),
        ("Team Building Event", "idea", "Personal", ["team", "social", "bonding", "culture"]),
        ("API Development", "task", "Tech", ["api", "backend", "development", "rest"]),
        ("Learning React Hooks", "note", "Education", ["react", "frontend", "learning", "javascript"])
    ]

    for title, t_type, category, tags in sample_thoughts:
        thought = Thought(
            title=title,
            thought_type=t_type,
            category=category,
            tags=tags,
            description=f"Sample {t_type} about {title.lower()}",
            manual_weight=1.0 + (len(tags) * 0.15)
        )
        st.session_state.thought_manager.add_thought(thought)

    return len(sample_thoughts)