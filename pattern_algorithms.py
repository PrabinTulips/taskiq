"""
Pattern Algorithms for Figure Series
===================================

This module contains algorithms for:
1. Pattern recognition in figure series
2. Question generation based on different pattern types
3. Solution validation and step-by-step explanation
"""

import random
import numpy as np
from typing import List, Dict, Tuple, Any, Optional
from enum import Enum
from dataclasses import dataclass
import copy

from geometric_objects import (
    BaseGeometricObject, Position, GeometricStyle, FillType, RotationDirection,
    GeometricObjectFactory, CircleObject, TriangleObject, RectangleObject,
    StarObject, PentagonObject, CurvedLineObject, DotObject, ArrowObject
)

class PatternType(Enum):
    ROTATION = "rotation"
    MOVEMENT = "movement" 
    ADDITION = "addition"
    DELETION = "deletion"
    REPLACEMENT = "replacement"
    SIZE_CHANGE = "size_change"
    FILL_CHANGE = "fill_change"
    COMBINATION = "combination"

class Direction(Enum):
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    DIAGONAL_UP_RIGHT = "diagonal_up_right"
    DIAGONAL_DOWN_RIGHT = "diagonal_down_right"
    DIAGONAL_UP_LEFT = "diagonal_up_left"
    DIAGONAL_DOWN_LEFT = "diagonal_down_left"

@dataclass
class PatternRule:
    pattern_type: PatternType
    parameters: Dict[str, Any]
    description_en: str
    description_np: str

@dataclass
class FigureFrame:
    objects: List[BaseGeometricObject]
    frame_number: int

