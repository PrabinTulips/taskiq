"""
Mathematical Shape Interaction System
====================================

This module defines the formal mathematical rules for how geometric shapes
interact, combine, and transform in figure series patterns.

Designed with mathematical rigor to ensure consistent, predictable outcomes.
"""

import numpy as np
from typing import List, Dict, Tuple, Optional, Set, Union
from dataclasses import dataclass, field
from enum import Enum
import math
from abc import ABC, abstractmethod

from geometric_objects import BaseGeometricObject, Position, GeometricStyle, FillType
from typing import Callable

class InteractionType(Enum):
    """Types of shape interactions"""
    ADDITION = "addition"           # Two shapes combine
    SUBTRACTION = "subtraction"     # One shape removes another
    UNION = "union"                 # Shapes merge spatially
    INTERSECTION = "intersection"   # Only overlapping parts remain
    CONTAINMENT = "containment"     # One shape inside another
    REPLACEMENT = "replacement"     # One shape replaces another

class SpatialRelation(Enum):
    """Spatial relationships between shapes"""
    COINCIDENT = "coincident"       # Same center point
    ADJACENT = "adjacent"           # Touching edges
    SEPARATED = "separated"         # Clear gap between
    CONTAINED = "contained"         # One inside another
    OVERLAPPING = "overlapping"     # Partial overlap
    GRID_ALIGNED = "grid_aligned"   # Aligned to grid positions

@dataclass
class SpatialConstraint:
    """Defines spatial constraints for shape placement"""
    min_distance: float = 0.5       # Minimum distance between centers
    max_distance: float = 3.0       # Maximum distance between centers
    grid_size: float = 0.5          # Grid spacing for alignment
    avoid_overlap: bool = True      # Prevent overlapping shapes
    allow_containment: bool = False # Allow one shape inside another
    maintain_aspect: bool = True    # Maintain aspect ratios

@dataclass
class InteractionRule:
    """Mathematical rule defining how shapes interact"""
    name: str
    interaction_type: InteractionType
    applicable_shapes: List[str]    # Which shape types this applies to
    spatial_constraint: SpatialConstraint
    mathematical_operation: callable
    description_en: str
    description_np: str

