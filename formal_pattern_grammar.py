"""
Formal Pattern Grammar System
============================

This module defines a formal grammar for describing and generating figure series
patterns with mathematical precision and linguistic structure.

Implements a context-free grammar for pattern specification language.
"""

import re
import random
from typing import List, Dict, Tuple, Any, Optional, Union, Set
from dataclasses import dataclass, field
from enum import Enum
import itertools
from abc import ABC, abstractmethod

from dynamic_pattern_system import DynamicPatternGenerator, PatternOperationType, DifficultyLevel
from shape_interaction_system import ShapeAlgebra, InteractionType

class GrammarElement(Enum):
    """Basic elements of the pattern grammar"""
    OBJECT = "object"               # Shape objects
    COUNT = "count"                 # Numeric quantities
    OPERATION = "operation"         # Transformations
    PROPERTY = "property"           # Shape properties
    POSITION = "position"           # Spatial locations
    SEQUENCE = "sequence"           # Temporal ordering
    CONDITION = "condition"         # Logical conditions

@dataclass
class GrammarRule:
    """A single grammar production rule"""
    left_side: str                  # Non-terminal symbol
    right_side: List[str]           # Production (terminals and non-terminals)
    probability: float = 1.0        # Selection probability
    constraints: Dict[str, Any] = field(default_factory=dict)

@dataclass
class PatternSentence:
    """A complete pattern description sentence"""
    raw_sentence: str
    parsed_structure: Dict[str, Any]
    objects: List[str]
    operations: List[str]
    constraints: List[str]
    complexity_score: float

