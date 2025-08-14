"""
Figure Series Learning Platform Demo
===================================

This script demonstrates the key features of the interactive figure series learning system.
Run this to see examples of pattern generation, visualization, and question creation.
"""

import matplotlib.pyplot as plt
from pattern_algorithms import QuestionGenerator, PatternType
from figure_renderer import InteractiveRenderer, DynamicPatternVisualizer
from geometric_objects import GeometricObjectFactory, FillType, RotationDirection

def demo_geometric_objects():
    """Demonstrate geometric object creation and rendering"""
    print("=== Geometric Objects Demo ===")
    
    factory = GeometricObjectFactory()
    renderer = InteractiveRenderer()
    renderer.setup_figure(2, 4)
    
    # Create various geometric objects
    objects = [
        factory.create_circle(0, 0, fill_type=FillType.SOLID, color='blue'),
        factory.create_triangle(0, 0, fill_type=FillType.HATCHED, color='red'),
        factory.create_rectangle(0, 0, fill_type=FillType.STRIPED, color='green'),
        factory.create_star(0, 0, fill_type=FillType.NONE, color='purple'),
        factory.create_pentagon(0, 0, fill_type=FillType.DOTTED, color='orange'),
        factory.create_curved_line(0, 0, color='brown'),
        factory.create_dot(0, 0, color='black'),
        factory.create_arrow(0, 0, rotation=45, color='navy')
    ]
    
    titles = ['Circle', 'Triangle', 'Rectangle', 'Star', 'Pentagon', 'Curved Line', 'Dot', 'Arrow']
    
    for i, (obj, title) in enumerate(zip(objects, titles)):
        ax = renderer.axes[i]
        ax.clear()
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_title(title)
        obj.render(ax)
    
    plt.tight_layout()
    plt.savefig('demo_geometric_objects.png', dpi=150, bbox_inches='tight')
    print("✅ Geometric objects demo saved as 'demo_geometric_objects.png'")
    plt.show()
    renderer.clear()

def demo_pattern_types():
    """Demonstrate different pattern types"""
    print("\n=== Pattern Types Demo ===")
    
    generator = QuestionGenerator()
    renderer = InteractiveRenderer()
    
    pattern_types = [PatternType.ROTATION, PatternType.MOVEMENT, PatternType.ADDITION, PatternType.DELETION]
    
    for i, pattern_type in enumerate(pattern_types):
        print(f"Generating {pattern_type.value} pattern...")
        
        question = generator.generate_question(pattern_type, "easy")
        
        # Render the question
        renderer.setup_figure(1, len(question['frames']) + len(question['options']))
        renderer.render_question_with_options(question)
        
        plt.suptitle(f'{pattern_type.value.title()} Pattern Demo', fontsize=16, fontweight='bold')
        plt.savefig(f'demo_{pattern_type.value}_pattern.png', dpi=150, bbox_inches='tight')
        print(f"✅ {pattern_type.value} pattern demo saved as 'demo_{pattern_type.value}_pattern.png'")
        
        plt.show()
        renderer.clear()

def demo_interactive_tutorial():
    """Demonstrate interactive tutorial system"""
    print("\n=== Interactive Tutorial Demo ===")
    
    visualizer = DynamicPatternVisualizer()
    
    # Create tutorial for rotation pattern
    tutorial = visualizer.create_step_by_step_tutorial(PatternType.ROTATION)
    
    print("Tutorial steps:")
    for i, step in enumerate(tutorial['tutorial_steps']):
        print(f"Step {i+1}: {step['title']}")
        print(f"  English: {step['description_en']}")
        print(f"  Nepali: {step['description_np']}")
        print()

def demo_question_generation():
    """Demonstrate advanced question generation"""
    print("\n=== Question Generation Demo ===")
    
    generator = QuestionGenerator()
    
    difficulties = ['easy', 'medium', 'hard']
    
    for difficulty in difficulties:
        print(f"\n--- {difficulty.upper()} Questions ---")
        
        for pattern_type in [PatternType.ROTATION, PatternType.MOVEMENT, PatternType.COMBINATION]:
            question = generator.generate_question(pattern_type, difficulty)
            print(f"{pattern_type.value}: {question['explanation_en']}")

def demo_bilingual_content():
    """Demonstrate bilingual content support"""
    print("\n=== Bilingual Content Demo ===")
    
    generator = QuestionGenerator()
    question = generator.generate_question(PatternType.ROTATION, "easy")
    
    print("English explanation:", question['explanation_en'])
    print("Nepali explanation:", question['explanation_np'])
    
    print("\nThe system supports full bilingual interface including:")
    print("✅ Pattern explanations in both languages")
    print("✅ UI elements translated")
    print("✅ Tutorial content in both languages")
    print("✅ Error messages and feedback")

def demo_web_features():
    """Demonstrate web interface features"""
    print("\n=== Web Interface Features ===")
    
    features = [
        "🌐 Bilingual support (English/Nepali)",
        "📱 Responsive design for mobile and desktop",
        "🎯 Interactive pattern selection",
        "📚 Step-by-step tutorials",
        "🎮 Practice mode with statistics",
        "✨ Dynamic animations and feedback",
        "🎨 Modern UI with smooth transitions",
        "🔄 Real-time question generation",
        "📊 Progress tracking",
        "⌨️ Keyboard navigation support"
    ]
    
    print("Web Interface Features:")
    for feature in features:
        print(f"  {feature}")
    
    print("\nTo start the web application:")
    print("1. Install requirements: pip install -r requirements.txt")
    print("2. Run the app: python app.py")
    print("3. Open browser to: http://localhost:5000")

def demo_advanced_patterns():
    """Demonstrate advanced pattern combinations"""
    print("\n=== Advanced Pattern Demo ===")
    
    generator = QuestionGenerator()
    renderer = InteractiveRenderer()
    
    # Generate combination pattern
    question = generator.generate_question(PatternType.COMBINATION, "hard")
    
    renderer.setup_figure(1, len(question['frames']) + 1)
    
    # Render frames with highlighting
    frames = question['frames']
    for i, frame in enumerate(frames):
        ax = renderer.axes[i]
        ax.clear()
        ax.set_xlim(-3, 3)
        ax.set_ylim(-3, 3)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_title(f'Frame {i+1}')
        
        for obj in frame.objects:
            obj.render(ax)
    
    # Add pattern analysis
    ax = renderer.axes[-1]
    ax.clear()
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.text(0.1, 0.8, "Pattern Analysis:", fontsize=14, fontweight='bold')
    ax.text(0.1, 0.6, question['explanation_en'], fontsize=10, wrap=True)
    ax.text(0.1, 0.4, question['explanation_np'], fontsize=10, wrap=True)
    
    plt.tight_layout()
    plt.savefig('demo_advanced_patterns.png', dpi=150, bbox_inches='tight')
    print("✅ Advanced patterns demo saved as 'demo_advanced_patterns.png'")
    plt.show()
    renderer.clear()

def main():
    """Run all demos"""
    print("🚀 Figure Series Learning Platform - Complete Demo")
    print("=" * 60)
    
    try:
        demo_geometric_objects()
        demo_pattern_types()
        demo_interactive_tutorial()
        demo_question_generation()
        demo_bilingual_content()
        demo_web_features()
        demo_advanced_patterns()
        
        print("\n🎉 Demo completed successfully!")
        print("📁 Check the generated PNG files for visual examples")
        print("🌐 Run 'python app.py' to start the web interface")
        
    except Exception as e:
        print(f"❌ Demo error: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
