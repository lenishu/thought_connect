import streamlit as st
import streamlit.components.v1 as components
import json
from datetime import datetime, timedelta
from utils.constants import TYPE_COLORS, TYPE_ICONS


def render_network_view():
    """Render true 3D WebGL network visualization"""

    st.markdown('<h3 class="section-header">🌌 True 3D Knowledge Network</h3>', unsafe_allow_html=True)

    thoughts = st.session_state.thought_manager.get_all_thoughts()

    if not thoughts:
        render_empty_network_state()
        return

    # Controls
    render_3d_controls()

    # Create and display true 3D network
    render_true_3d_network(thoughts)

    # Statistics
    render_3d_statistics(thoughts)


def render_empty_network_state():
    """Render empty state with sample data option"""

    st.markdown("""
    <div style="text-align: center; padding: 3rem; color: #64748b;">
        <h3>🌌 Your True 3D Knowledge Universe Awaits</h3>
        <p>Experience your thoughts in immersive 3D space with physics simulation</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🎲 Create Sample 3D Network", type="primary"):
            count = create_sample_data()
            st.success(f"Created {count} sample thoughts for 3D exploration!")
            st.rerun()

    with col2:
        st.info("Click to see true 3D physics simulation with your data")


def create_sample_data():
    """Create sample thoughts for 3D demonstration"""
    from models.thought import Thought

    sample_thoughts = [
        ("Machine Learning", "idea", "AI", ["python", "neural", "data", "learning"]),
        ("React Components", "task", "Web Dev", ["javascript", "frontend", "ui", "react"]),
        ("Team Meeting", "person", "Work", ["collaboration", "planning", "weekly", "team"]),
        ("Project Deadline", "task", "Work", ["urgent", "milestone", "delivery", "deadline"]),
        ("Python Tutorial", "note", "Education", ["programming", "tutorial", "practice", "python"]),
        ("Database Design", "idea", "Tech", ["database", "architecture", "design", "scalability"]),
        ("Client Presentation", "task", "Work", ["presentation", "client", "slides", "important"]),
        ("Personal Goals", "note", "Personal", ["goals", "growth", "self-improvement", "planning"]),
        ("Bug Fix Login", "task", "Tech", ["bug", "urgent", "login", "authentication"]),
        ("Team Building", "idea", "Personal", ["team", "social", "bonding", "culture"]),
        ("API Development", "task", "Tech", ["api", "backend", "development", "rest"]),
        ("Learning React", "note", "Education", ["react", "frontend", "learning", "javascript"])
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


def render_3d_controls():
    """Render 3D physics and visual controls"""

    st.subheader("🎛️ 3D Physics Controls")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        physics_enabled = st.checkbox("Physics Simulation", value=True)
        st.session_state.physics_enabled = physics_enabled

    with col2:
        gravity_strength = st.slider("Gravity", 0.0, 2.0, 0.5, 0.1)
        st.session_state.gravity_strength = gravity_strength

    with col3:
        connection_distance = st.slider("Connection Distance", 50, 300, 150)
        st.session_state.connection_distance = connection_distance

    with col4:
        visual_theme = st.selectbox("Theme", ["Obsidian Dark", "Cosmic Purple", "Neural Blue", "Matrix Green"])
        st.session_state.visual_theme = visual_theme


def render_true_3d_network(thoughts):
    """Render the true 3D WebGL network using Three.js"""

    # Convert thoughts to JSON data for JavaScript
    network_data = prepare_network_data(thoughts)

    # Get theme colors
    theme_colors = get_theme_colors()

    # Create the 3D HTML with embedded Three.js
    html_content = create_3d_html(network_data, theme_colors)

    # Render in Streamlit
    components.html(html_content, height=700, scrolling=False)


def prepare_network_data(thoughts):
    """Convert thoughts to JavaScript-compatible data structure"""

    nodes = []
    edges = []

    # Convert thoughts to nodes
    for thought in thoughts:
        weight = thought.calculate_weight(st.session_state.thought_manager.thoughts)

        node_data = {
            "id": thought.id,
            "title": thought.title,
            "type": thought.thought_type,
            "category": getattr(thought, 'category', ''),
            "tags": getattr(thought, 'tags', []),
            "weight": weight,
            "connections": len(getattr(thought, 'connections', [])),
            "description": getattr(thought, 'description', '')
        }
        nodes.append(node_data)

    # Convert connections to edges
    processed_pairs = set()
    for thought in thoughts:
        for connected_id in getattr(thought, 'connections', []):
            pair = tuple(sorted([thought.id, connected_id]))
            if pair not in processed_pairs and connected_id in [t.id for t in thoughts]:
                connected_thought = next((t for t in thoughts if t.id == connected_id), None)
                if connected_thought:
                    weight1 = thought.calculate_weight(st.session_state.thought_manager.thoughts)
                    weight2 = connected_thought.calculate_weight(st.session_state.thought_manager.thoughts)

                    edge_data = {
                        "source": thought.id,
                        "target": connected_id,
                        "strength": (weight1 + weight2) / 2
                    }
                    edges.append(edge_data)
                    processed_pairs.add(pair)

    return {"nodes": nodes, "edges": edges}


def get_theme_colors():
    """Get theme-specific colors"""

    theme = st.session_state.get("visual_theme", "Obsidian Dark")

    themes = {
        "Obsidian Dark": {
            "background": "#0a0a0a",
            "thought": "#bb86fc",
            "task": "#03dac6",
            "person": "#cf6679",
            "note": "#ff9800",
            "idea": "#4caf50",
            "edge": "#555555"
        },
        "Cosmic Purple": {
            "background": "#0d0520",
            "thought": "#9c27b0",
            "task": "#673ab7",
            "person": "#3f51b5",
            "note": "#2196f3",
            "idea": "#03a9f4",
            "edge": "#6a1b9a"
        },
        "Neural Blue": {
            "background": "#051420",
            "thought": "#2196f3",
            "task": "#03a9f4",
            "person": "#00bcd4",
            "note": "#009688",
            "idea": "#4caf50",
            "edge": "#1565c0"
        },
        "Matrix Green": {
            "background": "#0a1a0a",
            "thought": "#4caf50",
            "task": "#8bc34a",
            "person": "#cddc39",
            "note": "#ffeb3b",
            "idea": "#ffc107",
            "edge": "#2e7d32"
        }
    }

    return themes.get(theme, themes["Obsidian Dark"])


def create_3d_html(network_data, theme_colors):
    """Create the HTML with embedded Three.js 3D network"""

    # Convert Python data to JSON for JavaScript
    nodes_json = json.dumps(network_data["nodes"])
    edges_json = json.dumps(network_data["edges"])
    colors_json = json.dumps(theme_colors)

    # Physics settings from Streamlit controls
    physics_enabled = st.session_state.get("physics_enabled", True)
    gravity_strength = st.session_state.get("gravity_strength", 0.5)
    connection_distance = st.session_state.get("connection_distance", 150)

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ margin: 0; padding: 0; background: {theme_colors['background']}; overflow: hidden; font-family: Arial, sans-serif; }}
            #info {{
                position: absolute; top: 10px; left: 10px; z-index: 100;
                background: rgba(0,0,0,0.8); color: white; padding: 10px;
                border-radius: 5px; font-size: 12px; max-width: 200px;
                display: none;
            }}
            #controls {{
                position: absolute; top: 10px; right: 10px; z-index: 100;
                background: rgba(0,0,0,0.8); color: white; padding: 10px;
                border-radius: 5px; font-size: 11px;
            }}
            button {{
                background: {theme_colors['thought']}; color: black; border: none;
                padding: 5px 8px; margin: 2px; border-radius: 3px; cursor: pointer;
                font-size: 10px;
            }}
        </style>
    </head>
    <body>
        <div id="info"></div>
        <div id="controls">
            <div>🎮 Controls:</div>
            <div>• Mouse: Rotate</div>
            <div>• Scroll: Zoom</div>
            <div>• Click: Select</div>
            <br>
            <button onclick="resetView()">Reset View</button>
            <button onclick="togglePhysics()">Toggle Physics</button>
            <button onclick="randomizeLayout()">Randomize</button>
        </div>

        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <script>
            let scene, camera, renderer;
            let nodes = [], edges = [];
            let nodeObjects = [], edgeObjects = [];
            let selectedNode = null;
            let physicsEnabled = {str(physics_enabled).lower()};

            const networkData = {nodes_json};
            const edgeData = {edges_json};
            const colors = {colors_json};

            // Physics settings
            const gravity = {gravity_strength};
            const connectionDistance = {connection_distance};

            function init() {{
                // Scene setup
                scene = new THREE.Scene();
                scene.background = new THREE.Color(colors.background);

                // Camera
                camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
                camera.position.set(0, 0, 50);

                // Renderer
                renderer = new THREE.WebGLRenderer({{ antialias: true }});
                renderer.setSize(window.innerWidth, window.innerHeight);
                renderer.shadowMap.enabled = true;
                document.body.appendChild(renderer.domElement);

                // Lighting
                const ambientLight = new THREE.AmbientLight(0x404040, 0.4);
                scene.add(ambientLight);

                const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
                directionalLight.position.set(10, 10, 5);
                scene.add(directionalLight);

                // Create network
                createNodes();
                createEdges();

                // Controls
                setupControls();

                // Start animation
                animate();
            }}

            function createNodes() {{
                networkData.forEach((nodeData, index) => {{
                    // Create node object
                    const geometry = new THREE.SphereGeometry(0.5 + nodeData.weight * 0.3, 16, 16);
                    const color = colors[nodeData.type] || colors.thought;
                    const material = new THREE.MeshLambertMaterial({{
                        color: color,
                        emissive: color,
                        emissiveIntensity: 0.2,
                        transparent: true,
                        opacity: 0.9
                    }});

                    const mesh = new THREE.Mesh(geometry, material);

                    // Random initial position
                    mesh.position.set(
                        (Math.random() - 0.5) * 60,
                        (Math.random() - 0.5) * 60,
                        (Math.random() - 0.5) * 60
                    );

                    // Add glow effect
                    const glowGeometry = new THREE.SphereGeometry(0.8 + nodeData.weight * 0.4, 16, 16);
                    const glowMaterial = new THREE.MeshBasicMaterial({{
                        color: color,
                        transparent: true,
                        opacity: 0.1,
                        side: THREE.BackSide
                    }});
                    const glow = new THREE.Mesh(glowGeometry, glowMaterial);
                    mesh.add(glow);

                    // Store data
                    mesh.userData = nodeData;
                    mesh.velocity = new THREE.Vector3(
                        (Math.random() - 0.5) * 0.02,
                        (Math.random() - 0.5) * 0.02,
                        (Math.random() - 0.5) * 0.02
                    );
                    mesh.force = new THREE.Vector3();

                    scene.add(mesh);
                    nodeObjects.push(mesh);
                }});
            }}

            function createEdges() {{
                edgeData.forEach(edgeInfo => {{
                    const sourceNode = nodeObjects.find(n => n.userData.id === edgeInfo.source);
                    const targetNode = nodeObjects.find(n => n.userData.id === edgeInfo.target);

                    if (sourceNode && targetNode) {{
                        const geometry = new THREE.BufferGeometry();
                        const positions = new Float32Array([
                            sourceNode.position.x, sourceNode.position.y, sourceNode.position.z,
                            targetNode.position.x, targetNode.position.y, targetNode.position.z
                        ]);
                        geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));

                        const material = new THREE.LineBasicMaterial({{
                            color: colors.edge,
                            transparent: true,
                            opacity: 0.3 + edgeInfo.strength * 0.4,
                            linewidth: 1 + edgeInfo.strength
                        }});

                        const edge = new THREE.Line(geometry, material);
                        edge.userData = {{ source: sourceNode, target: targetNode }};

                        scene.add(edge);
                        edgeObjects.push(edge);
                    }}
                }});
            }}

            function updatePhysics() {{
                if (!physicsEnabled) return;

                nodeObjects.forEach(node => {{
                    node.force.set(0, 0, 0);

                    // Repulsion from other nodes
                    nodeObjects.forEach(otherNode => {{
                        if (node !== otherNode) {{
                            const distance = node.position.distanceTo(otherNode.position);
                            if (distance < 20) {{
                                const repulsion = new THREE.Vector3()
                                    .subVectors(node.position, otherNode.position)
                                    .normalize()
                                    .multiplyScalar(800 / (distance * distance));
                                node.force.add(repulsion);
                            }}
                        }}
                    }});

                    // Attraction to connected nodes
                    edgeObjects.forEach(edge => {{
                        if (edge.userData.source === node) {{
                            const target = edge.userData.target;
                            const distance = node.position.distanceTo(target.position);
                            const idealDistance = connectionDistance / 10;
                            const attraction = new THREE.Vector3()
                                .subVectors(target.position, node.position)
                                .normalize()
                                .multiplyScalar((distance - idealDistance) * 0.1);
                            node.force.add(attraction);
                        }}
                    }});

                    // Center gravity
                    const centerForce = new THREE.Vector3()
                        .copy(node.position)
                        .multiplyScalar(-gravity * 0.001);
                    node.force.add(centerForce);

                    // Apply physics
                    node.velocity.add(node.force.multiplyScalar(0.016));
                    node.velocity.multiplyScalar(0.9); // Damping
                    node.position.add(node.velocity);
                }});

                // Update edges
                edgeObjects.forEach(edge => {{
                    const positions = edge.geometry.attributes.position.array;
                    const source = edge.userData.source;
                    const target = edge.userData.target;

                    positions[0] = source.position.x;
                    positions[1] = source.position.y;
                    positions[2] = source.position.z;
                    positions[3] = target.position.x;
                    positions[4] = target.position.y;
                    positions[5] = target.position.z;

                    edge.geometry.attributes.position.needsUpdate = true;
                }});
            }}

            function setupControls() {{
                let isMouseDown = false;
                let mouseX = 0, mouseY = 0;

                renderer.domElement.addEventListener('mousedown', (e) => {{
                    isMouseDown = true;
                    mouseX = e.clientX;
                    mouseY = e.clientY;
                }});

                renderer.domElement.addEventListener('mouseup', () => {{
                    isMouseDown = false;
                }});

                renderer.domElement.addEventListener('mousemove', (e) => {{
                    if (isMouseDown) {{
                        const deltaX = e.clientX - mouseX;
                        const deltaY = e.clientY - mouseY;

                        const spherical = new THREE.Spherical();
                        spherical.setFromVector3(camera.position);
                        spherical.theta -= deltaX * 0.01;
                        spherical.phi += deltaY * 0.01;
                        spherical.phi = Math.max(0.1, Math.min(Math.PI - 0.1, spherical.phi));

                        camera.position.setFromSpherical(spherical);
                        camera.lookAt(0, 0, 0);

                        mouseX = e.clientX;
                        mouseY = e.clientY;
                    }}
                }});

                renderer.domElement.addEventListener('wheel', (e) => {{
                    const zoom = e.deltaY > 0 ? 1.1 : 0.9;
                    camera.position.multiplyScalar(zoom);

                    const distance = camera.position.length();
                    if (distance < 10) camera.position.normalize().multiplyScalar(10);
                    if (distance > 200) camera.position.normalize().multiplyScalar(200);
                }});

                // Node selection
                const raycaster = new THREE.Raycaster();
                const mouse = new THREE.Vector2();

                renderer.domElement.addEventListener('click', (event) => {{
                    mouse.x = (event.clientX / window.innerWidth) * 2 - 1;
                    mouse.y = -(event.clientY / window.innerHeight) * 2 + 1;

                    raycaster.setFromCamera(mouse, camera);
                    const intersects = raycaster.intersectObjects(nodeObjects);

                    if (intersects.length > 0) {{
                        selectNode(intersects[0].object);
                    }} else {{
                        deselectNode();
                    }}
                }});
            }}

            function selectNode(node) {{
                if (selectedNode) {{
                    selectedNode.material.emissiveIntensity = 0.2;
                }}

                selectedNode = node;
                node.material.emissiveIntensity = 0.5;

                const info = document.getElementById('info');
                info.innerHTML = `
                    <strong>${{node.userData.title}}</strong><br>
                    Type: ${{node.userData.type}}<br>
                    Weight: ${{node.userData.weight.toFixed(2)}}<br>
                    Connections: ${{node.userData.connections}}<br>
                    Category: ${{node.userData.category || 'None'}}
                `;
                info.style.display = 'block';
            }}

            function deselectNode() {{
                if (selectedNode) {{
                    selectedNode.material.emissiveIntensity = 0.2;
                    selectedNode = null;
                }}
                document.getElementById('info').style.display = 'none';
            }}

            function animate() {{
                requestAnimationFrame(animate);
                updatePhysics();

                // Subtle rotation for visual effect
                nodeObjects.forEach(node => {{
                    node.rotation.y += 0.01;
                }});

                renderer.render(scene, camera);
            }}

            function resetView() {{
                camera.position.set(0, 0, 50);
                camera.lookAt(0, 0, 0);
            }}

            function togglePhysics() {{
                physicsEnabled = !physicsEnabled;
            }}

            function randomizeLayout() {{
                nodeObjects.forEach(node => {{
                    node.position.set(
                        (Math.random() - 0.5) * 80,
                        (Math.random() - 0.5) * 80,
                        (Math.random() - 0.5) * 80
                    );
                    node.velocity.set(0, 0, 0);
                }});
            }}

            // Handle window resize
            window.addEventListener('resize', () => {{
                camera.aspect = window.innerWidth / window.innerHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(window.innerWidth, window.innerHeight);
            }});

            // Initialize
            init();
        </script>
    </body>
    </html>
    """

    return html_content


def render_3d_statistics(thoughts):
    """Render statistics for the 3D network"""

    st.subheader("📊 3D Network Stats")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Nodes", len(thoughts))

    with col2:
        total_connections = sum(len(getattr(t, 'connections', [])) for t in thoughts) // 2
        st.metric("Connections", total_connections)

    with col3:
        if thoughts:
            weights = [t.calculate_weight(st.session_state.thought_manager.thoughts) for t in thoughts]
            avg_weight = sum(weights) / len(weights)
            st.metric("Avg Weight", f"{avg_weight:.2f}")
        else:
            st.metric("Avg Weight", "0.00")

    with col4:
        # Most connected node
        if thoughts:
            most_connected = max(thoughts, key=lambda t: len(getattr(t, 'connections', [])))
            st.metric("Top Hub", len(most_connected.connections))
        else:
            st.metric("Top Hub", "0")