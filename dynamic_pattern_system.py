"""
Dynamic Pattern Generation System
=================================

This module implements a template-based approach for generating figure series
patterns with mathematical precision and adaptive complexity.

Based on formal grammar and systematic rule application.
"""

import random
import numpy as np
from typing import List, Dict, Tuple, Any, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
import itertools
from abc import ABC, abstractmethod

from geometric_objects import BaseGeometricObject, Position, GeometricStyle, FillType, GeometricObjectFactory
from shape_interaction_system import ShapeAlgebra, PositionManager, ShapeComplexityAnalyzer, SpatialConstraint

class PatternOperationType(Enum):
    """Types of operations that can be applied to shapes"""
    ROTATION = "rotation"                    # Rotate by angle
    TRANSLATION = "translation"              # Move in direction
    SCALING = "scaling"                      # Change size
    FILL_CHANGE = "fill_change"             # Change fill pattern
    ALTERNATE_APPEARANCE = "alternate_appearance"  # Toggle visibility/style
    COLOR_CHANGE = "color_change"           # Change color
    SHAPE_MORPHING = "shape_morphing"       # Transform shape type
    ADDITION = "addition"                   # Add new shapes
    SUBTRACTION = "subtraction"             # Remove shapes
    REPLICATION = "replication"             # Duplicate shapes
    SNAP_ROTATION = "snap_rotation"         # Snap to discrete angles
    SNAP_POSITION = "snap_position"         # Snap to MAT 9-point anchors

