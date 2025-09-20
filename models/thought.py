from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from typing import List, Dict, Optional, Set
import json
import pandas as pd
import numpy as np
from pathlib import Path
from difflib import SequenceMatcher
import math


@dataclass
class Thought:
    """Enhanced thought with weight system and 3D positioning"""
    title: str
    thought_type: str  # thought, task, person, note, idea
    category: str = ""
    subcategories: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    description: str = ""
    date: date = field(default_factory=date.today)
    created_at: datetime = field(default_factory=datetime.now)
    last_accessed: datetime = field(default_factory=datetime.now)
    manual_weight: float = 1.0  # User-assigned weight (0.1 to 3.0)
    id: Optional[int] = None
    connections: Set[int] = field(default_factory=set)
    x: float = 0.0  # 3D coordinates
    y: float = 0.0
    z: float = 0.0

    def __post_init__(self):
        """Set ID if not provided"""
        if self.id is None:
            self.id = int(datetime.now().timestamp() * 1000000)

    def calculate_weight(self, all_thoughts: Dict[int, 'Thought'] = None) -> float:
        """Calculate dynamic weight based on multiple factors"""
        if all_thoughts is None:
            all_thoughts = {}

        # Base weight from manual assignment (0.1 to 3.0)
        base_weight = max(0.1, min(3.0, self.manual_weight))

        # Recency weight (newer = higher weight)
        days_since_creation = (datetime.now() - self.created_at).days
        recency_weight = max(0.1, 2.0 - (days_since_creation * 0.02))  # Decreases over time

        # Last accessed weight
        days_since_access = (datetime.now() - self.last_accessed).days
        access_weight = max(0.3, 1.5 - (days_since_access * 0.05))

        # Connection weight (more connections = higher weight)
        connection_count = len(self.connections)
        connection_weight = min(2.0, 0.5 + (connection_count * 0.15))

        # Combined weight with different factors
        total_weight = (
                base_weight * 0.4 +  # 40% manual weight
                recency_weight * 0.25 +  # 25% recency
                access_weight * 0.15 +  # 15% last access
                connection_weight * 0.20  # 20% connections
        )

        return max(0.1, min(3.0, total_weight))

    def get_visual_properties(self, all_thoughts: Dict[int, 'Thought'] = None) -> Dict:
        """Get visual properties based on weight"""
        weight = self.calculate_weight(all_thoughts)

        # Size based on weight (20-60 pixels)
        size = int(20 + (weight / 3.0) * 40)

        # Opacity based on weight (0.4-1.0)
        opacity = 0.4 + (weight / 3.0) * 0.6

        # Brightness for border (darker = less weight)
        brightness = int(50 + (weight / 3.0) * 200)  # 50-250

        # Z-index for layering
        z_index = int(weight * 100)

        return {
            'size': size,
            'opacity': opacity,
            'brightness': brightness,
            'z_index': z_index,
            'weight': weight
        }

    def similarity_score(self, other: 'Thought') -> float:
        """Calculate similarity with another thought (0.0 to 1.0)"""
        scores = []

        # Title similarity
        title_sim = SequenceMatcher(None, self.title.lower(), other.title.lower()).ratio()
        scores.append(title_sim * 0.3)

        # Category similarity
        if self.category and other.category:
            category_sim = 1.0 if self.category.lower() == other.category.lower() else 0.0
            scores.append(category_sim * 0.2)

        # Subcategory similarity
        if self.subcategories and other.subcategories:
            common_subcats = set(s.lower() for s in self.subcategories) & set(s.lower() for s in other.subcategories)
            subcat_sim = len(common_subcats) / max(len(self.subcategories), len(other.subcategories))
            scores.append(subcat_sim * 0.15)

        # Tag similarity
        if self.tags and other.tags:
            common_tags = set(t.lower() for t in self.tags) & set(t.lower() for t in other.tags)
            tag_sim = len(common_tags) / max(len(self.tags), len(other.tags))
            scores.append(tag_sim * 0.25)

        # Type similarity
        type_sim = 1.0 if self.thought_type == other.thought_type else 0.3
        scores.append(type_sim * 0.1)

        return sum(scores) if scores else 0.0

    def to_dict(self) -> Dict:
        """Convert thought to dictionary for serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'thought_type': self.thought_type,
            'category': self.category,
            'subcategories': self.subcategories,
            'tags': self.tags,
            'description': self.description,
            'date': self.date.isoformat() if isinstance(self.date, date) else str(self.date),
            'created_at': self.created_at.isoformat(),
            'last_accessed': self.last_accessed.isoformat(),
            'manual_weight': self.manual_weight,
            'connections': list(self.connections),
            'x': self.x,
            'y': self.y,
            'z': self.z
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Thought':
        """Create thought from dictionary"""
        # Parse dates
        date_str = data.get('date', '')
        if isinstance(date_str, str):
            try:
                parsed_date = datetime.fromisoformat(date_str).date()
            except:
                parsed_date = date.today()
        else:
            parsed_date = date_str

        # Parse timestamps
        created_at = datetime.now()
        if data.get('created_at'):
            try:
                created_at = datetime.fromisoformat(data['created_at'])
            except:
                pass

        last_accessed = datetime.now()
        if data.get('last_accessed'):
            try:
                last_accessed = datetime.fromisoformat(data['last_accessed'])
            except:
                pass

        return cls(
            id=data.get('id'),
            title=data.get('title', ''),
            thought_type=data.get('thought_type', 'thought'),
            category=data.get('category', ''),
            subcategories=data.get('subcategories', []),
            tags=data.get('tags', []),
            description=data.get('description', ''),
            date=parsed_date,
            created_at=created_at,
            last_accessed=last_accessed,
            manual_weight=data.get('manual_weight', 1.0),
            connections=set(data.get('connections', [])),
            x=data.get('x', 0.0),
            y=data.get('y', 0.0),
            z=data.get('z', 0.0)
        )


class ThoughtManager:
    """Enhanced manager with Excel integration and auto-connection"""

    def __init__(self):
        self.thoughts: Dict[int, Thought] = {}
        self.next_id = 1
        self.similarity_threshold = 0.3  # Auto-connect if similarity > 30%
        self.max_auto_connections = 5  # Max auto-connections per thought

    def add_thought(self, thought: Thought, auto_connect: bool = True) -> int:
        """Add a new thought with automatic connections"""
        if thought.id is None:
            thought.id = self.next_id
            self.next_id += 1
        else:
            self.next_id = max(self.next_id, thought.id + 1)

        # Set 3D position if not set
        if thought.x == 0.0 and thought.y == 0.0 and thought.z == 0.0:
            thought.x = np.random.uniform(-300, 300)
            thought.y = np.random.uniform(-300, 300)
            thought.z = np.random.uniform(-100, 100)

        self.thoughts[thought.id] = thought

        # Auto-connect based on similarity
        if auto_connect:
            self._auto_connect_thought(thought.id)

        return thought.id

    def _auto_connect_thought(self, thought_id: int):
        """Automatically connect thought to similar thoughts"""
        if thought_id not in self.thoughts:
            return

        current_thought = self.thoughts[thought_id]
        similarities = []

        # Calculate similarities with all other thoughts
        for other_id, other_thought in self.thoughts.items():
            if other_id != thought_id:
                similarity = current_thought.similarity_score(other_thought)
                if similarity >= self.similarity_threshold:
                    similarities.append((other_id, similarity))

        # Sort by similarity and connect to top matches
        similarities.sort(key=lambda x: x[1], reverse=True)

        connections_made = 0
        for other_id, similarity in similarities[:self.max_auto_connections]:
            if connections_made >= self.max_auto_connections:
                break

            # Add bidirectional connection
            current_thought.connections.add(other_id)
            self.thoughts[other_id].connections.add(thought_id)
            connections_made += 1

    def update_weight(self, thought_id: int, manual_weight: float) -> bool:
        """Update manual weight for a thought"""
        if thought_id in self.thoughts:
            self.thoughts[thought_id].manual_weight = max(0.1, min(3.0, manual_weight))
            return True
        return False

    def access_thought(self, thought_id: int):
        """Update last accessed time (affects weight)"""
        if thought_id in self.thoughts:
            self.thoughts[thought_id].last_accessed = datetime.now()

    def import_from_excel(self, file_path: str) -> bool:
        """Import thoughts from Excel file"""
        try:
            df = pd.read_excel(file_path)

            # Expected columns: title, type, category, subcategories, tags, description, manual_weight
            required_cols = ['title']
            if not all(col in df.columns for col in required_cols):
                return False

            imported_count = 0
            for _, row in df.iterrows():
                if pd.isna(row['title']) or not row['title'].strip():
                    continue

                # Parse tags and subcategories
                tags = []
                if 'tags' in row and not pd.isna(row['tags']):
                    tags = [tag.strip() for tag in str(row['tags']).split(',') if tag.strip()]

                subcategories = []
                if 'subcategories' in row and not pd.isna(row['subcategories']):
                    subcategories = [sub.strip() for sub in str(row['subcategories']).split(',') if sub.strip()]

                thought = Thought(
                    title=str(row['title']).strip(),
                    thought_type=str(row.get('type', 'thought')).strip() if 'type' in row and not pd.isna(
                        row['type']) else 'thought',
                    category=str(row.get('category', '')).strip() if 'category' in row and not pd.isna(
                        row['category']) else '',
                    subcategories=subcategories,
                    tags=tags,
                    description=str(row.get('description', '')).strip() if 'description' in row and not pd.isna(
                        row['description']) else '',
                    manual_weight=float(row.get('manual_weight', 1.0)) if 'manual_weight' in row and not pd.isna(
                        row['manual_weight']) else 1.0
                )

                self.add_thought(thought)
                imported_count += 1

            return imported_count > 0

        except Exception as e:
            print(f"Error importing Excel: {e}")
            return False

    def export_to_excel(self, file_path: str) -> bool:
        """Export thoughts to Excel file"""
        try:
            data = []
            for thought in self.thoughts.values():
                visual_props = thought.get_visual_properties(self.thoughts)
                data.append({
                    'id': thought.id,
                    'title': thought.title,
                    'type': thought.thought_type,
                    'category': thought.category,
                    'subcategories': ', '.join(thought.subcategories),
                    'tags': ', '.join(thought.tags),
                    'description': thought.description,
                    'date': thought.date,
                    'created_at': thought.created_at,
                    'last_accessed': thought.last_accessed,
                    'manual_weight': thought.manual_weight,
                    'calculated_weight': visual_props['weight'],
                    'connections': len(thought.connections),
                    'x': thought.x,
                    'y': thought.y,
                    'z': thought.z
                })

            df = pd.DataFrame(data)
            df.to_excel(file_path, index=False)
            return True

        except Exception as e:
            print(f"Error exporting Excel: {e}")
            return False

    def recompute_all_connections(self):
        """Recompute all automatic connections"""
        # Clear existing auto connections and recompute
        for thought in self.thoughts.values():
            thought.connections.clear()

        for thought_id in self.thoughts.keys():
            self._auto_connect_thought(thought_id)

    def get_weight_statistics(self) -> Dict:
        """Get statistics about weights"""
        weights = [t.calculate_weight(self.thoughts) for t in self.thoughts.values()]

        if not weights:
            return {'min': 0, 'max': 0, 'avg': 0, 'std': 0}

        return {
            'min': min(weights),
            'max': max(weights),
            'avg': sum(weights) / len(weights),
            'std': np.std(weights) if len(weights) > 1 else 0
        }

    def get_thoughts_by_weight(self, descending: bool = True) -> List[Thought]:
        """Get thoughts sorted by weight"""
        thoughts_list = list(self.thoughts.values())
        thoughts_list.sort(
            key=lambda t: t.calculate_weight(self.thoughts),
            reverse=descending
        )
        return thoughts_list

    # Keep existing methods for compatibility
    def get_thought(self, thought_id: int) -> Optional[Thought]:
        """Get a thought by ID and update access time"""
        if thought_id in self.thoughts:
            self.access_thought(thought_id)
            return self.thoughts[thought_id]
        return None

    def update_thought(self, thought_id: int, **kwargs) -> bool:
        """Update a thought's properties"""
        if thought_id in self.thoughts:
            thought = self.thoughts[thought_id]
            for key, value in kwargs.items():
                if hasattr(thought, key):
                    setattr(thought, key, value)

            # Recompute connections if relevant fields changed
            if any(key in ['title', 'category', 'subcategories', 'tags', 'thought_type'] for key in kwargs.keys()):
                # Remove old connections
                for other_id in list(thought.connections):
                    if other_id in self.thoughts:
                        self.thoughts[other_id].connections.discard(thought_id)
                thought.connections.clear()

                # Recompute connections
                self._auto_connect_thought(thought_id)

            return True
        return False

    def delete_thought(self, thought_id: int) -> bool:
        """Delete a thought and remove all its connections"""
        if thought_id in self.thoughts:
            # Remove connections to this thought from other thoughts
            for other_thought in self.thoughts.values():
                other_thought.connections.discard(thought_id)

            # Remove the thought itself
            del self.thoughts[thought_id]
            return True
        return False

    def add_connection(self, thought_id1: int, thought_id2: int) -> bool:
        """Add a manual bidirectional connection between two thoughts"""
        if thought_id1 in self.thoughts and thought_id2 in self.thoughts:
            self.thoughts[thought_id1].connections.add(thought_id2)
            self.thoughts[thought_id2].connections.add(thought_id1)
            return True
        return False

    def remove_connection(self, thought_id1: int, thought_id2: int) -> bool:
        """Remove connection between two thoughts"""
        if thought_id1 in self.thoughts and thought_id2 in self.thoughts:
            self.thoughts[thought_id1].connections.discard(thought_id2)
            self.thoughts[thought_id2].connections.discard(thought_id1)
            return True
        return False

    def get_all_thoughts(self) -> List[Thought]:
        """Get all thoughts as a list"""
        return list(self.thoughts.values())

    def search_thoughts(self, query: str, thought_type: str = "all") -> List[Thought]:
        """Search thoughts by title, tags, or description"""
        results = []
        query_lower = query.lower()

        for thought in self.thoughts.values():
            # Filter by type
            if thought_type != "all" and thought.thought_type != thought_type:
                continue

            # Search in title, tags, description, category, and subcategories
            if (query_lower in thought.title.lower() or
                    any(query_lower in tag.lower() for tag in thought.tags) or
                    query_lower in thought.description.lower() or
                    query_lower in thought.category.lower() or
                    any(query_lower in sub.lower() for sub in thought.subcategories)):
                results.append(thought)

        # Sort by relevance (weight)
        results.sort(key=lambda t: t.calculate_weight(self.thoughts), reverse=True)
        return results

    def get_connected_thoughts(self, thought_id: int) -> List[Thought]:
        """Get all thoughts connected to a given thought"""
        if thought_id not in self.thoughts:
            return []

        connected_ids = self.thoughts[thought_id].connections
        return [self.thoughts[conn_id] for conn_id in connected_ids if conn_id in self.thoughts]

    def export_data(self) -> str:
        """Export all thoughts to JSON string"""
        data = {
            'thoughts': [thought.to_dict() for thought in self.thoughts.values()],
            'export_date': datetime.now().isoformat(),
            'version': '2.0',
            'settings': {
                'similarity_threshold': self.similarity_threshold,
                'max_auto_connections': self.max_auto_connections
            }
        }
        return json.dumps(data, indent=2)

    def import_data(self, json_data: str) -> bool:
        """Import thoughts from JSON string"""
        try:
            data = json.loads(json_data)
            thoughts_data = data.get('thoughts', [])

            # Import settings if available
            settings = data.get('settings', {})
            self.similarity_threshold = settings.get('similarity_threshold', 0.3)
            self.max_auto_connections = settings.get('max_auto_connections', 5)

            # Clear existing thoughts
            self.thoughts.clear()
            self.next_id = 1

            # Import thoughts
            for thought_data in thoughts_data:
                thought = Thought.from_dict(thought_data)
                self.thoughts[thought.id] = thought
                self.next_id = max(self.next_id, thought.id + 1)

            return True
        except Exception as e:
            print(f"Error importing data: {e}")
            return False

    def get_statistics(self) -> Dict:
        """Get enhanced statistics about thoughts"""
        total_thoughts = len(self.thoughts)

        # Count by type
        type_counts = {}
        tag_counts = {}
        category_counts = {}
        total_connections = 0

        weights = []
        recent_thoughts = 0
        cutoff_date = datetime.now() - timedelta(days=7)

        for thought in self.thoughts.values():
            # Count types
            type_counts[thought.thought_type] = type_counts.get(thought.thought_type, 0) + 1

            # Count tags
            for tag in thought.tags:
                tag_counts[tag] = tag_counts.get(tag, 0) + 1

            # Count categories
            if thought.category:
                category_counts[thought.category] = category_counts.get(thought.category, 0) + 1

            # Count connections
            total_connections += len(thought.connections)

            # Weight statistics
            weight = thought.calculate_weight(self.thoughts)
            weights.append(weight)

            # Recent thoughts
            if thought.created_at >= cutoff_date:
                recent_thoughts += 1

        total_connections = total_connections // 2  # Bidirectional

        weight_stats = {
            'min': min(weights) if weights else 0,
            'max': max(weights) if weights else 0,
            'avg': sum(weights) / len(weights) if weights else 0
        }

        return {
            'total_thoughts': total_thoughts,
            'total_connections': total_connections,
            'recent_thoughts': recent_thoughts,
            'type_counts': type_counts,
            'tag_counts': tag_counts,
            'category_counts': category_counts,
            'weight_stats': weight_stats,
            'most_connected': max(self.thoughts.values(),
                                  key=lambda t: len(t.connections),
                                  default=None),
            'highest_weight': max(self.thoughts.values(),
                                  key=lambda t: t.calculate_weight(self.thoughts),
                                  default=None) if self.thoughts else None
        }