class PatternAnalyzer:
    """Analyzes patterns in figure series"""
    
    def __init__(self):
        self.pattern_rules = []
        
    def analyze_series(self, frames: List[FigureFrame]) -> List[PatternRule]:
        """Analyze a series of frames and identify patterns"""
        rules = []
        
        # Check for rotation patterns
        rotation_rule = self._analyze_rotation_pattern(frames)
        if rotation_rule:
            rules.append(rotation_rule)
            
        # Check for movement patterns
        movement_rule = self._analyze_movement_pattern(frames)
        if movement_rule:
            rules.append(movement_rule)
            
        # Check for addition/deletion patterns
        add_del_rule = self._analyze_addition_deletion_pattern(frames)
        if add_del_rule:
            rules.append(add_del_rule)
            
        # Check for size change patterns
        size_rule = self._analyze_size_change_pattern(frames)
        if size_rule:
            rules.append(size_rule)
            
        # Check for fill change patterns
        fill_rule = self._analyze_fill_change_pattern(frames)
        if fill_rule:
            rules.append(fill_rule)
            
        return rules
        
    def _analyze_rotation_pattern(self, frames: List[FigureFrame]) -> Optional[PatternRule]:
        """Analyze rotation patterns between frames"""
        if len(frames) < 2:
            return None
            
        rotation_changes = []
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            if len(frame1.objects) == len(frame2.objects) and len(frame1.objects) > 0:
                # Compare rotation of first object (assuming single object rotation)
                if len(frame1.objects) > 0 and len(frame2.objects) > 0:
                    rot_diff = frame2.objects[0].style.rotation - frame1.objects[0].style.rotation
                    rotation_changes.append(rot_diff)
                    
        if rotation_changes and all(abs(r - rotation_changes[0]) < 1 for r in rotation_changes):
            # Consistent rotation pattern found
            angle = rotation_changes[0]
            direction = RotationDirection.CLOCKWISE if angle > 0 else RotationDirection.ANTICLOCKWISE
            
            return PatternRule(
                pattern_type=PatternType.ROTATION,
                parameters={"angle": abs(angle), "direction": direction},
                description_en=f"Each figure rotates {abs(angle)}° {direction.value}",
                description_np=f"प्रत्येक आकृति {abs(angle)}° {direction.value} घुम्छ"
            )
        return None
        
    def _analyze_movement_pattern(self, frames: List[FigureFrame]) -> Optional[PatternRule]:
        """Analyze movement patterns between frames"""
        if len(frames) < 2:
            return None
            
        position_changes = []
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            if len(frame1.objects) == len(frame2.objects) and len(frame1.objects) > 0:
                # Compare position of first object
                if len(frame1.objects) > 0 and len(frame2.objects) > 0:
                    dx = frame2.objects[0].position.x - frame1.objects[0].position.x
                    dy = frame2.objects[0].position.y - frame1.objects[0].position.y
                    position_changes.append((dx, dy))
                    
        if position_changes and all(
            abs(dx - position_changes[0][0]) < 0.1 and abs(dy - position_changes[0][1]) < 0.1
            for dx, dy in position_changes
        ):
            # Consistent movement pattern found
            dx, dy = position_changes[0]
            direction = self._get_movement_direction(dx, dy)
            
            return PatternRule(
                pattern_type=PatternType.MOVEMENT,
                parameters={"dx": dx, "dy": dy, "direction": direction},
                description_en=f"Each figure moves {direction.value}",
                description_np=f"प्रत्येक आकृति {direction.value} सर्छ"
            )
        return None
        
    def _analyze_addition_deletion_pattern(self, frames: List[FigureFrame]) -> Optional[PatternRule]:
        """Analyze addition/deletion patterns"""
        if len(frames) < 2:
            return None
            
        count_changes = []
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            count_change = len(frame2.objects) - len(frame1.objects)
            count_changes.append(count_change)
            
        if count_changes and all(c == count_changes[0] for c in count_changes):
            change = count_changes[0]
            if change > 0:
                return PatternRule(
                    pattern_type=PatternType.ADDITION,
                    parameters={"count": change},
                    description_en=f"{change} object(s) added in each step",
                    description_np=f"प्रत्येक चरणमा {change} वस्तु थपिन्छ"
                )
            elif change < 0:
                return PatternRule(
                    pattern_type=PatternType.DELETION,
                    parameters={"count": abs(change)},
                    description_en=f"{abs(change)} object(s) removed in each step",
                    description_np=f"प्रत्येक चरणमा {abs(change)} वस्तु हटाइन्छ"
                )
        return None
        
    def _analyze_size_change_pattern(self, frames: List[FigureFrame]) -> Optional[PatternRule]:
        """Analyze size change patterns"""
        if len(frames) < 2:
            return None
            
        size_changes = []
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            if len(frame1.objects) > 0 and len(frame2.objects) > 0:
                size_ratio = frame2.objects[0].style.size / frame1.objects[0].style.size
                size_changes.append(size_ratio)
                
        if size_changes and all(abs(r - size_changes[0]) < 0.1 for r in size_changes):
            ratio = size_changes[0]
            if ratio > 1:
                return PatternRule(
                    pattern_type=PatternType.SIZE_CHANGE,
                    parameters={"factor": ratio, "direction": "increase"},
                    description_en=f"Size increases by factor {ratio:.2f}",
                    description_np=f"आकार {ratio:.2f} गुणा बढ्छ"
                )
            elif ratio < 1:
                return PatternRule(
                    pattern_type=PatternType.SIZE_CHANGE,
                    parameters={"factor": ratio, "direction": "decrease"},
                    description_en=f"Size decreases by factor {ratio:.2f}",
                    description_np=f"आकार {ratio:.2f} गुणा घट्छ"
                )
        return None
        
    def _analyze_fill_change_pattern(self, frames: List[FigureFrame]) -> Optional[PatternRule]:
        """Analyze fill change patterns"""
        if len(frames) < 2:
            return None
            
        fill_changes = []
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            if len(frame1.objects) > 0 and len(frame2.objects) > 0:
                fill1 = frame1.objects[0].style.fill_type
                fill2 = frame2.objects[0].style.fill_type
                if fill1 != fill2:
                    fill_changes.append((fill1, fill2))
                    
        if fill_changes:
            # Check if there's a consistent pattern
            unique_changes = list(set(fill_changes))
            if len(unique_changes) == 1:
                from_fill, to_fill = unique_changes[0]
                return PatternRule(
                    pattern_type=PatternType.FILL_CHANGE,
                    parameters={"from": from_fill, "to": to_fill},
                    description_en=f"Fill changes from {from_fill.value} to {to_fill.value}",
                    description_np=f"भरावट {from_fill.value} बाट {to_fill.value} मा परिवर्तन हुन्छ"
                )
        return None
        
    def _get_movement_direction(self, dx: float, dy: float) -> Direction:
        """Determine movement direction from dx, dy"""
        if abs(dx) > abs(dy):
            return Direction.RIGHT if dx > 0 else Direction.LEFT
        else:
            return Direction.UP if dy > 0 else Direction.DOWN