class DifficultyLevel(Enum):
    """Difficulty levels with specific constraints"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    EXPERT = "expert"

@dataclass
class PatternOperation:
    """Defines a single pattern operation"""
    operation_type: PatternOperationType
    target_shapes: List[str]                # Which shapes this applies to
    parameters: Dict[str, Any]              # Operation-specific parameters
    description_en: str
    description_np: str

@dataclass
class PatternTemplate:
    """Template for generating pattern sequences"""
    name: str
    shape_count_range: Tuple[int, int]      # Min, max number of shapes
    allowed_shapes: List[str]               # Which shapes can be used
    operations: List[PatternOperation]       # What operations to apply
    complexity_score: float                 # Expected complexity
    difficulty_level: DifficultyLevel
    spatial_constraints: SpatialConstraint
    description_en: str
    description_np: str

@dataclass
class GeneratedSequence:
    """A complete generated figure sequence"""
    frames: List[List[BaseGeometricObject]]
    template: PatternTemplate
    applied_operations: List[PatternOperation]
    complexity_score: float
    explanation_en: str
    explanation_np: str

class DynamicPatternGenerator:
    """Main class for generating dynamic patterns based on templates"""
    
    def __init__(self):
        self.factory = GeometricObjectFactory()
        self.algebra = ShapeAlgebra()
        self.position_manager = PositionManager()
        self.complexity_analyzer = ShapeComplexityAnalyzer()
        self.templates = self._initialize_templates()
        
    def _initialize_templates(self) -> List[PatternTemplate]:
        """Initialize pattern templates for different complexity levels"""
        templates = []
        
        # EASY TEMPLATES
        templates.extend(self._create_easy_templates())
        
        # MEDIUM TEMPLATES  
        templates.extend(self._create_medium_templates())
        
        # HARD TEMPLATES
        templates.extend(self._create_hard_templates())
        
        # EXPERT TEMPLATES
        templates.extend(self._create_expert_templates())
        
        return templates
        
    def _create_easy_templates(self) -> List[PatternTemplate]:
        """Create templates for easy difficulty"""
        templates = []
        
        # Single shape rotation
        templates.append(PatternTemplate(
            name="single_rotation",
            shape_count_range=(1, 1),
            allowed_shapes=["circle", "triangle", "rectangle"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ROTATION,
                    target_shapes=["primary"],
                    parameters={"angle": 90, "direction": "clockwise"},
                    description_en="Rotate 90° clockwise",
                    description_np="90° दक्षिणावर्त घुमाउनुहोस्"
                )
            ],
            complexity_score=15.0,
            difficulty_level=DifficultyLevel.EASY,
            spatial_constraints=SpatialConstraint(),
            description_en="Single shape rotates 90° in each step",
            description_np="एकल आकार प्रत्येक चरणमा 90° घुम्छ"
        ))
        
        # Simple translation
        templates.append(PatternTemplate(
            name="simple_translation",
            shape_count_range=(1, 2),
            allowed_shapes=["circle", "triangle"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.TRANSLATION,
                    target_shapes=["primary"],
                    parameters={"dx": 0.8, "dy": 0},
                    description_en="Move right",
                    description_np="दायाँ सार्नुहोस्"
                )
            ],
            complexity_score=10.0,
            difficulty_level=DifficultyLevel.EASY,
            spatial_constraints=SpatialConstraint(grid_size=0.8),
            description_en="Shape moves right in each step",
            description_np="आकार प्रत्येक चरणमा दायाँ सर्छ"
        ))
        
        # Simple addition
        templates.append(PatternTemplate(
            name="simple_addition",
            shape_count_range=(1, 4),
            allowed_shapes=["circle", "triangle"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ADDITION,
                    target_shapes=["new"],
                    parameters={"count": 1, "shape_type": "circle"},
                    description_en="Add one circle",
                    description_np="एउटा वृत्त थप्नुहोस्"
                )
            ],
            complexity_score=12.0,
            difficulty_level=DifficultyLevel.EASY,
            spatial_constraints=SpatialConstraint(grid_size=0.6, avoid_overlap=True),
            description_en="One circle is added in each step",
            description_np="प्रत्येक चरणमा एउटा वृत्त थपिन्छ"
        ))
        
        return templates
        
    def _create_medium_templates(self) -> List[PatternTemplate]:
        """Create templates for medium difficulty"""
        templates = []
        
        # Dual operations
        templates.append(PatternTemplate(
            name="rotation_and_translation",
            shape_count_range=(1, 2),
            allowed_shapes=["triangle", "rectangle", "star"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ROTATION,
                    target_shapes=["primary"],
                    parameters={"angle": 45, "direction": "clockwise"},
                    description_en="Rotate 45° clockwise",
                    description_np="45° दक्षिणावर्त घुमाउनुहोस्"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.TRANSLATION,
                    target_shapes=["primary"],
                    parameters={"dx": 0.5, "dy": 0.5},
                    description_en="Move diagonally",
                    description_np="विकर्ण रूपमा सार्नुहोस्"
                )
            ],
            complexity_score=35.0,
            difficulty_level=DifficultyLevel.MEDIUM,
            spatial_constraints=SpatialConstraint(grid_size=0.7),
            description_en="Shape rotates 45° and moves diagonally",
            description_np="आकार 45° घुम्छ र विकर्ण रूपमा सर्छ"
        ))
        
        # Multiple shapes with different operations
        templates.append(PatternTemplate(
            name="multi_shape_operations",
            shape_count_range=(2, 3),
            allowed_shapes=["circle", "triangle", "rectangle"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ROTATION,
                    target_shapes=["triangle"],
                    parameters={"angle": 60, "direction": "clockwise"},
                    description_en="Rotate triangle 60°",
                    description_np="त्रिकोण 60° घुमाउनुहोस्"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.SCALING,
                    target_shapes=["circle"],
                    parameters={"factor": 1.2},
                    description_en="Enlarge circle",
                    description_np="वृत्त ठूलो बनाउनुहोस्"
                )
            ],
            complexity_score=42.0,
            difficulty_level=DifficultyLevel.MEDIUM,
            spatial_constraints=SpatialConstraint(grid_size=0.8, avoid_overlap=True),
            description_en="Triangle rotates while circle grows",
            description_np="त्रिकोण घुम्छ जबकि वृत्त बढ्छ"
        ))
        
        return templates
        
    def _create_hard_templates(self) -> List[PatternTemplate]:
        """Create templates for hard difficulty"""
        templates = []
        
        # Complex multi-operation sequence
        templates.append(PatternTemplate(
            name="complex_sequence",
            shape_count_range=(3, 5),
            allowed_shapes=["circle", "triangle", "rectangle", "star", "pentagon"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ROTATION,
                    target_shapes=["star"],
                    parameters={"angle": 36, "direction": "clockwise"},
                    description_en="Rotate star 36°",
                    description_np="तारा 36° घुमाउनुहोस्"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.TRANSLATION,
                    target_shapes=["circle"],
                    parameters={"dx": 0.4, "dy": -0.3},
                    description_en="Move circle diagonally down-right",
                    description_np="वृत्त विकर्ण तल-दायाँ सार्नुहोस्"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.ALTERNATE_APPEARANCE,
                    target_shapes=["triangle"],
                    parameters={"states": [FillType.NONE, FillType.SOLID]},
                    description_en="Toggle triangle fill",
                    description_np="त्रिकोण भरावट टगल गर्नुहोस्"
                )
            ],
            complexity_score=65.0,
            difficulty_level=DifficultyLevel.HARD,
            spatial_constraints=SpatialConstraint(grid_size=0.6, avoid_overlap=True),
            description_en="Multiple shapes with different transformations",
            description_np="विभिन्न रूपान्तरणहरूसहित धेरै आकारहरू"
        ))
        
        return templates
        
    def _create_expert_templates(self) -> List[PatternTemplate]:
        """Create templates for expert difficulty"""
        templates = []
        
        # Advanced combination patterns
        templates.append(PatternTemplate(
            name="expert_combination",
            shape_count_range=(4, 6),
            allowed_shapes=["circle", "triangle", "rectangle", "star", "pentagon"],
            operations=[
                PatternOperation(
                    operation_type=PatternOperationType.ROTATION,
                    target_shapes=["star", "pentagon"],
                    parameters={"angle": 30, "direction": "alternating"},
                    description_en="Alternating rotation",
                    description_np="एकान्तर घूर्णन"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.SCALING,
                    target_shapes=["circle"],
                    parameters={"factor": 0.9},
                    description_en="Shrink circle",
                    description_np="वृत्त सानो बनाउनुहोस्"
                ),
                PatternOperation(
                    operation_type=PatternOperationType.ADDITION,
                    target_shapes=["new"],
                    parameters={"count": 1, "shape_type": "dynamic"},
                    description_en="Add varying shapes",
                    description_np="विभिन्न आकारहरू थप्नुहोस्"
                )
            ],
            complexity_score=85.0,
            difficulty_level=DifficultyLevel.EXPERT,
            spatial_constraints=SpatialConstraint(grid_size=0.5, allow_containment=True),
            description_en="Complex multi-pattern sequence with shape addition",
            description_np="आकार थप्नेसहित जटिल बहु-ढाँचा अनुक्रम"
        ))
        
        return templates
        
    def generate_sequence(self, difficulty: DifficultyLevel = DifficultyLevel.EASY,
                         num_frames: int = 4) -> GeneratedSequence:
        """Generate a complete figure sequence based on difficulty"""
        
        # Select appropriate template
        suitable_templates = [t for t in self.templates if t.difficulty_level == difficulty]
        if not suitable_templates:
            suitable_templates = self.templates[:3]  # Fallback to first few templates
            
        template = random.choice(suitable_templates)
        
        # Generate initial shapes
        initial_shapes = self._generate_initial_shapes(template)
        
        # Apply pattern operations to create sequence
        frames = self._apply_pattern_sequence(initial_shapes, template, num_frames)
        
        # Calculate actual complexity
        actual_complexity = self._calculate_sequence_complexity(frames, template)
        
        # Generate explanations
        explanation_en, explanation_np = self._generate_explanations(template)
        
        return GeneratedSequence(
            frames=frames,
            template=template,
            applied_operations=template.operations,
            complexity_score=actual_complexity,
            explanation_en=explanation_en,
            explanation_np=explanation_np
        )
        
    def _generate_initial_shapes(self, template: PatternTemplate) -> List[BaseGeometricObject]:
        """Generate initial set of shapes based on template"""
        self.position_manager.reset()
        
        # Determine number of shapes
        min_count, max_count = template.shape_count_range
        shape_count = random.randint(min_count, max_count)
        
        shapes = []
        used_positions = []
        
        for i in range(shape_count):
            # Select shape type
            shape_type = random.choice(template.allowed_shapes)
            
            # Use anchor points first for MAT grid consistency
            pos = self.position_manager.get_anchor_point(i % 9)
                
            # Create shape with random properties
            shape = self._create_shape(shape_type, pos)
            shapes.append(shape)
            used_positions.append(pos)
            
        return shapes
        
    def _create_shape(self, shape_type: str, position: Position) -> BaseGeometricObject:
        """Create a shape of specified type at given position"""
        
        # Random style properties
        fill_types = [FillType.NONE, FillType.SOLID, FillType.HATCHED]
        colors = ['black', 'blue', 'red', 'green']
        
        kwargs = {
            'fill_type': random.choice(fill_types),
            'color': random.choice(colors),
            'size': random.uniform(0.8, 1.2)
        }
        
        if shape_type == 'circle':
            return self.factory.create_circle(position.x, position.y, **kwargs)
        elif shape_type == 'triangle':
            return self.factory.create_triangle(position.x, position.y, **kwargs)
        elif shape_type == 'rectangle':
            return self.factory.create_rectangle(position.x, position.y, **kwargs)
        elif shape_type == 'star':
            return self.factory.create_star(position.x, position.y, **kwargs)
        elif shape_type == 'pentagon':
            return self.factory.create_pentagon(position.x, position.y, **kwargs)
        else:
            return self.factory.create_circle(position.x, position.y, **kwargs)
            
    def _apply_pattern_sequence(self, initial_shapes: List[BaseGeometricObject],
                               template: PatternTemplate, num_frames: int) -> List[List[BaseGeometricObject]]:
        """Apply pattern operations to create frame sequence"""
        
        frames = []
        current_shapes = [self._deep_copy_shape(s) for s in initial_shapes]
        frames.append(current_shapes)
        
        for frame_idx in range(1, num_frames):
            # Create next frame by applying operations
            next_shapes = [self._deep_copy_shape(s) for s in current_shapes]
            
            for operation in template.operations:
                next_shapes = self._apply_operation(next_shapes, operation, frame_idx)
                
            frames.append(next_shapes)
            current_shapes = next_shapes
            
        return frames
        
    def _apply_operation(self, shapes: List[BaseGeometricObject], 
                        operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply a single operation to shapes"""
        
        if operation.operation_type == PatternOperationType.ROTATION:
            return self._apply_rotation(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.TRANSLATION:
            return self._apply_translation(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.SCALING:
            return self._apply_scaling(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.FILL_CHANGE:
            return self._apply_fill_change(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.ALTERNATE_APPEARANCE:
            return self._apply_alternate_appearance(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.ADDITION:
            return self._apply_addition(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.SUBTRACTION:
            return self._apply_subtraction(shapes, operation, frame_idx)
        elif operation.operation_type == PatternOperationType.SNAP_ROTATION:
            return self._apply_snap_rotation(shapes, operation)
        elif operation.operation_type == PatternOperationType.SNAP_POSITION:
            return self._apply_snap_position(shapes)
        else:
            return shapes
            
    def _apply_rotation(self, shapes: List[BaseGeometricObject], 
                       operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply rotation operation"""
        angle = operation.parameters.get('angle', 45)
        direction = operation.parameters.get('direction', 'clockwise')
        
        for shape in shapes:
            if self._shape_matches_target(shape, operation.target_shapes):
                if direction == 'alternating':
                    rotation_angle = angle if frame_idx % 2 == 1 else -angle
                else:
                    rotation_angle = angle if direction == 'clockwise' else -angle
                    
                shape.style.rotation += rotation_angle
                
        return shapes
        
    def _apply_translation(self, shapes: List[BaseGeometricObject],
                          operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply translation operation"""
        # Restrict translation to adjacent anchor points in 3x3 grid
        step = operation.parameters.get('step', 1)
        # Movement directions mapped on 3x3 grid indices (row-major 0..8)
        direction = operation.parameters.get('direction', 'right')
        
        for idx, shape in enumerate(shapes):
            if self._shape_matches_target(shape, operation.target_shapes):
                # Find current anchor index nearest to shape
                # Use simple nearest among 9 anchor points
                anchors = self.position_manager.anchor_points
                dists = [abs(shape.position.x - a.x) + abs(shape.position.y - a.y) for a in anchors]
                current = dists.index(min(dists))
                row, col = divmod(current, 3)
                if direction == 'right' and col < 2:
                    col += step
                elif direction == 'left' and col > 0:
                    col -= step
                elif direction == 'up' and row > 0:
                    row -= step
                elif direction == 'down' and row < 2:
                    row += step
                row = max(0, min(2, row))
                col = max(0, min(2, col))
                new_index = row * 3 + col
                new_pos = self.position_manager.get_anchor_point(new_index)
                shape.position.x, shape.position.y = new_pos.x, new_pos.y
                
        return shapes
        
    def _apply_scaling(self, shapes: List[BaseGeometricObject],
                      operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply scaling operation"""
        factor = operation.parameters.get('factor', 1.1)
        
        for shape in shapes:
            if self._shape_matches_target(shape, operation.target_shapes):
                shape.style.size *= factor
                shape.style.size = min(shape.style.size, 2.0)  # Cap maximum size
                
        return shapes

    def _apply_snap_rotation(self, shapes: List[BaseGeometricObject], operation: PatternOperation) -> List[BaseGeometricObject]:
        step = operation.parameters.get('step_degrees', 45.0)
        for s in shapes:
            s.snap_rotation(step)
        return shapes

    def _apply_snap_position(self, shapes: List[BaseGeometricObject]) -> List[BaseGeometricObject]:
        # Snap all shapes to nearest of 9 anchor points
        anchors = self.position_manager.anchor_points
        used = set()
        for s in shapes:
            dists = [(i, abs(s.position.x - a.x) + abs(s.position.y - a.y)) for i, a in enumerate(anchors)]
            dists.sort(key=lambda x: x[1])
            # pick nearest unused anchor
            for i, _ in dists:
                if i not in used:
                    a = anchors[i]
                    s.position.x, s.position.y = a.x, a.y
                    used.add(i)
                    break
        return shapes
        
    def _apply_fill_change(self, shapes: List[BaseGeometricObject],
                          operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply fill change operation"""
        fill_sequence = operation.parameters.get('sequence', [FillType.NONE, FillType.SOLID])
        
        for shape in shapes:
            if self._shape_matches_target(shape, operation.target_shapes):
                current_idx = frame_idx % len(fill_sequence)
                shape.style.fill_type = fill_sequence[current_idx]
                
        return shapes
        
    def _apply_alternate_appearance(self, shapes: List[BaseGeometricObject],
                                  operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply alternating appearance operation"""
        states = operation.parameters.get('states', [FillType.NONE, FillType.SOLID])
        
        for shape in shapes:
            if self._shape_matches_target(shape, operation.target_shapes):
                state_idx = frame_idx % len(states)
                shape.style.fill_type = states[state_idx]
                
        return shapes
        
    def _apply_addition(self, shapes: List[BaseGeometricObject],
                       operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply addition operation"""
        count = operation.parameters.get('count', 1)
        shape_type = operation.parameters.get('shape_type', 'circle')
        
        # Add new shapes
        for _ in range(count):
            if shape_type == 'dynamic':
                shape_type = random.choice(['circle', 'triangle', 'rectangle'])
                
            # Find valid position for new shape
            pos = self.position_manager.get_valid_position(
                None, shapes, SpatialConstraint(avoid_overlap=True)
            )
            
            new_shape = self._create_shape(shape_type, pos)
            shapes.append(new_shape)
            
        return shapes
        
    def _apply_subtraction(self, shapes: List[BaseGeometricObject],
                          operation: PatternOperation, frame_idx: int) -> List[BaseGeometricObject]:
        """Apply subtraction operation"""
        count = operation.parameters.get('count', 1)
        
        # Remove shapes from end
        for _ in range(min(count, len(shapes))):
            if shapes:
                shapes.pop()
                
        return shapes
        
    def _shape_matches_target(self, shape: BaseGeometricObject, targets: List[str]) -> bool:
        """Check if shape matches target specification"""
        if 'primary' in targets:
            return True  # Primary means first/main shape
            
        shape_type = type(shape).__name__.lower().replace('object', '')
        return shape_type in [t.lower() for t in targets]
        
    def _deep_copy_shape(self, shape: BaseGeometricObject) -> BaseGeometricObject:
        """Create a deep copy of a shape"""
        # This is a simplified copy - in practice, you'd want proper deep copying
        shape_type = type(shape).__name__.lower().replace('object', '')
        
        kwargs = {
            'fill_type': shape.style.fill_type,
            'color': shape.style.color,
            'size': shape.style.size,
            'rotation': shape.style.rotation
        }
        
        if shape_type == 'circle':
            return self.factory.create_circle(shape.position.x, shape.position.y, **kwargs)
        elif shape_type == 'triangle':
            return self.factory.create_triangle(shape.position.x, shape.position.y, **kwargs)
        elif shape_type == 'rectangle':
            return self.factory.create_rectangle(shape.position.x, shape.position.y, **kwargs)
        elif shape_type == 'star':
            return self.factory.create_star(shape.position.x, shape.position.y, **kwargs)
        elif shape_type == 'pentagon':
            return self.factory.create_pentagon(shape.position.x, shape.position.y, **kwargs)
        else:
            return self.factory.create_circle(shape.position.x, shape.position.y, **kwargs)
            
    def _calculate_sequence_complexity(self, frames: List[List[BaseGeometricObject]],
                                     template: PatternTemplate) -> float:
        """Calculate actual complexity of generated sequence"""
        
        # Average complexity across frames
        frame_complexities = []
        for frame in frames:
            complexity = self.complexity_analyzer.calculate_complexity_score(
                frame, [op.operation_type.value for op in template.operations]
            )
            frame_complexities.append(complexity)
            
        avg_complexity = sum(frame_complexities) / len(frame_complexities)
        
        # Add sequence complexity (changes between frames)
        sequence_complexity = len(template.operations) * 5
        
        return avg_complexity + sequence_complexity
        
    def _generate_explanations(self, template: PatternTemplate) -> Tuple[str, str]:
        """Generate human-readable explanations"""
        
        # Combine operation descriptions
        op_descriptions_en = [op.description_en for op in template.operations]
        op_descriptions_np = [op.description_np for op in template.operations]
        
        explanation_en = template.description_en
        if len(template.operations) > 1:
            explanation_en += f" ({'; '.join(op_descriptions_en)})"
            
        explanation_np = template.description_np
        if len(template.operations) > 1:
            explanation_np += f" ({'; '.join(op_descriptions_np)})"
            
        return explanation_en, explanation_np

# Example usage and testing
if __name__ == "__main__":
    generator = DynamicPatternGenerator()
    
    print("Dynamic Pattern System initialized successfully!")
    print(f"Available templates: {len(generator.templates)}")
    
    # Test sequence generation for each difficulty
    for difficulty in DifficultyLevel:
        print(f"\n--- {difficulty.value.upper()} Difficulty ---")
        
        try:
            sequence = generator.generate_sequence(difficulty, num_frames=4)
            print(f"Generated sequence with {len(sequence.frames)} frames")
            print(f"Complexity score: {sequence.complexity_score:.2f}")
            print(f"Explanation: {sequence.explanation_en}")
            print(f"Operations: {[op.operation_type.value for op in sequence.applied_operations]}")
        except Exception as e:
            print(f"Error generating {difficulty.value}: {e}")
    
    print("\n✅ Dynamic Pattern System test completed!")