class PatternGrammar:
    """Formal grammar for pattern generation language"""
    
    def __init__(self):
        self.rules = self._initialize_grammar_rules()
        self.vocabulary = self._initialize_vocabulary()
        self.complexity_weights = self._initialize_complexity_weights()
        
    def _initialize_grammar_rules(self) -> Dict[str, List[GrammarRule]]:
        """Initialize the formal grammar rules"""
        rules = {}
        
        # Root pattern sentence structure
        rules["PATTERN"] = [
            GrammarRule("PATTERN", ["TAKE", "OBJECT_SET", "AND", "APPLY", "OPERATION_SET"]),
            GrammarRule("PATTERN", ["OBJECT_SET", "UNDERGOES", "OPERATION_SET"]),
            GrammarRule("PATTERN", ["IN_SEQUENCE", "OBJECT_SET", "OPERATION_SET"])
        ]
        
        # Object set definitions
        rules["OBJECT_SET"] = [
            GrammarRule("OBJECT_SET", ["COUNT", "SHAPES", "SHAPE_LIST"]),
            GrammarRule("OBJECT_SET", ["SHAPE_LIST", "POSITIONED", "POSITION_SPEC"]),
            GrammarRule("OBJECT_SET", ["SHAPE_LIST", "WITH", "PROPERTY_LIST"])
        ]
        
        # Shape specifications
        rules["SHAPE_LIST"] = [
            GrammarRule("SHAPE_LIST", ["SHAPE"]),
            GrammarRule("SHAPE_LIST", ["SHAPE", "AND", "SHAPE"]),
            GrammarRule("SHAPE_LIST", ["SHAPE", "COMMA", "SHAPE", "AND", "SHAPE"])
        ]
        
        rules["SHAPE"] = [
            GrammarRule("SHAPE", ["circle"], probability=0.25),
            GrammarRule("SHAPE", ["triangle"], probability=0.25),
            GrammarRule("SHAPE", ["rectangle"], probability=0.20),
            GrammarRule("SHAPE", ["star"], probability=0.15),
            GrammarRule("SHAPE", ["pentagon"], probability=0.10),
            GrammarRule("SHAPE", ["arrow"], probability=0.05)
        ]
        
        # Operation specifications
        rules["OPERATION_SET"] = [
            GrammarRule("OPERATION_SET", ["OPERATION"]),
            GrammarRule("OPERATION_SET", ["OPERATION", "AND", "OPERATION"]),
            GrammarRule("OPERATION_SET", ["OPERATION", "TO", "TARGET", "AND", "OPERATION", "TO", "TARGET"])
        ]
        
        rules["OPERATION"] = [
            GrammarRule("OPERATION", ["ROTATION", "BY", "ANGLE"], probability=0.3),
            GrammarRule("OPERATION", ["TRANSLATION", "IN", "DIRECTION"], probability=0.25),
            GrammarRule("OPERATION", ["SCALING", "BY", "FACTOR"], probability=0.15),
            GrammarRule("OPERATION", ["FILL_CHANGE", "TO", "FILL_TYPE"], probability=0.15),
            GrammarRule("OPERATION", ["ADDITION", "OF", "NEW_OBJECT"], probability=0.10),
            GrammarRule("OPERATION", ["ALTERNATE", "PROPERTY"], probability=0.05),
            GrammarRule("OPERATION", ["SNAP", "ROTATION"], probability=0.05),
            GrammarRule("OPERATION", ["SNAP", "POSITION"], probability=0.05)
        ]
        
        # Specific operation types
        rules["ROTATION"] = [
            GrammarRule("ROTATION", ["rotate"], probability=0.6),
            GrammarRule("ROTATION", ["turn"], probability=0.4)
        ]
        
        rules["ANGLE"] = [
            GrammarRule("ANGLE", ["45", "degrees"], probability=0.3),
            GrammarRule("ANGLE", ["90", "degrees"], probability=0.4),
            GrammarRule("ANGLE", ["30", "degrees"], probability=0.2),
            GrammarRule("ANGLE", ["60", "degrees"], probability=0.1)
        ]
        
        rules["TRANSLATION"] = [
            GrammarRule("TRANSLATION", ["move"], probability=0.5),
            GrammarRule("TRANSLATION", ["translate"], probability=0.3),
            GrammarRule("TRANSLATION", ["shift"], probability=0.2)
        ]
        
        rules["DIRECTION"] = [
            GrammarRule("DIRECTION", ["right"], probability=0.3),
            GrammarRule("DIRECTION", ["left"], probability=0.3),
            GrammarRule("DIRECTION", ["up"], probability=0.2),
            GrammarRule("DIRECTION", ["down"], probability=0.2)
        ]
        
        # Position specifications
        rules["POSITION_SPEC"] = [
            GrammarRule("POSITION_SPEC", ["IN", "GRID_PATTERN"]),
            GrammarRule("POSITION_SPEC", ["AT", "COORDINATES"]),
            GrammarRule("POSITION_SPEC", ["WITH", "SPACING", "DISTANCE"])
        ]
        
        rules["GRID_PATTERN"] = [
            GrammarRule("GRID_PATTERN", ["grid"], probability=0.4),
            GrammarRule("GRID_PATTERN", ["line"], probability=0.3),
            GrammarRule("GRID_PATTERN", ["circle_arrangement"], probability=0.2),
            GrammarRule("GRID_PATTERN", ["random_positions"], probability=0.1)
        ]
        
        # Property specifications
        rules["PROPERTY_LIST"] = [
            GrammarRule("PROPERTY_LIST", ["PROPERTY"]),
            GrammarRule("PROPERTY_LIST", ["PROPERTY", "AND", "PROPERTY"])
        ]
        
        rules["PROPERTY"] = [
            GrammarRule("PROPERTY", ["FILL_TYPE"], probability=0.4),
            GrammarRule("PROPERTY", ["COLOR"], probability=0.3),
            GrammarRule("PROPERTY", ["SIZE"], probability=0.3)
        ]
        
        rules["FILL_TYPE"] = [
            GrammarRule("FILL_TYPE", ["solid"], probability=0.3),
            GrammarRule("FILL_TYPE", ["empty"], probability=0.3),
            GrammarRule("FILL_TYPE", ["hatched"], probability=0.2),
            GrammarRule("FILL_TYPE", ["dotted"], probability=0.2)
        ]
        
        # Terminals and connectors
        rules["COUNT"] = [
            GrammarRule("COUNT", ["1"], probability=0.3),
            GrammarRule("COUNT", ["2"], probability=0.3),
            GrammarRule("COUNT", ["3"], probability=0.25),
            GrammarRule("COUNT", ["4"], probability=0.15)
        ]
        
        return rules
        
    def _initialize_vocabulary(self) -> Dict[str, List[str]]:
        """Initialize vocabulary for pattern descriptions"""
        return {
            "connectors": ["and", "with", "to", "by", "in", "at", "of"],
            "quantifiers": ["one", "two", "three", "four", "each", "every", "all"],
            "spatial": ["above", "below", "beside", "inside", "outside", "center"],
            "temporal": ["first", "next", "then", "finally", "sequence", "step"],
            "properties": ["large", "small", "thick", "thin", "bright", "dark"]
        }
        
    def _initialize_complexity_weights(self) -> Dict[str, float]:
        """Initialize complexity scoring weights"""
        return {
            "object_count": 2.0,        # More objects = higher complexity
            "operation_count": 3.0,     # More operations = higher complexity  
            "property_variations": 1.5,  # Property changes add complexity
            "spatial_complexity": 2.5,  # Non-grid arrangements are complex
            "interaction_complexity": 4.0  # Shape interactions are most complex
        }