class QuestionGenerator:
    """Generates figure series questions based on pattern types"""
    
    def __init__(self):
        self.factory = GeometricObjectFactory()
        
    def generate_question(self, pattern_type: PatternType, difficulty: str = "easy") -> Dict[str, Any]:
        """Generate a question based on pattern type and difficulty"""
        
        if pattern_type == PatternType.ROTATION:
            return self._generate_rotation_question(difficulty)
        elif pattern_type == PatternType.MOVEMENT:
            return self._generate_movement_question(difficulty)
        elif pattern_type == PatternType.ADDITION:
            return self._generate_addition_question(difficulty)
        elif pattern_type == PatternType.DELETION:
            return self._generate_deletion_question(difficulty)
        elif pattern_type == PatternType.SIZE_CHANGE:
            return self._generate_size_change_question(difficulty)
        elif pattern_type == PatternType.FILL_CHANGE:
            return self._generate_fill_change_question(difficulty)
        elif pattern_type == PatternType.COMBINATION:
            return self._generate_combination_question(difficulty)
        else:
            return self._generate_rotation_question(difficulty)  # default
            
    def _generate_rotation_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate rotation-based question"""
        angles = {"easy": [45, 90], "medium": [30, 45, 60], "hard": [22.5, 30, 36]}
        angle = random.choice(angles.get(difficulty, [45, 90]))
        
        # Create base shape
        shape_type = random.choice(['triangle', 'rectangle', 'star'])
        
        frames = []
        for i in range(4):  # 3 problem frames + 1 answer
            if shape_type == 'triangle':
                obj = self.factory.create_triangle(
                    0, 0, 
                    rotation=i * angle,
                    color='black',
                    fill_type=FillType.NONE
                )
            elif shape_type == 'rectangle':
                obj = self.factory.create_rectangle(
                    0, 0,
                    rotation=i * angle,
                    color='black',
                    fill_type=FillType.NONE
                )
            else:  # star
                obj = self.factory.create_star(
                    0, 0,
                    rotation=i * angle,
                    color='black',
                    fill_type=FillType.NONE
                )
            
            frames.append(FigureFrame([obj], i + 1))
            
        # Create options for multiple choice
        options = self._generate_rotation_options(frames[-1], angle)
        
        return {
            "type": "rotation",
            "frames": frames[:-1],  # Problem frames (exclude answer)
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,  # First option is always correct
            "explanation_en": f"Each figure rotates {angle}° clockwise",
            "explanation_np": f"प्रत्येक आकृति {angle}° दक्षिणावर्त घुम्छ",
            "difficulty": difficulty
        }
        
    def _generate_movement_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate movement-based question"""
        movements = {
            "easy": [(0.5, 0), (-0.5, 0), (0, 0.5), (0, -0.5)],
            "medium": [(0.3, 0.3), (-0.3, 0.3), (0.3, -0.3), (-0.3, -0.3)],
            "hard": [(0.2, 0.4), (-0.4, 0.2), (0.1, -0.3)]
        }
        
        dx, dy = random.choice(movements.get(difficulty, [(0.5, 0)]))
        
        # Create base shape
        shape_type = random.choice(['circle', 'triangle', 'rectangle'])
        
        frames = []
        for i in range(4):
            x_pos = i * dx
            y_pos = i * dy
            
            if shape_type == 'circle':
                obj = self.factory.create_circle(
                    x_pos, y_pos,
                    color='black',
                    fill_type=FillType.SOLID
                )
            elif shape_type == 'triangle':
                obj = self.factory.create_triangle(
                    x_pos, y_pos,
                    color='black',
                    fill_type=FillType.NONE
                )
            else:  # rectangle
                obj = self.factory.create_rectangle(
                    x_pos, y_pos,
                    color='black',
                    fill_type=FillType.NONE
                )
                
            frames.append(FigureFrame([obj], i + 1))
            
        options = self._generate_movement_options(frames[-1], dx, dy)
        
        direction = self._get_movement_description(dx, dy)
        
        return {
            "type": "movement",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": f"The figure moves {direction} in each step",
            "explanation_np": f"आकृति प्रत्येक चरणमा {direction} सर्छ",
            "difficulty": difficulty
        }
        
    def _generate_addition_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate addition-based question"""
        add_counts = {"easy": 1, "medium": 2, "hard": 3}
        add_count = add_counts.get(difficulty, 1)
        
        frames = []
        for i in range(4):
            objects = []
            num_objects = 1 + (i * add_count)
            
            for j in range(num_objects):
                # Position objects in a line
                x_pos = j * 0.6 - (num_objects - 1) * 0.3
                
                obj = self.factory.create_circle(
                    x_pos, 0,
                    color='black',
                    fill_type=FillType.SOLID
                )
                objects.append(obj)
                
            frames.append(FigureFrame(objects, i + 1))
            
        options = self._generate_addition_options(frames[-1], add_count)
        
        return {
            "type": "addition",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": f"{add_count} object(s) are added in each step",
            "explanation_np": f"प्रत्येक चरणमा {add_count} वस्तु थपिन्छ",
            "difficulty": difficulty
        }
        
    def _generate_deletion_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate deletion-based question"""
        del_counts = {"easy": 1, "medium": 2, "hard": 1}
        del_count = del_counts.get(difficulty, 1)
        
        # Start with more objects and remove them
        initial_count = 6 if difficulty == "easy" else 8
        
        frames = []
        for i in range(4):
            objects = []
            num_objects = max(1, initial_count - (i * del_count))
            
            for j in range(num_objects):
                x_pos = j * 0.4 - (num_objects - 1) * 0.2
                
                obj = self.factory.create_circle(
                    x_pos, 0,
                    color='black',
                    fill_type=FillType.SOLID
                )
                objects.append(obj)
                
            frames.append(FigureFrame(objects, i + 1))
            
        options = self._generate_deletion_options(frames[-1], del_count)
        
        return {
            "type": "deletion",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": f"{del_count} object(s) are removed in each step",
            "explanation_np": f"प्रत्येक चरणमा {del_count} वस्तु हटाइन्छ",
            "difficulty": difficulty
        }
        
    def _generate_size_change_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate size change question"""
        factors = {"easy": 1.3, "medium": 1.2, "hard": 1.15}
        factor = factors.get(difficulty, 1.3)
        
        frames = []
        base_size = 0.5
        
        for i in range(4):
            size = base_size * (factor ** i)
            
            obj = self.factory.create_circle(
                0, 0,
                size=size,
                color='black',
                fill_type=FillType.NONE
            )
            
            frames.append(FigureFrame([obj], i + 1))
            
        options = self._generate_size_options(frames[-1], factor)
        
        return {
            "type": "size_change",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": f"Size increases by factor {factor:.2f} in each step",
            "explanation_np": f"प्रत्येक चरणमा आकार {factor:.2f} गुणा बढ्छ",
            "difficulty": difficulty
        }
        
    def _generate_fill_change_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate fill change question"""
        fill_sequence = [FillType.NONE, FillType.HATCHED, FillType.SOLID, FillType.DOTTED]
        
        frames = []
        for i in range(4):
            fill_type = fill_sequence[i % len(fill_sequence)]
            
            obj = self.factory.create_rectangle(
                0, 0,
                fill_type=fill_type,
                color='black'
            )
            
            frames.append(FigureFrame([obj], i + 1))
            
        options = self._generate_fill_options(frames[-1])
        
        return {
            "type": "fill_change",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": "Fill pattern changes in sequence: none → hatched → solid → dotted",
            "explanation_np": "भरावट क्रममा परिवर्तन हुन्छ: खाली → ह्याच → ठोस → डटेड",
            "difficulty": difficulty
        }
        
    def _generate_combination_question(self, difficulty: str) -> Dict[str, Any]:
        """Generate combination question with multiple patterns"""
        # Combine rotation and movement
        angle = 45
        dx, dy = 0.3, 0.2
        
        frames = []
        for i in range(4):
            obj = self.factory.create_triangle(
                i * dx, i * dy,
                rotation=i * angle,
                color='black',
                fill_type=FillType.NONE
            )
            
            frames.append(FigureFrame([obj], i + 1))
            
        options = self._generate_combination_options(frames[-1], angle, dx, dy)
        
        return {
            "type": "combination",
            "frames": frames[:-1],
            "answer_frame": frames[-1],
            "options": options,
            "correct_option": 0,
            "explanation_en": f"Figure rotates {angle}° and moves diagonally in each step",
            "explanation_np": f"आकृति {angle}° घुम्छ र प्रत्येक चरणमा विकर्ण रूपमा सर्छ",
            "difficulty": difficulty
        }
        
    def _generate_rotation_options(self, answer_frame: FigureFrame, angle: float) -> List[FigureFrame]:
        """Generate multiple choice options for rotation questions"""
        options = [answer_frame]  # Correct answer first
        
        # Generate 3 wrong options
        wrong_angles = [angle + 45, angle - 45, angle + 90]
        
        for wrong_angle in wrong_angles:
            wrong_obj = copy.deepcopy(answer_frame.objects[0])
            wrong_obj.style.rotation = wrong_angle
            options.append(FigureFrame([wrong_obj], 0))
            
        return options
        
    def _generate_movement_options(self, answer_frame: FigureFrame, dx: float, dy: float) -> List[FigureFrame]:
        """Generate multiple choice options for movement questions"""
        options = [answer_frame]
        
        # Generate wrong positions
        wrong_positions = [(dx + 0.2, dy), (dx, dy + 0.2), (dx - 0.2, dy)]
        
        for wrong_dx, wrong_dy in wrong_positions:
            wrong_obj = copy.deepcopy(answer_frame.objects[0])
            wrong_obj.position.x = wrong_dx
            wrong_obj.position.y = wrong_dy
            options.append(FigureFrame([wrong_obj], 0))
            
        return options
        
    def _generate_addition_options(self, answer_frame: FigureFrame, add_count: int) -> List[FigureFrame]:
        """Generate options for addition questions"""
        options = [answer_frame]
        
        # Wrong number of objects
        wrong_counts = [len(answer_frame.objects) - 1, len(answer_frame.objects) + 1, len(answer_frame.objects) + 2]
        
        for wrong_count in wrong_counts:
            if wrong_count > 0:
                objects = []
                for j in range(wrong_count):
                    x_pos = j * 0.6 - (wrong_count - 1) * 0.3
                    obj = self.factory.create_circle(x_pos, 0, color='black', fill_type=FillType.SOLID)
                    objects.append(obj)
                options.append(FigureFrame(objects, 0))
                
        return options[:4]  # Limit to 4 options
        
    def _generate_deletion_options(self, answer_frame: FigureFrame, del_count: int) -> List[FigureFrame]:
        """Generate options for deletion questions"""
        return self._generate_addition_options(answer_frame, del_count)  # Similar logic
        
    def _generate_size_options(self, answer_frame: FigureFrame, factor: float) -> List[FigureFrame]:
        """Generate options for size change questions"""
        options = [answer_frame]
        
        # Wrong sizes
        wrong_factors = [factor * 0.8, factor * 1.2, factor * 1.5]
        
        for wrong_factor in wrong_factors:
            wrong_obj = copy.deepcopy(answer_frame.objects[0])
            wrong_obj.style.size = wrong_obj.style.size * wrong_factor / factor
            options.append(FigureFrame([wrong_obj], 0))
            
        return options
        
    def _generate_fill_options(self, answer_frame: FigureFrame) -> List[FigureFrame]:
        """Generate options for fill change questions"""
        options = [answer_frame]
        
        # Different fill types
        wrong_fills = [FillType.NONE, FillType.HATCHED, FillType.STRIPED]
        
        for fill_type in wrong_fills:
            if fill_type != answer_frame.objects[0].style.fill_type:
                wrong_obj = copy.deepcopy(answer_frame.objects[0])
                wrong_obj.style.fill_type = fill_type
                options.append(FigureFrame([wrong_obj], 0))
                
        return options[:4]
        
    def _generate_combination_options(self, answer_frame: FigureFrame, angle: float, dx: float, dy: float) -> List[FigureFrame]:
        """Generate options for combination questions"""
        options = [answer_frame]
        
        # Wrong combinations
        wrong_params = [
            (angle + 45, dx, dy),  # Wrong rotation
            (angle, dx + 0.2, dy),  # Wrong x movement
            (angle, dx, dy + 0.2)   # Wrong y movement
        ]
        
        for wrong_angle, wrong_dx, wrong_dy in wrong_params:
            wrong_obj = copy.deepcopy(answer_frame.objects[0])
            wrong_obj.style.rotation = wrong_angle
            wrong_obj.position.x = wrong_dx
            wrong_obj.position.y = wrong_dy
            options.append(FigureFrame([wrong_obj], 0))
            
        return options
        
    def _get_movement_description(self, dx: float, dy: float) -> str:
        """Get human-readable movement description"""
        if abs(dx) > abs(dy):
            return "right" if dx > 0 else "left"
        elif abs(dy) > abs(dx):
            return "up" if dy > 0 else "down"
        else:
            if dx > 0 and dy > 0:
                return "diagonally up-right"
            elif dx > 0 and dy < 0:
                return "diagonally down-right"
            elif dx < 0 and dy > 0:
                return "diagonally up-left"
            else:
                return "diagonally down-left"

# Example usage and testing
if __name__ == "__main__":
    generator = QuestionGenerator()
    
    # Generate sample questions
    rotation_q = generator.generate_question(PatternType.ROTATION, "easy")
    movement_q = generator.generate_question(PatternType.MOVEMENT, "medium")
    addition_q = generator.generate_question(PatternType.ADDITION, "easy")
    
    print("Sample questions generated successfully!")
    print(f"Rotation question: {rotation_q['explanation_en']}")
    print(f"Movement question: {movement_q['explanation_en']}")
    print(f"Addition question: {addition_q['explanation_en']}")
