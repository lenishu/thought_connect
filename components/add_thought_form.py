import streamlit as st
from datetime import date
from models.thought import Thought
from utils.constants import THOUGHT_TYPES, DEFAULT_CATEGORIES, COMMON_TAGS


def render_add_thought_form():
    """Render the enhanced form for adding a new thought with weight system"""

    st.header("➕ Add New Thought")

    with st.form("add_thought_form", clear_on_submit=True):
        # Basic Information
        st.subheader("📝 Basic Information")

        col1, col2 = st.columns([2, 1])

        with col1:
            title = st.text_input(
                "Title*",
                placeholder="Enter a descriptive title...",
                help="Give your thought a clear, descriptive title"
            )

        with col2:
            type_options = [t["value"] for t in THOUGHT_TYPES]
            type_labels = [f"{t['icon']} {t['label']}" for t in THOUGHT_TYPES]

            selected_type = st.selectbox(
                "Type*",
                options=type_options,
                format_func=lambda x: type_labels[type_options.index(x)],
                help="What type of content is this?"
            )

        # Categories and Classification
        st.subheader("📁 Classification")

        col3, col4 = st.columns(2)

        with col3:
            category = st.selectbox(
                "Category",
                options=[""] + DEFAULT_CATEGORIES + ["Other"],
                help="Primary category for organization"
            )

            if category == "Other":
                category = st.text_input("Custom Category", placeholder="Enter custom category...")

        with col4:
            thought_date = st.date_input(
                "Date",
                value=date.today(),
                help="When is this relevant or when did you think of it?"
            )

        # Subcategories
        subcategories = st.text_input(
            "Subcategories (comma-separated)",
            placeholder="sub1, sub2, sub3...",
            help="Additional subcategories for finer classification"
        )

        # Tags
        st.subheader("🏷️ Tags")
        st.write("**Suggested tags:** " + ", ".join(COMMON_TAGS[:10]))

        all_tags = st.text_input(
            "Tags (comma-separated)",
            placeholder="Enter tags like: creative, urgent, work, personal...",
            help="Add tags separated by commas for better searchability and auto-connections"
        )

        # Weight Configuration
        st.subheader("⚖️ Weight Configuration")

        col5, col6 = st.columns(2)

        with col5:
            manual_weight = st.slider(
                "Manual Weight",
                min_value=0.1,
                max_value=3.0,
                value=1.0,
                step=0.1,
                help="Higher weight = more important. Affects size, brightness, and position in network"
            )

        with col6:
            st.markdown("**Weight Factors:**")
            st.markdown("""
            - **Manual Weight** (40%): Your setting above
            - **Recency** (25%): Newer thoughts get higher weight
            - **Access** (15%): Recently viewed thoughts stay relevant
            - **Connections** (20%): More connected = higher weight
            """)

        # Description
        st.subheader("📄 Description")
        description = st.text_area(
            "Description",
            placeholder="Add more details, context, or notes...",
            height=100,
            help="Provide additional context or details for similarity matching"
        )

        # Auto-connection settings
        st.subheader("🔗 Auto-Connection Settings")

        auto_connect = st.checkbox(
            "Enable auto-connections",
            value=True,
            help="Automatically connect to similar thoughts based on tags, categories, and content"
        )

        if auto_connect:
            st.info(
                "💡 This thought will be automatically connected to similar thoughts based on shared tags, categories, and content similarity.")

        # Form submit buttons
        col_cancel, col_submit = st.columns([1, 1])

        with col_cancel:
            cancel_clicked = st.form_submit_button("❌ Cancel", type="secondary")

        with col_submit:
            submit_clicked = st.form_submit_button("✅ Add Thought", type="primary")

        # Handle form submission
        if cancel_clicked:
            st.session_state.show_add_form = False
            st.rerun()

        if submit_clicked:
            if not title.strip():
                st.error("⚠️ Title is required!")
                return

            # Process tags and subcategories
            tag_list = []
            if all_tags.strip():
                tag_list = [tag.strip() for tag in all_tags.split(",") if tag.strip()]

            subcat_list = []
            if subcategories.strip():
                subcat_list = [sub.strip() for sub in subcategories.split(",") if sub.strip()]

            # Create new thought
            new_thought = Thought(
                title=title.strip(),
                thought_type=selected_type,
                category=category if category != "Other" else "",
                subcategories=subcat_list,
                tags=tag_list,
                description=description.strip(),
                date=thought_date,
                manual_weight=manual_weight
            )

            # Add to manager with auto-connection
            thought_id = st.session_state.thought_manager.add_thought(new_thought, auto_connect=auto_connect)

            # Clear form state and show success
            st.session_state.show_add_form = False
            st.session_state.selected_thought_id = thought_id

            connections_made = len(new_thought.connections)
            success_msg = f"✅ Successfully added '{title}'!"
            if auto_connect and connections_made > 0:
                success_msg += f" Auto-connected to {connections_made} similar thoughts."

            st.success(success_msg)
            st.rerun()

    # Show preview and weight calculation
    if st.session_state.get('show_preview', False):
        render_thought_preview()


def render_thought_preview():
    """Render a preview of the thought being created with weight visualization"""

    st.subheader("👀 Preview & Weight Simulation")

    # Create a temporary thought for preview
    preview_thought = Thought(
        title="Preview Thought",
        thought_type="thought",
        category="Preview",
        tags=["preview"],
        description="This is a preview",
        manual_weight=1.0
    )

    # Calculate visual properties
    visual_props = preview_thought.get_visual_properties()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Calculated Weight:** " + f"{visual_props['weight']:.2f}")
        st.markdown("**Visual Size:** " + f"{visual_props['size']}px")
        st.markdown("**Opacity:** " + f"{visual_props['opacity']:.2f}")
        st.markdown("**Brightness:** " + f"{visual_props['brightness']}/255")

    with col2:
        # Visual representation
        size = visual_props['size']
        opacity = visual_props['opacity']

        st.markdown(f"""
        <div style="
            width: {size}px;
            height: {size}px;
            background: rgba(59, 130, 246, {opacity});
            border-radius: 50%;
            margin: 10px auto;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
        ">
            💭
        </div>
        """, unsafe_allow_html=True)