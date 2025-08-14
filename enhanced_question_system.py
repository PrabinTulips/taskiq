"""
Enhanced Question Generation System
==================================

This module integrates all the systematic components to create a robust,
mathematically rigorous question generation system with reliable answers.

Combines formal grammar, dynamic patterns, and shape interactions.
"""

import random
import numpy as np
from typing import List, Dict, Tuple, Any, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
import copy

# Import our systematic components
from geometric_objects import BaseGeometricObject, Position, GeometricStyle, FillType, GeometricObjectFactory
from shape_interaction_system import ShapeAlgebra, PositionManager, ShapeComplexityAnalyzer, SpatialConstraint
from dynamic_pattern_system import DynamicPatternGenerator, PatternOperationType, DifficultyLevel, GeneratedSequence
from formal_pattern_grammar import PatternSentenceGenerator, AdvancedPatternTemplates, PatternSentence

@dataclass
class QuestionSpecification:
    """Complete specification for a figure series question"""
    difficulty: DifficultyLevel
    pattern_sentence: PatternSentence
    generated_sequence: GeneratedSequence
    question_frames: List[List[BaseGeometricObject]]
    answer_frame: List[BaseGeometricObject]
    distractor_frames: List[List[BaseGeometricObject]]
    complexity_score: float
    explanation_en: str
    explanation_np: str

@dataclass
class ValidationResult:
    """Result of question validation"""
    is_valid: bool
    confidence_score: float
    issues: List[str]
    recommendations: List[str]