class ShapeAlgebra:
    """Mathematical algebra system for shape operations"""
    
    def __init__(self):
        self.rules = self._initialize_rules()
        
    def _initialize_rules(self) -> List[InteractionRule]:
        """Initialize fundamental mathematical rules for shape interactions"""
        rules = []
        
        # Rule 1: Addition of identical shapes
        rules.append(InteractionRule(
            name="identical_addition",
            interaction_type=InteractionType.ADDITION,
            applicable_shapes=["circle", "triangle", "rectangle", "star", "pentagon"],
            spatial_constraint=SpatialConstraint(min_distance=0.0, avoid_overlap=False),
            mathematical_operation=self._add_identical_shapes,
            description_en="Two identical shapes combine into one at their shared center",
            description_np="दुई समान आकारहरू तिनीहरूको साझा केन्द्रमा एकमा मिल्छन्"
        ))
        
        # Rule 2: Subtraction removes specific shapes
        rules.append(InteractionRule(
            name="shape_subtraction",
            interaction_type=InteractionType.SUBTRACTION,
            applicable_shapes=["circle", "triangle", "rectangle", "star", "pentagon"],
            spatial_constraint=SpatialConstraint(),
            mathematical_operation=self._subtract_shapes,
            description_en="Remove specified shape from the collection",
            description_np="संग्रहबाट निर्दिष्ट आकार हटाउनुहोस्"
        ))
        
        # Rule 3: Grid-based positioning
        rules.append(InteractionRule(
            name="grid_positioning",
            interaction_type=InteractionType.UNION,
            applicable_shapes=["all"],
            spatial_constraint=SpatialConstraint(grid_size=0.8, avoid_overlap=True),
            mathematical_operation=self._apply_grid_positioning,
            description_en="Position shapes on regular grid to avoid confusion",
            description_np="भ्रम बच्न नियमित ग्रिडमा आकारहरू राख्नुहोस्"
        ))
        
        # Rule 4: Containment for nested shapes
        rules.append(InteractionRule(
            name="containment",
            interaction_type=InteractionType.CONTAINMENT,
            applicable_shapes=["circle", "rectangle", "triangle"],
            spatial_constraint=SpatialConstraint(allow_containment=True, min_distance=0.0),
            mathematical_operation=self._apply_containment,
            description_en="Place smaller shape inside larger shape",
            description_np="ठूलो आकार भित्र सानो आकार राख्नुहोस्"
        ))
        
        return rules
        
    def _add_identical_shapes(self, shapes: List[BaseGeometricObject]) -> List[BaseGeometricObject]:
        """Add identical shapes by merging them at shared center"""
        if len(shapes) < 2:
            return shapes
            
        # Group by shape type
        shape_groups = {}
        for shape in shapes:
            shape_type = type(shape).__name__
            if shape_type not in shape_groups:
                shape_groups[shape_type] = []
            shape_groups[shape_type].append(shape)
            
        result = []
        for shape_type, group in shape_groups.items():
            if len(group) >= 2:
                # Merge identical shapes at their center of mass
                center_x = sum(s.position.x for s in group) / len(group)
                center_y = sum(s.position.y for s in group) / len(group)
                
                # Create merged shape with combined properties
                merged = group[0]  # Start with first shape
                merged.position.x = center_x
                merged.position.y = center_y
                
                # Combine sizes (average for now, could be sum)
                if len(group) > 1:
                    avg_size = sum(s.style.size for s in group) / len(group)
                    merged.style.size = min(avg_size * 1.2, 2.0)  # Cap maximum size
                    
                result.append(merged)
            else:
                result.extend(group)
                
        return result
        
    def _subtract_shapes(self, shapes: List[BaseGeometricObject], 
                        target_type: str) -> List[BaseGeometricObject]:
        """Remove all shapes of specified type"""
        return [s for s in shapes if type(s).__name__.lower() != target_type.lower()]
        
    def _apply_grid_positioning(self, shapes: List[BaseGeometricObject], 
                               grid_size: float = 0.8) -> List[BaseGeometricObject]:
        """Position shapes on a regular grid to avoid confusion"""
        if not shapes:
            return shapes
            
        # Calculate optimal grid layout
        n_shapes = len(shapes)
        cols = math.ceil(math.sqrt(n_shapes))
        rows = math.ceil(n_shapes / cols)
        
        # Center the grid
        total_width = (cols - 1) * grid_size
        total_height = (rows - 1) * grid_size
        start_x = -total_width / 2
        start_y = -total_height / 2
        
        # Position shapes on grid
        for i, shape in enumerate(shapes):
            row = i // cols
            col = i % cols
            
            shape.position.x = start_x + col * grid_size
            shape.position.y = start_y + row * grid_size
            
        return shapes
        
    def _apply_containment(self, outer_shape: BaseGeometricObject, 
                          inner_shape: BaseGeometricObject) -> List[BaseGeometricObject]:
        """Place inner shape inside outer shape"""
        # Position inner shape at center of outer shape
        inner_shape.position.x = outer_shape.position.x
        inner_shape.position.y = outer_shape.position.y
        
        # Scale inner shape to fit inside outer shape
        inner_shape.style.size = outer_shape.style.size * 0.6
        
        return [outer_shape, inner_shape]

