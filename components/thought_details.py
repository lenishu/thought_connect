import streamlit as st
from datetime import date
from utils.constants import TYPE_COLORS, TYPE_ICONS, THOUGHT_TYPES

def render_thought_details():
    """Render detailed view and editing for the selected thought"""
    
    thought_id = st.session_state.selected_thought_id
    thought = st.session_state.thought_manager.get_thought(thought_id)
    
    if not thought:
        st.error("Thought not found!")
        st.session_state.selected_thought_id = None
        return
    
    # Header with thought info
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        icon = TYPE_ICONS.get(thought.thought_type, "📄")
        st.markdown(f"""
        <h2 style="color: {TYPE_COLORS[thought.thought_type]};">
            {icon} {thought.title}
        </h2>
        """, unsafe_allow_html=True)
    
    with col2:
        if st.button("✏️ Edit", help="Edit this thought"):
            st.session_state[f'edit_mode_{thought_id}'] = True
            st.rerun()
    
    with col3:
        if st.button("🗑️ Delete", help="Delete this thought"):
            st.session_state[f'confirm_delete_{thought_id}'] = True
            st.rerun()
    
    # Check for edit mode
    is_editing = st.session_state.get(f'edit_mode_{thought_id}', False)
    
    if is_editing:
        render_edit_form(thought)
    else:
        render_view_mode(thought)
    
    # Handle delete confirmation
    if st.session_state.get(f'confirm_delete_{thought_id}', False):
        render_delete_confirmation(thought)

def render_view_mode(thought):
    """Render the thought in view mode"""
    
    # Basic information
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📋 Details")
        
        # Type and category
        type_info = next((t for t in THOUGHT_TYPES if t["value"] == thought.thought_type), None)
        if type_info:
            st.write(f"**Type:** {type_info['icon']} {type_info['label']}")
        
        if thought.category:
            st.write(f"**Category:** 📁 {thought.category}")
        
        st.write(f"**Date:** 📅 {thought.date}")
        
        # Description
        if thought.description:
            st.write(f"**Description:**")
            st.write(thought.description)
    
    with col2:
        st.subheader("🔗 Connections")
        
        connected_thoughts = st.session_state.thought_manager.get_connected_thoughts(thought.id)
        
        if connected_thoughts:
            st.write(f"Connected to {len(connected_thoughts)} thought(s):")
            
            for connected in connected_thoughts:
                conn_icon = TYPE_ICONS.get(connected.thought_type, "📄")
                if st.button(
                    f"{conn_icon} {connected.title}",
                    key=f"nav_to_{connected.id}",
                    help=f"Go to {connected.title}"
                ):
                    st.session_state.selected_thought_id = connected.id
                    st.rerun()
        else:
            st.info("No connections yet")
            
        # Add connection interface
        render_connection_manager(thought)
    
    # Tags
    if thought.tags:
        st.subheader("🏷️ Tags")
        tag_html = "".join([
            f'<span style="background: rgba(255, 255, 255, 0.2); padding: 4px 12px; border-radius: 16px; font-size: 12px; margin: 4px; display: inline-block;">{tag}</span>' 
            for tag in thought.tags
        ])
        st.markdown(tag_html, unsafe_allow_html=True)

def render_edit_form(thought):
    """Render the edit form for a thought"""
    
    st.subheader("✏️ Edit Thought")
    
    with st.form(f"edit_form_{thought.id}"):
        # Title
        new_title = st.text_input("Title", value=thought.title)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Type
            type_options = [t["value"] for t in THOUGHT_TYPES]
            type_labels = [f"{t['icon']} {t['label']}" for t in THOUGHT_TYPES]
            current_type_index = type_options.index(thought.thought_type) if thought.thought_type in type_options else 0
            
            new_type = st.selectbox(
                "Type",
                options=type_options,
                format_func=lambda x: type_labels[type_options.index(x)],
                index=current_type_index
            )
        
        with col2:
            # Category
            from utils.constants import DEFAULT_CATEGORIES
            category_options = [""] + DEFAULT_CATEGORIES
            current_category_index = 0
            if thought.category in category_options:
                current_category_index = category_options.index(thought.category)
            
            new_category = st.selectbox("Category", options=category_options, index=current_category_index)
        
        # Date
        new_date = st.date_input("Date", value=thought.date)
        
        # Tags
        new_tags = st.text_input("Tags (comma-separated)", value=", ".join(thought.tags))
        
        # Description
        new_description = st.text_area("Description", value=thought.description, height=100)
        
        # Form buttons
        col_cancel, col_save = st.columns(2)
        
        with col_cancel:
            if st.form_submit_button("❌ Cancel"):
                st.session_state[f'edit_mode_{thought.id}'] = False
                st.rerun()
        
        with col_save:
            if st.form_submit_button("💾 Save Changes", type="primary"):
                # Update the thought
                st.session_state.thought_manager.update_thought(
                    thought.id,
                    title=new_title.strip(),
                    thought_type=new_type,
                    category=new_category,
                    date=new_date,
                    tags=[tag.strip() for tag in new_tags.split(",") if tag.strip()],
                    description=new_description.strip()
                )
                
                st.session_state[f'edit_mode_{thought.id}'] = False
                st.success("✅ Changes saved!")
                st.rerun()

def render_connection_manager(thought):
    """Render interface for managing connections"""
    
    st.write("**Add Connection:**")
    
    # Get all other thoughts
    all_thoughts = st.session_state.thought_manager.get_all_thoughts()
    other_thoughts = [t for t in all_thoughts if t.id != thought.id]
    
    if not other_thoughts:
        st.info("No other thoughts to connect to")
        return
    
    # Filter out already connected thoughts
    unconnected_thoughts = [t for t in other_thoughts if t.id not in thought.connections]
    
    if not unconnected_thoughts:
        st.info("Already connected to all available thoughts")
        return
    
    # Selection interface
    thought_options = {f"{TYPE_ICONS.get(t.thought_type, '📄')} {t.title}": t.id for t in unconnected_thoughts}
    
    selected_thought_name = st.selectbox(
        "Select thought to connect:",
        options=list(thought_options.keys()),
        key=f"connect_select_{thought.id}"
    )
    
    if st.button("🔗 Add Connection", key=f"add_conn_{thought.id}"):
        if selected_thought_name:
            target_id = thought_options[selected_thought_name]
            st.session_state.thought_manager.add_connection(thought.id, target_id)
            st.success(f"✅ Connected to {selected_thought_name}")
            st.rerun()

def render_delete_confirmation(thought):
    """Render delete confirmation dialog"""
    
    st.error("⚠️ Delete Confirmation")
    st.write(f"Are you sure you want to delete **{thought.title}**?")
    st.write("This action cannot be undone and will remove all connections to this thought.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("❌ Cancel", key=f"cancel_delete_{thought.id}"):
            st.session_state[f'confirm_delete_{thought.id}'] = False
            st.rerun()
    
    with col2:
        if st.button("🗑️ Confirm Delete", key=f"confirm_delete_btn_{thought.id}", type="primary"):
            st.session_state.thought_manager.delete_thought(thought.id)
            st.session_state.selected_thought_id = None
            st.session_state[f'confirm_delete_{thought.id}'] = False
            st.success(f"✅ Deleted '{thought.title}'")
            st.rerun()