class PatternSentenceGenerator:
    """Generates pattern description sentences using formal grammar"""
    
    def __init__(self):
        self.grammar = PatternGrammar()
        self.dynamic_generator = DynamicPatternGenerator()
        
    def generate_pattern_sentence(self, difficulty: DifficultyLevel = DifficultyLevel.EASY,
                                max_complexity: float = 50.0) -> PatternSentence:
        """Generate a pattern sentence with specified difficulty"""
        
        attempts = 0
        max_attempts = 20
        
        while attempts < max_attempts:
            sentence = self._generate_sentence_from_grammar("PATTERN")
            parsed = self._parse_sentence(sentence)
            complexity = self._calculate_sentence_complexity(parsed)
            
            # Check if complexity matches difficulty
            if self._complexity_matches_difficulty(complexity, difficulty, max_complexity):
                return PatternSentence(
                    raw_sentence=sentence,
                    parsed_structure=parsed,
                    objects=parsed.get("objects", []),
                    operations=parsed.get("operations", []),
                    constraints=parsed.get("constraints", []),
                    complexity_score=complexity
                )
                
            attempts += 1
            
        # Fallback: return best attempt
        sentence = self._generate_sentence_from_grammar("PATTERN")
        parsed = self._parse_sentence(sentence)
        complexity = self._calculate_sentence_complexity(parsed)
        
        return PatternSentence(
            raw_sentence=sentence,
            parsed_structure=parsed,
            objects=parsed.get("objects", []),
            operations=parsed.get("operations", []),
            constraints=parsed.get("constraints", []),
            complexity_score=complexity
        )
        
    def _generate_sentence_from_grammar(self, start_symbol: str) -> str:
        """Generate sentence using grammar rules recursively"""
        
        # Check if it's a terminal symbol
        if start_symbol.islower() or start_symbol.isdigit():
            return start_symbol
            
        # Find applicable rules
        applicable_rules = self.grammar.rules.get(start_symbol, [])
        if not applicable_rules:
            return start_symbol.lower()
            
        # Select rule based on probability
        rule = self._select_rule_by_probability(applicable_rules)
        
        # Generate each part of the rule
        parts = []
        for symbol in rule.right_side:
            part = self._generate_sentence_from_grammar(symbol)
            parts.append(part)
            
        return " ".join(parts)
        
    def _select_rule_by_probability(self, rules: List[GrammarRule]) -> GrammarRule:
        """Select a rule based on probability weights"""
        total_prob = sum(rule.probability for rule in rules)
        
        if total_prob == 0:
            return random.choice(rules)
            
        # Normalize probabilities
        normalized_probs = [rule.probability / total_prob for rule in rules]
        
        # Weighted random selection
        return random.choices(rules, weights=normalized_probs)[0]
        
    def _parse_sentence(self, sentence: str) -> Dict[str, Any]:
        """Parse generated sentence to extract structure"""
        
        # Simple parsing - in practice, you'd use a proper parser
        words = sentence.lower().split()
        
        parsed = {
            "objects": [],
            "operations": [],
            "constraints": [],
            "counts": [],
            "properties": []
        }
        
        # Extract shapes
        shapes = ["circle", "triangle", "rectangle", "star", "pentagon", "arrow"]
        for word in words:
            if word in shapes:
                parsed["objects"].append(word)
                
        # Extract operations
        operations = ["rotate", "turn", "move", "translate", "shift", "scale", "add", "remove"]
        for word in words:
            if word in operations:
                parsed["operations"].append(word)
                
        # Extract numbers
        for word in words:
            if word.isdigit():
                parsed["counts"].append(int(word))
                
        # Extract properties
        properties = ["solid", "empty", "hatched", "dotted", "large", "small"]
        for word in words:
            if word in properties:
                parsed["properties"].append(word)
                
        return parsed
        
    def _calculate_sentence_complexity(self, parsed: Dict[str, Any]) -> float:
        """Calculate complexity score for parsed sentence"""
        weights = self.grammar.complexity_weights
        
        complexity = 0.0
        
        # Object complexity
        object_count = len(parsed.get("objects", []))
        complexity += object_count * weights["object_count"]
        
        # Operation complexity
        operation_count = len(parsed.get("operations", []))
        complexity += operation_count * weights["operation_count"]
        
        # Property variation complexity
        property_count = len(parsed.get("properties", []))
        complexity += property_count * weights["property_variations"]
        
        # Interaction complexity (multiple objects + multiple operations)
        if object_count > 1 and operation_count > 1:
            complexity += weights["interaction_complexity"]
            
        return complexity
        
    def _complexity_matches_difficulty(self, complexity: float, 
                                     difficulty: DifficultyLevel,
                                     max_complexity: float) -> bool:
        """Check if complexity matches target difficulty"""
        
        # Define complexity ranges for each difficulty
        ranges = {
            DifficultyLevel.EASY: (5, 25),
            DifficultyLevel.MEDIUM: (20, 50),
            DifficultyLevel.HARD: (45, 80),
            DifficultyLevel.EXPERT: (75, 100)
        }
        
        min_complexity, target_max = ranges.get(difficulty, (5, 25))
        actual_max = min(target_max, max_complexity)
        
        return min_complexity <= complexity <= actual_max