class PositionManager:
    """Intelligent positioning system for shapes with MAT 3x3 grid support"""
    
    def __init__(self, workspace_bounds: Tuple[float, float, float, float] = (-3, 3, -3, 3)):
        self.bounds = workspace_bounds  # (min_x, max_x, min_y, max_y)
        self.grid_size = 0.8
        self.occupied_positions = set()
        # Precompute 3x3 anchor points for MAT problem squares
        self.anchor_points = self._compute_anchor_points()
        
    def get_valid_position(self, shape: BaseGeometricObject, 
                          existing_shapes: List[BaseGeometricObject],
                          constraints: SpatialConstraint) -> Position:
        """Find a valid position for a shape given constraints"""
        
        if constraints.avoid_overlap:
            return self._find_non_overlapping_position(shape, existing_shapes, constraints)
        elif constraints.allow_containment:
            return self._find_containment_position(shape, existing_shapes, constraints)
        else:
            return self._find_grid_position(constraints)
            
    def _find_non_overlapping_position(self, shape: BaseGeometricObject,
                                     existing_shapes: List[BaseGeometricObject],
                                     constraints: SpatialConstraint) -> Position:
        """Find position that doesn't overlap with existing shapes"""
        
        # Try grid positions first
        # Prefer anchor points first to match MAT 9-point rule
        for pos in self.anchor_points:
            if self._is_position_valid(pos, shape, existing_shapes, constraints):
                return pos
        # Then fall back to grid positions
        grid_positions = self._generate_grid_positions(constraints.grid_size)
        
        for pos in grid_positions:
            if self._is_position_valid(pos, shape, existing_shapes, constraints):
                return pos
                
        # If no grid position works, try random positions
        for _ in range(50):  # Max 50 attempts
            x = np.random.uniform(self.bounds[0] + 1, self.bounds[1] - 1)
            y = np.random.uniform(self.bounds[2] + 1, self.bounds[3] - 1)
            pos = Position(x, y)
            
            if self._is_position_valid(pos, shape, existing_shapes, constraints):
                return pos
                
        # Fallback to origin if nothing works
        return Position(0, 0)
        
    def _find_containment_position(self, inner_shape: BaseGeometricObject,
                                 outer_shapes: List[BaseGeometricObject],
                                 constraints: SpatialConstraint) -> Position:
        """Find position inside another shape"""
        
        if outer_shapes:
            # Use the center of the first suitable outer shape
            outer = outer_shapes[0]
            return Position(outer.position.x, outer.position.y)
            
        return Position(0, 0)
        
    def _find_grid_position(self, constraints: SpatialConstraint) -> Position:
        """Find next available grid position"""
        
        grid_positions = self._generate_grid_positions(constraints.grid_size)
        
        for pos in grid_positions:
            pos_key = (round(pos.x, 1), round(pos.y, 1))
            if pos_key not in self.occupied_positions:
                self.occupied_positions.add(pos_key)
                return pos
                
        # Fallback
        return Position(0, 0)
        
    def _generate_grid_positions(self, grid_size: float) -> List[Position]:
        """Generate grid positions within workspace bounds"""
        positions = []
        
        x = self.bounds[0] + 1
        while x <= self.bounds[1] - 1:
            y = self.bounds[2] + 1
            while y <= self.bounds[3] - 1:
                positions.append(Position(x, y))
                y += grid_size
            x += grid_size
            
        return positions

    def _compute_anchor_points(self) -> List[Position]:
        """Compute the 9 anchor points inside a standard square (-2,2) range.
        These are: center, midpoints of sides, and four corners formed by diagonal/mid lines.
        """
        points = []
        xs = [-2, 0, 2]
        ys = [-2, 0, 2]
        for x in xs:
            for y in ys:
                points.append(Position(x, y))
        return points

    def get_anchor_point(self, index: int) -> Position:
        """Get one of the 9 anchor points by index (0..8) row-major"""
        index = max(0, min(8, index))
        return self.anchor_points[index]
        
    def _is_position_valid(self, pos: Position, shape: BaseGeometricObject,
                          existing_shapes: List[BaseGeometricObject],
                          constraints: SpatialConstraint) -> bool:
        """Check if position is valid given constraints"""
        
        for existing in existing_shapes:
            distance = math.sqrt((pos.x - existing.position.x)**2 + 
                               (pos.y - existing.position.y)**2)
                               
            if distance < constraints.min_distance:
                return False
                
            if distance > constraints.max_distance and constraints.max_distance > 0:
                return False
                
        # Check workspace bounds
        margin = 0.5
        if (pos.x < self.bounds[0] + margin or pos.x > self.bounds[1] - margin or
            pos.y < self.bounds[2] + margin or pos.y > self.bounds[3] - margin):
            return False
            
        return True
        
    def reset(self):
        """Reset occupied positions"""
        self.occupied_positions.clear()

