"""
Figure Renderer and Interactive Visualization System
==================================================

This module handles rendering of figure series with interactive capabilities
and dynamic animations to show pattern progressions.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np
from typing import List, Dict, Tuple, Any, Optional, Callable
import time

from geometric_objects import BaseGeometricObject, Position
from pattern_algorithms import FigureFrame, PatternRule, PatternType

class InteractiveRenderer:
    """Handles interactive rendering of figure series"""
    
    def __init__(self, figsize: Tuple[int, int] = (12, 8)):
        self.figsize = figsize
        self.fig = None
        self.axes = None
        self.click_callback = None
        self.hover_callback = None
        self.selected_object = None
        self.animation = None
        
    def setup_figure(self, rows: int, cols: int) -> None:
        """Setup matplotlib figure with subplots"""
        self.fig, self.axes = plt.subplots(rows, cols, figsize=self.figsize)
        if rows == 1 and cols == 1:
            self.axes = [self.axes]
        elif rows == 1 or cols == 1:
            self.axes = self.axes.flatten()
        else:
            self.axes = self.axes.flatten()
            
        # Setup event handlers
        self.fig.canvas.mpl_connect('button_press_event', self._on_click)
        self.fig.canvas.mpl_connect('motion_notify_event', self._on_hover)
        
        # Configure axes
        for ax in self.axes:
            ax.set_xlim(-3, 3)
            ax.set_ylim(-3, 3)
            ax.set_aspect('equal')
            ax.grid(True, alpha=0.3)
            ax.set_xlabel('')
            ax.set_ylabel('')
            
    def render_figure_series(self, frames: List[FigureFrame], titles: List[str] = None) -> None:
        """Render a series of figure frames"""
        if not self.axes:
            self.setup_figure(1, len(frames))
            
        for i, frame in enumerate(frames):
            if i < len(self.axes):
                ax = self.axes[i]
                ax.clear()
                ax.set_xlim(-3, 3)
                ax.set_ylim(-3, 3)
                ax.set_aspect('equal')
                ax.grid(True, alpha=0.3)
                
                # Render all objects in frame
                for obj in frame.objects:
                    obj.render(ax)
                    
                # Set title
                if titles and i < len(titles):
                    ax.set_title(titles[i], fontsize=12, fontweight='bold')
                else:
                    ax.set_title(f'Frame {frame.frame_number}', fontsize=10)
                    
        plt.tight_layout()
        
    def render_question_with_options(self, question_data: Dict[str, Any]) -> None:
        """Render question frames and multiple choice options"""
        frames = question_data['frames']
        options = question_data['options']
        
        # Calculate layout
        num_frames = len(frames)
        num_options = len(options)
        total_subplots = num_frames + 1 + num_options  # frames + question mark + options
        
        cols = min(6, total_subplots)
        rows = (total_subplots + cols - 1) // cols
        
        self.setup_figure(rows, cols)
        
        # Render problem frames
        frame_titles = [f"Frame {i+1}" for i in range(num_frames)]
        for i, frame in enumerate(frames):
            self._render_single_frame(frame, self.axes[i], frame_titles[i])
            
        # Render question mark
        question_ax = self.axes[num_frames]
        question_ax.clear()
        question_ax.set_xlim(-3, 3)
        question_ax.set_ylim(-3, 3)
        question_ax.set_aspect('equal')
        question_ax.text(0, 0, '?', fontsize=60, ha='center', va='center', 
                        fontweight='bold', color='red')
        question_ax.set_title('Next Frame?', fontsize=12, fontweight='bold')
        question_ax.grid(True, alpha=0.3)
        
        # Render options
        for i, option in enumerate(options):
            option_ax = self.axes[num_frames + 1 + i]
            option_label = chr(65 + i)  # A, B, C, D
            self._render_single_frame(option, option_ax, f"Option {option_label}")
            
            # Add click handler for options
            option_ax.option_index = i
            
        plt.tight_layout()
        
    def _render_single_frame(self, frame: FigureFrame, ax, title: str) -> None:
        """Render a single frame on given axis"""
        ax.clear()
        ax.set_xlim(-3, 3)
        ax.set_ylim(-3, 3)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        
        for obj in frame.objects:
            obj.render(ax)
            
        ax.set_title(title, fontsize=10)
        
    def animate_pattern_progression(self, frames: List[FigureFrame], 
                                  pattern_rules: List[PatternRule],
                                  interval: int = 1000) -> None:
        """Animate the progression showing how pattern develops"""
        if not self.axes:
            self.setup_figure(1, 4)
            
        def animate(frame_idx):
            if frame_idx < len(frames):
                # Clear all axes
                for ax in self.axes:
                    ax.clear()
                    ax.set_xlim(-3, 3)
                    ax.set_ylim(-3, 3)
                    ax.set_aspect('equal')
                    ax.grid(True, alpha=0.3)
                
                # Show progression up to current frame
                for i in range(min(frame_idx + 1, len(self.axes))):
                    if i < len(frames):
                        self._render_single_frame(frames[i], self.axes[i], f"Step {i+1}")
                        
                        # Add pattern explanation for current step
                        if i > 0 and pattern_rules:
                            rule_text = pattern_rules[0].description_en
                            self.axes[i].text(0, -2.5, rule_text, ha='center', 
                                            fontsize=8, bbox=dict(boxstyle="round,pad=0.3", 
                                            facecolor='yellow', alpha=0.7))
                
                plt.tight_layout()
                
        self.animation = FuncAnimation(self.fig, animate, frames=len(frames) + 1,
                                     interval=interval, repeat=True, blit=False)
        
    def add_step_by_step_explanation(self, frames: List[FigureFrame], 
                                   pattern_rules: List[PatternRule]) -> None:
        """Add interactive step-by-step explanation"""
        if not self.axes:
            self.setup_figure(2, 2)
            
        # Create explanation text
        explanation_text = []
        for rule in pattern_rules:
            explanation_text.append(f"• {rule.description_en}")
            explanation_text.append(f"• {rule.description_np}")
            
        # Add text box for explanations
        explanation_ax = self.axes[-1]
        explanation_ax.clear()
        explanation_ax.set_xlim(0, 1)
        explanation_ax.set_ylim(0, 1)
        explanation_ax.axis('off')
        
        full_text = "\n".join(explanation_text)
        explanation_ax.text(0.05, 0.95, "Pattern Explanation:", 
                          fontsize=12, fontweight='bold', 
                          transform=explanation_ax.transAxes, va='top')
        explanation_ax.text(0.05, 0.85, full_text, 
                          fontsize=10, transform=explanation_ax.transAxes, 
                          va='top', wrap=True)
                          
    def highlight_pattern_elements(self, frames: List[FigureFrame], 
                                 pattern_type: PatternType) -> None:
        """Highlight elements that change according to pattern"""
        if pattern_type == PatternType.ROTATION:
            self._highlight_rotation_elements(frames)
        elif pattern_type == PatternType.MOVEMENT:
            self._highlight_movement_elements(frames)
        elif pattern_type == PatternType.ADDITION:
            self._highlight_addition_elements(frames)
        # Add more pattern-specific highlighting as needed
            
    def _highlight_rotation_elements(self, frames: List[FigureFrame]) -> None:
        """Highlight rotation by showing rotation axis and arrows"""
        for i, frame in enumerate(frames):
            if i < len(self.axes):
                ax = self.axes[i]
                
                # Add rotation center point
                center_dot = plt.Circle((0, 0), 0.05, color='red', zorder=10)
                ax.add_patch(center_dot)
                
                # Add rotation arrow if not first frame
                if i > 0:
                    # Calculate arrow to show rotation direction
                    arrow = patches.FancyArrowPatch((0.8, 0.8), (0.5, 1.1),
                                                  arrowstyle='->', 
                                                  color='red', linewidth=2,
                                                  mutation_scale=20)
                    ax.add_patch(arrow)
                    
    def _highlight_movement_elements(self, frames: List[FigureFrame]) -> None:
        """Highlight movement by showing trajectory"""
        if len(frames) < 2:
            return
            
        # Calculate movement trajectory
        positions = []
        for frame in frames:
            if frame.objects:
                pos = frame.objects[0].position
                positions.append((pos.x, pos.y))
                
        # Draw trajectory line
        if len(positions) >= 2:
            for i, ax in enumerate(self.axes[:len(frames)]):
                if i > 0:
                    # Draw line from previous to current position
                    x_vals = [positions[i-1][0], positions[i][0]]
                    y_vals = [positions[i-1][1], positions[i][1]]
                    ax.plot(x_vals, y_vals, 'r--', linewidth=2, alpha=0.7)
                    
                    # Add arrow
                    arrow = patches.FancyArrowPatch(positions[i-1], positions[i],
                                                  arrowstyle='->', 
                                                  color='red', linewidth=2,
                                                  mutation_scale=15)
                    ax.add_patch(arrow)
                    
    def _highlight_addition_elements(self, frames: List[FigureFrame]) -> None:
        """Highlight addition by marking new elements"""
        for i, frame in enumerate(frames):
            if i < len(self.axes) and i > 0:
                ax = self.axes[i]
                
                # Find new objects (assuming they're added at the end)
                prev_count = len(frames[i-1].objects) if i > 0 else 0
                curr_count = len(frame.objects)
                
                if curr_count > prev_count:
                    # Highlight new objects
                    for j in range(prev_count, curr_count):
                        if j < len(frame.objects):
                            obj = frame.objects[j]
                            # Add highlight circle around new object
                            highlight = plt.Circle((obj.position.x, obj.position.y), 
                                                 0.3, fill=False, 
                                                 edgecolor='red', linewidth=3,
                                                 linestyle='--')
                            ax.add_patch(highlight)
                            
    def _on_click(self, event):
        """Handle mouse click events"""
        if event.inaxes and self.click_callback:
            # Check if click is on an option
            if hasattr(event.inaxes, 'option_index'):
                self.click_callback('option_selected', event.inaxes.option_index)
            else:
                self.click_callback('figure_clicked', (event.xdata, event.ydata))
                
    def _on_hover(self, event):
        """Handle mouse hover events"""
        if event.inaxes and self.hover_callback:
            self.hover_callback(event.xdata, event.ydata)
            
    def set_click_callback(self, callback: Callable):
        """Set callback for click events"""
        self.click_callback = callback
        
    def set_hover_callback(self, callback: Callable):
        """Set callback for hover events"""
        self.hover_callback = callback
        
    def show(self):
        """Display the figure"""
        if self.fig:
            plt.show()
            
    def save_figure(self, filename: str, dpi: int = 300):
        """Save the current figure"""
        if self.fig:
            self.fig.savefig(filename, dpi=dpi, bbox_inches='tight')
            
    def clear(self):
        """Clear the current figure"""
        if self.fig:
            plt.close(self.fig)
            self.fig = None
            self.axes = None

class DynamicPatternVisualizer:
    """Creates dynamic visualizations showing pattern evolution"""
    
    def __init__(self):
        self.renderer = InteractiveRenderer()
        
    def create_step_by_step_tutorial(self, pattern_type: PatternType) -> Dict[str, Any]:
        """Create step-by-step tutorial for a pattern type"""
        from pattern_algorithms import QuestionGenerator
        
        generator = QuestionGenerator()
        question = generator.generate_question(pattern_type, "easy")
        
        tutorial_steps = []
        
        # Step 1: Show initial frames
        tutorial_steps.append({
            "title": "Observe the Pattern",
            "description_en": "Look at the sequence of figures. What changes from one to the next?",
            "description_np": "आकृतिहरूको अनुक्रम हेर्नुहोस्। एकबाट अर्कोमा के परिवर्तन हुन्छ?",
            "frames": question['frames'][:2],
            "highlight": True
        })
        
        # Step 2: Identify the pattern
        tutorial_steps.append({
            "title": "Identify the Pattern",
            "description_en": question['explanation_en'],
            "description_np": question['explanation_np'],
            "frames": question['frames'],
            "highlight": True
        })
        
        # Step 3: Apply the pattern
        tutorial_steps.append({
            "title": "Apply the Pattern",
            "description_en": "Now apply the same pattern to find the next figure",
            "description_np": "अब अर्को आकृति फेला पार्न उही ढाँचा लागू गर्नुहोस्",
            "frames": question['frames'] + [question['answer_frame']],
            "highlight": True
        })
        
        return {
            "pattern_type": pattern_type,
            "tutorial_steps": tutorial_steps,
            "question_data": question
        }
        
    def visualize_pattern_evolution(self, tutorial_data: Dict[str, Any]) -> None:
        """Visualize how pattern evolves step by step"""
        steps = tutorial_data['tutorial_steps']
        
        for i, step in enumerate(steps):
            print(f"\n--- Step {i+1}: {step['title']} ---")
            print(f"English: {step['description_en']}")
            print(f"Nepali: {step['description_np']}")
            
            self.renderer.render_figure_series(
                step['frames'], 
                [f"Frame {j+1}" for j in range(len(step['frames']))]
            )
            
            if step.get('highlight'):
                pattern_type = tutorial_data['pattern_type']
                self.renderer.highlight_pattern_elements(step['frames'], pattern_type)
                
            self.renderer.show()
            input("Press Enter to continue to next step...")
            self.renderer.clear()
            
    def create_interactive_exercise(self, pattern_type: PatternType, 
                                  difficulty: str = "easy") -> Dict[str, Any]:
        """Create interactive exercise with immediate feedback"""
        from pattern_algorithms import QuestionGenerator
        
        generator = QuestionGenerator()
        question = generator.generate_question(pattern_type, difficulty)
        
        def option_selected_callback(event_type, data):
            if event_type == 'option_selected':
                option_index = data
                correct_index = question['correct_option']
                
                if option_index == correct_index:
                    print("✅ Correct! Well done!")
                    print(f"Explanation: {question['explanation_en']}")
                else:
                    print("❌ Incorrect. Try again!")
                    print(f"Hint: {question['explanation_en']}")
                    
        self.renderer.set_click_callback(option_selected_callback)
        
        return {
            "question": question,
            "renderer": self.renderer,
            "callback": option_selected_callback
        }

# Example usage
if __name__ == "__main__":
    # Create visualizer
    visualizer = DynamicPatternVisualizer()
    
    # Create tutorial for rotation pattern
    tutorial = visualizer.create_step_by_step_tutorial(PatternType.ROTATION)
    
    print("Starting interactive tutorial...")
    visualizer.visualize_pattern_evolution(tutorial)
    
    # Create interactive exercise
    exercise = visualizer.create_interactive_exercise(PatternType.ROTATION, "easy")
    
    print("\nNow try this exercise:")
    exercise['renderer'].render_question_with_options(exercise['question'])
    exercise['renderer'].show()