class AdvancedPatternTemplates:
    """Advanced pattern templates using formal grammar"""
    
    def __init__(self):
        self.sentence_generator = PatternSentenceGenerator()
        self.dynamic_generator = DynamicPatternGenerator()
        
    def generate_advanced_templates(self, difficulty: DifficultyLevel,
                                  count: int = 10) -> List[PatternSentence]:
        """Generate multiple advanced pattern templates"""
        
        templates = []
        for _ in range(count):
            sentence = self.sentence_generator.generate_pattern_sentence(difficulty)
            templates.append(sentence)
            
        # Sort by complexity for better selection
        templates.sort(key=lambda x: x.complexity_score)
        
        return templates
        
    def create_template_variations(self, base_sentence: PatternSentence,
                                 variation_count: int = 5) -> List[PatternSentence]:
        """Create variations of a base template"""
        
        variations = [base_sentence]
        
        for _ in range(variation_count - 1):
            # Create variation by modifying parameters
            varied = self._create_sentence_variation(base_sentence)
            variations.append(varied)
            
        return variations
        
    def _create_sentence_variation(self, base: PatternSentence) -> PatternSentence:
        """Create a variation of existing sentence"""
        
        # Simple variation: change some parameters
        varied_sentence = base.raw_sentence
        
        # Change numbers
        varied_sentence = re.sub(r'\b\d+\b', lambda m: str(random.randint(1, 4)), varied_sentence)
        
        # Change shapes occasionally
        shapes = ["circle", "triangle", "rectangle", "star"]
        for shape in shapes:
            if shape in varied_sentence and random.random() < 0.3:
                new_shape = random.choice([s for s in shapes if s != shape])
                varied_sentence = varied_sentence.replace(shape, new_shape, 1)
                
        # Parse the varied sentence
        parsed = self.sentence_generator._parse_sentence(varied_sentence)
        complexity = self.sentence_generator._calculate_sentence_complexity(parsed)
        
        return PatternSentence(
            raw_sentence=varied_sentence,
            parsed_structure=parsed,
            objects=parsed.get("objects", []),
            operations=parsed.get("operations", []),
            constraints=parsed.get("constraints", []),
            complexity_score=complexity
        )

# Example usage and testing
if __name__ == "__main__":
    generator = PatternSentenceGenerator()
    advanced_templates = AdvancedPatternTemplates()
    
    print("Formal Pattern Grammar System initialized!")
    print("=" * 60)
    
    # Test sentence generation for each difficulty
    for difficulty in DifficultyLevel:
        print(f"\n--- {difficulty.value.upper()} DIFFICULTY ---")
        
        try:
            sentence = generator.generate_pattern_sentence(difficulty)
            print(f"Raw sentence: {sentence.raw_sentence}")
            print(f"Objects: {sentence.objects}")
            print(f"Operations: {sentence.operations}")
            print(f"Complexity: {sentence.complexity_score:.2f}")
            
            # Generate variations
            variations = advanced_templates.create_template_variations(sentence, 3)
            print(f"Generated {len(variations)} variations")
            
        except Exception as e:
            print(f"Error generating {difficulty.value}: {e}")
    
    # Test advanced template generation
    print(f"\n--- ADVANCED TEMPLATE GENERATION ---")
    templates = advanced_templates.generate_advanced_templates(DifficultyLevel.MEDIUM, 5)
    
    for i, template in enumerate(templates, 1):
        print(f"{i}. {template.raw_sentence} (complexity: {template.complexity_score:.1f})")
    
    print("\n✅ Formal Pattern Grammar System test completed!")