class ShapeComplexityAnalyzer:
    """Analyzes and scores the complexity of shape arrangements"""
    
    def __init__(self):
        self.base_scores = {
            'circle': 1,
            'triangle': 2,
            'rectangle': 2,
            'star': 3,
            'pentagon': 3,
            'curved_line': 4,
            'arrow': 2
        }
        
    def calculate_complexity_score(self, shapes: List[BaseGeometricObject],
                                 patterns: List[str]) -> float:
        """Calculate overall complexity score for a configuration"""
        
        # Base complexity from shapes
        shape_complexity = sum(self._get_shape_complexity(s) for s in shapes)
        
        # Pattern complexity
        pattern_complexity = len(patterns) * 2
        
        # Interaction complexity
        interaction_complexity = self._calculate_interaction_complexity(shapes)
        
        # Spatial complexity
        spatial_complexity = self._calculate_spatial_complexity(shapes)
        
        total = shape_complexity + pattern_complexity + interaction_complexity + spatial_complexity
        
        # Normalize to 0-100 scale
        return min(total * 10, 100)
        
    def _get_shape_complexity(self, shape: BaseGeometricObject) -> float:
        """Get complexity score for individual shape"""
        shape_type = type(shape).__name__.lower().replace('object', '')
        base = self.base_scores.get(shape_type, 2)
        
        # Adjust for fill type
        fill_multiplier = {
            FillType.NONE: 1.0,
            FillType.SOLID: 1.1,
            FillType.HATCHED: 1.3,
            FillType.DOTTED: 1.2,
            FillType.STRIPED: 1.4
        }
        
        # Adjust for rotation
        rotation_complexity = 1.0
        if hasattr(shape.style, 'rotation') and shape.style.rotation % 90 != 0:
            rotation_complexity = 1.2
            
        # Adjust for size
        size_complexity = 1.0 + (abs(shape.style.size - 1.0) * 0.1)
        
        return base * fill_multiplier.get(shape.style.fill_type, 1.0) * rotation_complexity * size_complexity
        
    def _calculate_interaction_complexity(self, shapes: List[BaseGeometricObject]) -> float:
        """Calculate complexity from shape interactions"""
        if len(shapes) <= 1:
            return 0
            
        # More shapes = more complex interactions
        interaction_score = (len(shapes) - 1) * 0.5
        
        # Different shape types increase complexity
        unique_types = len(set(type(s).__name__ for s in shapes))
        type_complexity = unique_types * 0.3
        
        return interaction_score + type_complexity
        
    def _calculate_spatial_complexity(self, shapes: List[BaseGeometricObject]) -> float:
        """Calculate complexity from spatial arrangements"""
        if len(shapes) <= 1:
            return 0
            
        # Calculate spatial spread
        positions = [(s.position.x, s.position.y) for s in shapes]
        x_coords = [p[0] for p in positions]
        y_coords = [p[1] for p in positions]
        
        x_spread = max(x_coords) - min(x_coords) if len(x_coords) > 1 else 0
        y_spread = max(y_coords) - min(y_coords) if len(y_coords) > 1 else 0
        
        spatial_spread = (x_spread + y_spread) * 0.1
        
        # Non-grid arrangements are more complex
        grid_alignment = self._check_grid_alignment(shapes)
        grid_complexity = 0 if grid_alignment else 0.5
        
        return spatial_spread + grid_complexity
        
    def _check_grid_alignment(self, shapes: List[BaseGeometricObject], 
                            tolerance: float = 0.1) -> bool:
        """Check if shapes are aligned to a grid"""
        if len(shapes) <= 2:
            return True
            
        # Check if positions are approximately on grid
        grid_size = 0.8
        for shape in shapes:
            x_grid = round(shape.position.x / grid_size) * grid_size
            y_grid = round(shape.position.y / grid_size) * grid_size
            
            if (abs(shape.position.x - x_grid) > tolerance or 
                abs(shape.position.y - y_grid) > tolerance):
                return False
                
        return True

# Example usage and testing
if __name__ == "__main__":
    # Test the shape interaction system
    algebra = ShapeAlgebra()
    position_manager = PositionManager()
    complexity_analyzer = ShapeComplexityAnalyzer()
    
    print("Shape Interaction System initialized successfully!")
    print(f"Available rules: {[rule.name for rule in algebra.rules]}")
    
    # Test complexity scoring
    from geometric_objects import GeometricObjectFactory
    factory = GeometricObjectFactory()
    
    test_shapes = [
        factory.create_circle(0, 0),
        factory.create_triangle(1, 0),
        factory.create_rectangle(0, 1)
    ]
    
    complexity = complexity_analyzer.calculate_complexity_score(test_shapes, ['rotation'])
    print(f"Test complexity score: {complexity:.2f}")
