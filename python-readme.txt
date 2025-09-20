# 🧠 ThoughtNet - Connected Ideas (Python/Streamlit)

A powerful, multiplatform thought management application built with Python and Streamlit. Create, organize, and visualize networks of connected thoughts, tasks, people, and ideas.

## ✨ Features

- 🧠 **Multiple Content Types**: Thoughts, Tasks, People, Notes, Ideas
- 🔗 **Interactive Network Visualization**: Visual connections using NetworkX and Plotly
- 📊 **Rich Metadata**: Categories, tags, dates, descriptions
- 🔍 **Advanced Search & Filtering**: Find content quickly
- 📱 **Multiplatform**: Runs on any device with a web browser
- 💾 **Data Export/Import**: JSON-based data persistence
- 🎨 **Modern UI**: Clean, intuitive interface

## 📁 Project Structure

```
thoughtnet/
├── models/
│   ├── __init__.py
│   └── thought.py              # Data models for thoughts and manager
├── components/
│   ├── __init__.py
│   ├── sidebar.py              # Search, filter, and thought list
│   ├── network_view.py         # Interactive network visualization
│   ├── add_thought_form.py     # Form for creating new thoughts
│   └── thought_details.py      # Detailed view and editing
├── utils/
│   ├── __init__.py
│   └── constants.py            # App constants and configuration
├── static/
│   └── styles.css              # CSS styling (separate from Python)
├── app.py                      # Main Streamlit application
├── run.py                      # Simple script to start the app
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation & Setup

1. **Create Project Directory**
   ```bash
   mkdir thoughtnet
   cd thoughtnet
   ```

2. **Copy all the files** from the artifacts above into your project directory following the structure shown.

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   python run.py
   ```
   
   Or alternatively:
   ```bash
   streamlit run app.py
   ```

5. **Open in Browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, visit the URL manually

## 🔧 PyCharm Setup

### Opening the Project

1. **Open PyCharm**
2. **File → Open** → Select your `thoughtnet` folder
3. PyCharm will recognize it as a Python project

### Configuring Python Interpreter

1. **File → Settings** (or PyCharm → Preferences on Mac)
2. **Project → Python Interpreter**
3. Click the gear icon → **Add**
4. Choose **Existing Environment** or create a **Virtual Environment**
5. Click **OK**

### Installing Dependencies in PyCharm

1. Open the **Terminal** in PyCharm (bottom panel)
2. Run: `pip install -r requirements.txt`

### Creating Run Configuration

1. **Run → Edit Configurations**
2. Click **+** → **Python**
3. Set:
   - **Name**: "ThoughtNet"
   - **Script path**: Point to your `run.py` file
   - **Working directory**: Your project root
4. Click **OK**

Now you can run the app by clicking the green play button!

### Alternative Run Configuration (Direct Streamlit)

1. **Run → Edit Configurations**
2. Click **+** → **Python**
3. Set:
   - **Name**: "ThoughtNet (Streamlit)"
   - **Module name**: `streamlit`
   - **Parameters**: `run app.py`
   - **Working directory**: Your project root
4. Click **OK**

## 📖 How to Use

### Adding Thoughts

1. Click **"➕ Add Thought"** button
2. Fill in the form:
   - **Title**: Descriptive name
   - **Type**: Thought, Task, Person, Note, or Idea
   - **Category**: Organize by topic
   - **Tags**: Add searchable keywords
   - **Date**: Relevant date
   - **Description**: Additional details
3. Click **"✅ Add Thought"**

### Creating Connections

1. Select a thought from the sidebar or network
2. In the details panel, use **"Add Connection"**
3. Choose another thought to connect to
4. View connections in the network visualization

### Network Visualization

- **Click nodes** to select and view details
- **Hover** for quick information
- **Use controls** to randomize layout or center selected nodes
- **Different colors** represent different thought types

### Search and Filtering

- **Search bar**: Find thoughts by title, tags, or description
- **Type filter**: Show only specific types of thoughts
- **Results** update in real-time

## 🛠️ Customization

### Adding New Thought Types

Edit `utils/constants.py`:

```python
THOUGHT_TYPES = [
    {"value": "custom_type", "label": "Custom Type", "icon": "🆕"},
    # ... existing types
]

TYPE_COLORS = {
    "custom_type": "#FF6B6B",  # Your color
    # ... existing colors
}

TYPE_ICONS = {
    "custom_type": "🆕",  # Your icon
    # ... existing icons
}
```

### Modifying the UI

- **Main app**: Edit `app.py`
- **Sidebar**: Modify `components/sidebar.py`
- **Network view**: Customize `components/network_view.py`
- **Styling**: Add custom CSS in `app.py` markdown sections

### Data Persistence

Currently uses in-memory storage. To add persistence:

1. **File-based**: Modify `ThoughtManager` to save/load JSON files
2. **Database**: Add SQLite or PostgreSQL integration
3. **Cloud**: Integrate with cloud storage APIs

## 📋 Dependencies

- **streamlit**: Web app framework
- **plotly**: Interactive visualizations
- **networkx**: Network graph algorithms
- **pandas**: Data manipulation
- **python-dateutil**: Date parsing utilities

## 🎯 Advanced Features

### Network Analysis

The app calculates:
- **Network density**: How connected your thoughts are
- **Most connected nodes**: Your central ideas
- **Clustering**: Related thought groups

### Export/Import

- **Export**: Download your data as JSON
- **Import**: Load previously exported data
- **Backup**: Regular exports recommended

### Layout Algorithms

- **Spring layout**: Automatic positioning based on connections
- **Random**: Randomize positions
- **Center selected**: Focus on specific thoughts

## 🔍 Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are installed
2. **Port conflicts**: Change port in run configuration
3. **Browser doesn't open**: Manually visit `http://localhost:8501`

### Performance Tips

- **Large networks**: Use filtering to focus on subsets
- **Memory usage**: Export and clear old data periodically
- **Visualization**: Limit visible nodes for better performance

## 🚀 Deployment

### Local Network Access

```bash
streamlit run app.py --server.address 0.0.0.0
```

### Cloud Deployment

- **Streamlit Cloud**: Push to GitHub and deploy via Streamlit Cloud
- **Heroku**: Add `Procfile` with `web: streamlit run app.py`
- **Docker**: Create container for consistent deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

MIT License - feel free to use and modify as needed.

## 🆘 Support

- Check PyCharm console for error messages
- Ensure all files are in the correct directory structure
- Verify Python version compatibility
- Check that all dependencies are installed

---

**Enjoy building your thought networks! 🧠✨**