class EnhancedQuestionGenerator:
    """Enhanced question generator using systematic approach"""
    
    def __init__(self):
        self.factory = GeometricObjectFactory()
        self.algebra = ShapeAlgebra()
        self.position_manager = PositionManager()
        self.complexity_analyzer = ShapeComplexityAnalyzer()
        self.dynamic_generator = DynamicPatternGenerator()
        self.sentence_generator = PatternSentenceGenerator()
        self.advanced_templates = AdvancedPatternTemplates()
        
        # Question generation parameters
        self.default_frame_count = 4
        self.distractor_count = 3
        self.max_generation_attempts = 10
        # Always snap to MAT anchors and discrete rotations for clarity
        self.enforce_anchor_snapping = True
        
    def generate_systematic_question(self, 
                                   difficulty: DifficultyLevel = DifficultyLevel.EASY,
                                   frame_count: int = None,
                                   ensure_unique_answer: bool = True) -> QuestionSpecification:
        """Generate a complete question using systematic approach"""
        
        if frame_count is None:
            frame_count = self.default_frame_count
            
        best_question = None
        best_score = 0.0
        
        for attempt in range(self.max_generation_attempts):
            try:
                # Step 1: Generate pattern sentence using formal grammar
                pattern_sentence = self.sentence_generator.generate_pattern_sentence(difficulty)
                
                # Step 2: Generate sequence using dynamic pattern system
                sequence = self._generate_sequence_from_sentence(pattern_sentence, frame_count)
                
                # Step 3: Extract question frames and answer
                question_frames, answer_frame = self._extract_question_and_answer(sequence)
                
                # Step 4: Generate intelligent distractors
                distractors = self._generate_intelligent_distractors(
                    question_frames, answer_frame, pattern_sentence
                )
                
                # Step 5: Validate question quality
                validation = self._validate_question_quality(
                    question_frames, answer_frame, distractors, pattern_sentence
                )
                
                if validation.is_valid and validation.confidence_score > best_score:
                    # Step 6: Create complete question specification
                    explanation_en, explanation_np = self._generate_comprehensive_explanation(
                        pattern_sentence, sequence
                    )
                    
                    question = QuestionSpecification(
                        difficulty=difficulty,
                        pattern_sentence=pattern_sentence,
                        generated_sequence=sequence,
                        question_frames=question_frames,
                        answer_frame=answer_frame,
                        distractor_frames=distractors,
                        complexity_score=validation.confidence_score,
                        explanation_en=explanation_en,
                        explanation_np=explanation_np
                    )
                    
                    best_question = question
                    best_score = validation.confidence_score
                    
                    # If we have a high-quality question, we can return early
                    if validation.confidence_score > 0.8:
                        break
                        
            except Exception as e:
                print(f"Generation attempt {attempt + 1} failed: {e}")
                continue
                
        if best_question is None:
            # Fallback to simple generation
            return self._generate_fallback_question(difficulty, frame_count)
            
        return best_question
        
    def _generate_sequence_from_sentence(self, sentence: PatternSentence, 
                                       frame_count: int) -> GeneratedSequence:
        """Generate sequence based on pattern sentence specification"""
        
        # Map sentence to dynamic pattern generator parameters
        difficulty = self._infer_difficulty_from_sentence(sentence)
        
        # Generate base sequence
        sequence = self.dynamic_generator.generate_sequence(difficulty, frame_count)
        # Enforce snapping rules to match MAT 9-point algorithm
        if self.enforce_anchor_snapping:
            sequence.frames = [self._snap_frame_positions(f) for f in sequence.frames]
        
        # Refine sequence based on sentence constraints
        refined_sequence = self._refine_sequence_with_sentence_constraints(sequence, sentence)
        
        return refined_sequence
        
    def _refine_sequence_with_sentence_constraints(self, sequence: GeneratedSequence,
                                                 sentence: PatternSentence) -> GeneratedSequence:
        """Refine generated sequence to match sentence constraints"""
        
        # Ensure object types match sentence
        required_objects = sentence.objects
        if required_objects:
            sequence = self._ensure_object_types(sequence, required_objects)
            
        # Ensure operations match sentence
        required_operations = sentence.operations
        if required_operations:
            sequence = self._ensure_operations(sequence, required_operations)
            
        return sequence

    def _snap_frame_positions(self, frame: List[BaseGeometricObject]) -> List[BaseGeometricObject]:
        anchors = self.position_manager.anchor_points
        used = set()
        for s in frame:
            # Snap rotation to 45° multiples
            s.snap_rotation(45.0)
            # Snap to nearest unused anchor
            dists = [(i, abs(s.position.x - a.x) + abs(s.position.y - a.y)) for i, a in enumerate(anchors)]
            dists.sort(key=lambda x: x[1])
            for i, _ in dists:
                if i not in used:
                    s.position.x, s.position.y = anchors[i].x, anchors[i].y
                    used.add(i)
                    break
        return frame
        
    def _ensure_object_types(self, sequence: GeneratedSequence, 
                           required_objects: List[str]) -> GeneratedSequence:
        """Ensure sequence contains required object types"""
        
        # This is a simplified implementation
        # In practice, you'd reconstruct the sequence with proper objects
        
        return sequence
        
    def _ensure_operations(self, sequence: GeneratedSequence,
                         required_operations: List[str]) -> GeneratedSequence:
        """Ensure sequence uses required operations"""
        
        # Map operation words to operation types
        operation_mapping = {
            'rotate': PatternOperationType.ROTATION,
            'turn': PatternOperationType.ROTATION,
            'move': PatternOperationType.TRANSLATION,
            'translate': PatternOperationType.TRANSLATION,
            'scale': PatternOperationType.SCALING,
            'add': PatternOperationType.ADDITION,
            'remove': PatternOperationType.SUBTRACTION
        }
        
        # Ensure required operations are present
        # This is simplified - full implementation would regenerate with specific operations
        
        return sequence
        
    def _extract_question_and_answer(self, sequence: GeneratedSequence) -> Tuple[List[List[BaseGeometricObject]], List[BaseGeometricObject]]:
        """Extract question frames and answer from sequence"""
        
        if len(sequence.frames) < 2:
            raise ValueError("Sequence must have at least 2 frames")
            
        # Question frames are all but the last
        question_frames = sequence.frames[:-1]
        
        # Answer is the last frame
        answer_frame = sequence.frames[-1]
        
        return question_frames, answer_frame
        
    def _generate_intelligent_distractors(self, question_frames: List[List[BaseGeometricObject]],
                                        answer_frame: List[BaseGeometricObject],
                                        pattern_sentence: PatternSentence) -> List[List[BaseGeometricObject]]:
        """Generate intelligent distractor options"""
        
        distractors = []
        
        # Strategy 1: Apply wrong operations
        distractor1 = self._create_wrong_operation_distractor(question_frames, pattern_sentence)
        if distractor1:
            distractors.append(distractor1)
            
        # Strategy 2: Use wrong parameters
        distractor2 = self._create_wrong_parameter_distractor(question_frames, answer_frame)
        if distractor2:
            distractors.append(distractor2)
            
        # Strategy 3: Apply operations to wrong objects
        distractor3 = self._create_wrong_target_distractor(question_frames, pattern_sentence)
        if distractor3:
            distractors.append(distractor3)
            
        # Strategy 4: Random but plausible option (if needed)
        while len(distractors) < self.distractor_count:
            random_distractor = self._create_random_plausible_distractor(answer_frame)
            distractors.append(random_distractor)
            
        return distractors[:self.distractor_count]
        
    def _create_wrong_operation_distractor(self, question_frames: List[List[BaseGeometricObject]],
                                         pattern_sentence: PatternSentence) -> Optional[List[BaseGeometricObject]]:
        """Create distractor by applying wrong operation"""
        
        if not question_frames:
            return None
            
        # Start with last question frame
        last_frame = question_frames[-1]
        distractor_frame = [self._deep_copy_shape(shape) for shape in last_frame]
        
        # Apply a different operation than what's expected
        wrong_operations = [
            (PatternOperationType.ROTATION, {"angle": 45}),
            (PatternOperationType.TRANSLATION, {"dx": 0.5, "dy": 0}),
            (PatternOperationType.SCALING, {"factor": 1.2})
        ]
        
        op_type, params = random.choice(wrong_operations)
        
        # Apply wrong operation to first shape
        if distractor_frame:
            shape = distractor_frame[0]
            if op_type == PatternOperationType.ROTATION:
                shape.style.rotation += params["angle"]
            elif op_type == PatternOperationType.TRANSLATION:
                shape.position.x += params["dx"]
                shape.position.y += params.get("dy", 0)
            elif op_type == PatternOperationType.SCALING:
                shape.style.size *= params["factor"]
                
        return distractor_frame
        
    def _create_wrong_parameter_distractor(self, question_frames: List[List[BaseGeometricObject]],
                                         answer_frame: List[BaseGeometricObject]) -> Optional[List[BaseGeometricObject]]:
        """Create distractor with wrong parameters"""
        
        if not answer_frame:
            return None
            
        distractor_frame = [self._deep_copy_shape(shape) for shape in answer_frame]
        
        # Modify parameters slightly
        for shape in distractor_frame:
            modification = random.choice(['rotation', 'position', 'size'])
            
            if modification == 'rotation':
                shape.style.rotation += random.choice([-30, -15, 15, 30])
            elif modification == 'position':
                shape.position.x += random.uniform(-0.3, 0.3)
                shape.position.y += random.uniform(-0.3, 0.3)
            elif modification == 'size':
                shape.style.size *= random.uniform(0.8, 1.3)
                
        return distractor_frame
        
    def _create_wrong_target_distractor(self, question_frames: List[List[BaseGeometricObject]],
                                      pattern_sentence: PatternSentence) -> Optional[List[BaseGeometricObject]]:
        """Create distractor by applying operations to wrong objects"""
        
        if not question_frames:
            return None
            
        last_frame = question_frames[-1]
        distractor_frame = [self._deep_copy_shape(shape) for shape in last_frame]
        
        # Apply operation to wrong shape (if multiple shapes)
        if len(distractor_frame) > 1:
            # Randomly modify a different shape than expected
            shape_idx = random.randint(0, len(distractor_frame) - 1)
            shape = distractor_frame[shape_idx]
            
            # Apply random transformation
            transformations = [
                lambda s: setattr(s.style, 'rotation', s.style.rotation + 45),
                lambda s: setattr(s.style, 'size', s.style.size * 1.2),
                lambda s: setattr(s.style, 'fill_type', FillType.SOLID if s.style.fill_type == FillType.NONE else FillType.NONE)
            ]
            
            random.choice(transformations)(shape)
            
        return distractor_frame
        
    def _create_random_plausible_distractor(self, answer_frame: List[BaseGeometricObject]) -> List[BaseGeometricObject]:
        """Create random but plausible distractor"""
        
        if not answer_frame:
            # Create a simple random frame
            shape = self.factory.create_circle(0, 0)
            return [shape]
            
        distractor_frame = [self._deep_copy_shape(shape) for shape in answer_frame]
        
        # Apply multiple random modifications
        for _ in range(random.randint(1, 3)):
            if distractor_frame:
                shape = random.choice(distractor_frame)
                
                modification = random.choice(['rotation', 'position', 'size', 'fill'])
                
                if modification == 'rotation':
                    shape.style.rotation = random.uniform(0, 360)
                elif modification == 'position':
                    shape.position.x += random.uniform(-1, 1)
                    shape.position.y += random.uniform(-1, 1)
                elif modification == 'size':
                    shape.style.size = random.uniform(0.5, 2.0)
                elif modification == 'fill':
                    shape.style.fill_type = random.choice(list(FillType))
                    
        return distractor_frame
        
    def _validate_question_quality(self, question_frames: List[List[BaseGeometricObject]],
                                 answer_frame: List[BaseGeometricObject],
                                 distractors: List[List[BaseGeometricObject]],
                                 pattern_sentence: PatternSentence) -> ValidationResult:
        """Validate the quality of generated question"""
        
        issues = []
        recommendations = []
        confidence_score = 1.0
        
        # Check 1: Answer is unique
        if not self._is_answer_unique(answer_frame, distractors):
            issues.append("Answer is not unique among options")
            confidence_score *= 0.5
            
        # Check 2: Pattern is clear and consistent
        pattern_consistency = self._check_pattern_consistency(question_frames)
        if pattern_consistency < 0.7:
            issues.append("Pattern is not sufficiently consistent")
            confidence_score *= 0.7
            
        # Check 3: Complexity is appropriate
        complexity_score = self.complexity_analyzer.calculate_complexity_score(
            answer_frame, [op for op in pattern_sentence.operations]
        )
        
        if complexity_score > 80:
            issues.append("Question complexity is too high")
            recommendations.append("Simplify operations or reduce object count")
            confidence_score *= 0.8
            
        # Check 4: Objects are visually distinct
        visual_distinctness = self._check_visual_distinctness(question_frames + [answer_frame] + distractors)
        if visual_distinctness < 0.6:
            issues.append("Objects are not visually distinct enough")
            confidence_score *= 0.8
            
        # Check 5: No confusing overlaps
        has_overlaps = self._check_for_confusing_overlaps(question_frames + [answer_frame])
        if has_overlaps:
            issues.append("Shapes have confusing overlaps")
            recommendations.append("Adjust positioning to avoid overlaps")
            confidence_score *= 0.9
            
        is_valid = confidence_score > 0.5 and len(issues) <= 2
        
        return ValidationResult(
            is_valid=is_valid,
            confidence_score=confidence_score,
            issues=issues,
            recommendations=recommendations
        )
        
    def _is_answer_unique(self, answer_frame: List[BaseGeometricObject],
                         distractors: List[List[BaseGeometricObject]]) -> bool:
        """Check if answer is unique among distractors"""
        
        for distractor in distractors:
            if self._frames_are_similar(answer_frame, distractor, threshold=0.1):
                return False
                
        return True
        
    def _frames_are_similar(self, frame1: List[BaseGeometricObject],
                           frame2: List[BaseGeometricObject], threshold: float = 0.1) -> bool:
        """Check if two frames are visually similar"""
        
        if len(frame1) != len(frame2):
            return False
            
        # Simple similarity check based on positions and types
        for shape1, shape2 in zip(frame1, frame2):
            if type(shape1) != type(shape2):
                return False
                
            pos_diff = abs(shape1.position.x - shape2.position.x) + abs(shape1.position.y - shape2.position.y)
            if pos_diff > threshold:
                return False
                
        return True
        
    def _check_pattern_consistency(self, frames: List[List[BaseGeometricObject]]) -> float:
        """Check consistency of pattern across frames"""
        
        if len(frames) < 2:
            return 1.0
            
        # Simple consistency check - compare adjacent frames
        consistency_scores = []
        
        for i in range(len(frames) - 1):
            frame1, frame2 = frames[i], frames[i + 1]
            
            if len(frame1) == len(frame2):
                # Count consistent transformations
                consistent_transformations = 0
                total_comparisons = len(frame1)
                
                for shape1, shape2 in zip(frame1, frame2):
                    if type(shape1) == type(shape2):
                        consistent_transformations += 1
                        
                if total_comparisons > 0:
                    score = consistent_transformations / total_comparisons
                    consistency_scores.append(score)
                    
        return sum(consistency_scores) / len(consistency_scores) if consistency_scores else 0.5
        
    def _check_visual_distinctness(self, all_frames: List[List[BaseGeometricObject]]) -> float:
        """Check visual distinctness of options"""
        
        # Simple check - ensure frames are not too similar
        distinct_pairs = 0
        total_pairs = 0
        
        for i in range(len(all_frames)):
            for j in range(i + 1, len(all_frames)):
                if not self._frames_are_similar(all_frames[i], all_frames[j], threshold=0.3):
                    distinct_pairs += 1
                total_pairs += 1
                
        return distinct_pairs / total_pairs if total_pairs > 0 else 1.0
        
    def _check_for_confusing_overlaps(self, frames: List[List[BaseGeometricObject]]) -> bool:
        """Check for confusing overlaps between shapes"""
        
        for frame in frames:
            for i, shape1 in enumerate(frame):
                for j, shape2 in enumerate(frame[i + 1:], i + 1):
                    distance = np.sqrt((shape1.position.x - shape2.position.x)**2 + 
                                     (shape1.position.y - shape2.position.y)**2)
                    
                    # Check if shapes are too close (potential confusion)
                    min_distance = 0.3
                    if distance < min_distance:
                        return True
                        
        return False
        
    def _generate_comprehensive_explanation(self, pattern_sentence: PatternSentence,
                                          sequence: GeneratedSequence) -> Tuple[str, str]:
        """Generate comprehensive explanations in both languages"""
        
        # Combine sentence-based and sequence-based explanations
        explanation_en = f"Pattern: {pattern_sentence.raw_sentence.capitalize()}. "
        explanation_en += sequence.explanation_en
        
        # Simplified Nepali explanation (in practice, would be properly translated)
        explanation_np = sequence.explanation_np
        
        return explanation_en, explanation_np
        
    def _generate_fallback_question(self, difficulty: DifficultyLevel, 
                                  frame_count: int) -> QuestionSpecification:
        """Generate fallback question when systematic generation fails"""
        
        # Use basic dynamic generation as fallback
        sequence = self.dynamic_generator.generate_sequence(difficulty, frame_count)
        question_frames, answer_frame = self._extract_question_and_answer(sequence)
        
        # Create simple distractors
        distractors = []
        for _ in range(self.distractor_count):
            distractor = self._create_random_plausible_distractor(answer_frame)
            distractors.append(distractor)
            
        # Create basic pattern sentence
        fallback_sentence = PatternSentence(
            raw_sentence="Basic pattern sequence",
            parsed_structure={},
            objects=[],
            operations=[],
            constraints=[],
            complexity_score=25.0
        )
        
        return QuestionSpecification(
            difficulty=difficulty,
            pattern_sentence=fallback_sentence,
            generated_sequence=sequence,
            question_frames=question_frames,
            answer_frame=answer_frame,
            distractor_frames=distractors,
            complexity_score=25.0,
            explanation_en=sequence.explanation_en,
            explanation_np=sequence.explanation_np
        )
        
    def _infer_difficulty_from_sentence(self, sentence: PatternSentence) -> DifficultyLevel:
        """Infer difficulty level from sentence complexity"""
        
        complexity = sentence.complexity_score
        
        if complexity < 20:
            return DifficultyLevel.EASY
        elif complexity < 40:
            return DifficultyLevel.MEDIUM
        elif complexity < 70:
            return DifficultyLevel.HARD
        else:
            return DifficultyLevel.EXPERT
            
    def _deep_copy_shape(self, shape: BaseGeometricObject) -> BaseGeometricObject:
        """Create a deep copy of a shape"""
        
        # Get shape type and properties
        shape_type = type(shape).__name__.lower().replace('object', '')
        
        kwargs = {
            'fill_type': shape.style.fill_type,
            'color': shape.style.color,
            'size': shape.style.size,
            'rotation': shape.style.rotation
        }
        
        # Create new shape of same type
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

# Example usage and testing
if __name__ == "__main__":
    generator = EnhancedQuestionGenerator()
    
    print("Enhanced Question Generation System initialized!")
    print("=" * 60)
    
    # Test question generation for each difficulty
    for difficulty in DifficultyLevel:
        print(f"\n--- {difficulty.value.upper()} DIFFICULTY ---")
        
        try:
            question = generator.generate_systematic_question(difficulty)
            
            print(f"Pattern sentence: {question.pattern_sentence.raw_sentence}")
            print(f"Question frames: {len(question.question_frames)}")
            print(f"Answer frame: {len(question.answer_frame)} objects")
            print(f"Distractors: {len(question.distractor_frames)}")
            print(f"Complexity: {question.complexity_score:.2f}")
            print(f"Explanation: {question.explanation_en}")
            
        except Exception as e:
            print(f"Error generating {difficulty.value}: {e}")
    
    print("\n✅ Enhanced Question Generation System test completed!")
