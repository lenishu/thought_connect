# ThoughtNet Constants and Configuration

# Thought types with their display properties
THOUGHT_TYPES = [
    {"value": "thought", "label": "Thought", "icon": "💭"},
    {"value": "task", "label": "Task", "icon": "✅"},
    {"value": "person", "label": "Person", "icon": "👤"},
    {"value": "note", "label": "Note", "icon": "📝"},
    {"value": "idea", "label": "Idea", "icon": "💡"},
]

# Color scheme for different thought types
TYPE_COLORS = {
    "thought": "#3b82f6",  # Blue
    "task": "#10b981",     # Green
    "person": "#f59e0b",   # Amber
    "note": "#8b5cf6",     # Purple
    "idea": "#ef4444",     # Red
}

# Icons for thought types
TYPE_ICONS = {
    "thought": "💭",
    "task": "✅",
    "person": "👤",
    "note": "📝",
    "idea": "💡",
}

# Default categories for organization
DEFAULT_CATEGORIES = [
    "Work",
    "Personal",
    "Learning",
    "Projects",
    "Health",
    "Finance",
    "Relationships",
    "Goals",
    "Travel",
    "Hobbies"
]

# Common tags for suggestions
COMMON_TAGS = [
    "urgent", "important", "creative", "research", "meeting",
    "deadline", "follow-up", "idea", "question", "decision",
    "planning", "review", "draft", "final", "pending",
    "blocked", "in-progress", "completed", "cancelled", "reference"
]

# Network layout configuration
NETWORK_LAYOUT = {
    "spring_k": 1.0,           # Spring layout parameter
    "spring_iterations": 50,    # Number of layout iterations
    "default_distance": 100,    # Default node distance
    "edge_opacity": 0.6,        # Edge transparency
    "node_size_min": 10,        # Minimum node size
    "node_size_max": 30,        # Maximum node size
}

# Weight calculation parameters
WEIGHT_CONFIG = {
    "manual_weight_factor": 0.4,      # 40% manual weight
    "recency_weight_factor": 0.25,    # 25% recency
    "access_weight_factor": 0.15,     # 15% last access
    "connection_weight_factor": 0.20, # 20% connections
    "min_weight": 0.1,                # Minimum weight
    "max_weight": 3.0,                # Maximum weight
}

# App configuration
APP_CONFIG = {
    "max_search_results": 50,
    "auto_save_interval": 300,  # 5 minutes
    "default_similarity_threshold": 0.3,
    "max_auto_connections": 5,
    "session_timeout": 3600,  # 1 hour
}

# Visual theme colors
THEME_COLORS = {
    "primary": "#3b82f6",
    "secondary": "#64748b",
    "success": "#10b981",
    "warning": "#f59e0b",
    "error": "#ef4444",
    "background": "#f8fafc",
    "surface": "#ffffff",
    "text_primary": "#0f172a",
    "text_secondary": "#64748b",
    "border": "#e2e8f0"
}

# File extensions supported for import/export
SUPPORTED_FILE_TYPES = {
    "excel": [".xlsx", ".xls"],
    "csv": [".csv"],
    "json": [".json"],
    "text": [".txt", ".md"]
}