"""
Flask Web Application for Figure Series Learning
==============================================

Interactive bilingual web interface for learning Figure Series patterns.
"""

from flask import Flask, render_template, jsonify, request, session
import json
import base64
import io
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from typing import Dict, Any, List

from pattern_algorithms import QuestionGenerator, PatternType
from enhanced_question_system import EnhancedQuestionGenerator, DifficultyLevel
from figure_renderer import InteractiveRenderer, DynamicPatternVisualizer
from geometric_objects import GeometricObjectFactory, FillType

app = Flask(__name__)
app.secret_key = 'figure_series_learning_app_2024'

# Initialize components
question_generator = QuestionGenerator()
enhanced_generator = EnhancedQuestionGenerator()
visualizer = DynamicPatternVisualizer()

# Bilingual content
CONTENT = {
    'en': {
        'title': 'Figure Series Learning Platform',
        'subtitle': 'Master Non-Verbal Reasoning with Interactive Exercises',
        'nav': {
            'introduction': 'Introduction',
            'exercises': 'Exercises',
            'practice': 'Practice',
            'progress': 'Progress'
        },
        'intro': {
            'title': 'Understanding Figure Series',
            'description': 'Figure series questions test your ability to identify patterns in sequences of geometric shapes.',
            'concepts': {
                'rotation': {
                    'title': 'Rotational Patterns',
                    'description': 'Figures rotate clockwise or anti-clockwise by specific angles (45°, 90°, etc.)'
                },
                'movement': {
                    'title': 'Movement Patterns', 
                    'description': 'Figures move in specific directions: up, down, left, right, or diagonally'
                },
                'addition': {
                    'title': 'Addition Patterns',
                    'description': 'New elements are added to the figure in each step'
                },
                'deletion': {
                    'title': 'Deletion Patterns',
                    'description': 'Elements are removed from the figure in each step'
                },
                'size_change': {
                    'title': 'Size Change Patterns',
                    'description': 'Figures increase or decrease in size by a constant factor'
                },
                'fill_change': {
                    'title': 'Fill Change Patterns',
                    'description': 'The fill pattern of figures changes (solid, hatched, dotted, etc.)'
                }
            }
        },
        'exercise': {
            'title': 'Practice Exercises',
            'instruction': 'Look at the sequence and select the figure that comes next',
            'options_label': 'Choose the correct option:',
            'submit': 'Submit Answer',
            'next': 'Next Question',
            'check': 'Check Answer',
            'correct': 'Correct! Well done!',
            'incorrect': 'Incorrect. Try again!',
            'explanation': 'Explanation:',
            'difficulty': {
                'easy': 'Easy',
                'medium': 'Medium', 
                'hard': 'Hard'
            }
        }
    },
    'np': {
        'title': 'चित्र श्रृंखला सिकाइ प्लेटफर्म',
        'subtitle': 'अन्तरक्रियात्मक अभ्यासहरूसँग गैर-मौखिक तर्कमा निपुणता प्राप्त गर्नुहोस्',
        'nav': {
            'introduction': 'परिचय',
            'exercises': 'अभ्यासहरू',
            'practice': 'अभ्यास',
            'progress': 'प्रगति'
        },
        'intro': {
            'title': 'चित्र श्रृंखला बुझ्दै',
            'description': 'चित्र श्रृंखलाका प्रश्नहरूले ज्यामितीय आकारहरूको अनुक्रममा ढाँचाहरू पहिचान गर्ने तपाईंको क्षमताको परीक्षण गर्छन्।',
            'concepts': {
                'rotation': {
                    'title': 'घूर्णन ढाँचाहरू',
                    'description': 'आकृतिहरू दक्षिणावर्त वा वामावर्त निर्दिष्ट कोणहरू (45°, 90°, आदि) द्वारा घुम्छन्'
                },
                'movement': {
                    'title': 'आन्दोलन ढाँचाहरू',
                    'description': 'आकृतिहरू निर्दिष्ट दिशाहरूमा सर्छन्: माथि, तल, बायाँ, दायाँ, वा विकर्ण रूपमा'
                },
                'addition': {
                    'title': 'थप्ने ढाँचाहरू',
                    'description': 'प्रत्येक चरणमा आकृतिमा नयाँ तत्वहरू थपिन्छन्'
                },
                'deletion': {
                    'title': 'हटाउने ढाँचाहरू',
                    'description': 'प्रत्येक चरणमा आकृतिबाट तत्वहरू हटाइन्छन्'
                },
                'size_change': {
                    'title': 'आकार परिवर्तन ढाँचाहरू',
                    'description': 'आकृतिहरू स्थिर कारकले आकारमा बढ्छन् वा घट्छन्'
                },
                'fill_change': {
                    'title': 'भरावट परिवर्तन ढाँचाहरू',
                    'description': 'आकृतिहरूको भरावट ढाँचा परिवर्तन हुन्छ (ठोस, ह्याच्ड, डटेड, आदि)'
                }
            }
        },
        'exercise': {
            'title': 'अभ्यास अभ्यासहरू',
            'instruction': 'अनुक्रम हेर्नुहोस् र अर्को आउने आकृति छान्नुहोस्',
            'options_label': 'सही विकल्प छान्नुहोस्:',
            'submit': 'उत्तर पेश गर्नुहोस्',
            'next': 'अर्को प्रश्न',
            'check': 'उत्तर जाँच गर्नुहोस्',
            'correct': 'सही! राम्रो!',
            'incorrect': 'गलत। फेरि प्रयास गर्नुहोस्!',
            'explanation': 'व्याख्या:',
            'difficulty': {
                'easy': 'सजिलो',
                'medium': 'मध्यम',
                'hard': 'कठिन'
            }
        }
    }
}

@app.route('/')
def index():
    """Main page"""
    language = session.get('language', 'en')
    return render_template('index.html', content=CONTENT[language], lang=language)

@app.route('/set_language/<lang>')
def set_language(lang):
    """Set user language preference"""
    if lang in ['en', 'np']:
        session['language'] = lang
    return jsonify({'status': 'success', 'language': lang})

@app.route('/get_introduction')
def get_introduction():
    """Get introduction content"""
    language = session.get('language', 'en')
    return jsonify({
        'content': CONTENT[language]['intro'],
        'examples': _generate_introduction_examples()
    })

@app.route('/generate_question')
def generate_question():
    """Generate a new question"""
    pattern_type = request.args.get('pattern', 'rotation')
    difficulty = request.args.get('difficulty', 'easy')
    mode = request.args.get('mode', 'simple')  # 'simple' or 'systematic'
    complexity = request.args.get('complexity')
    
    if mode == 'systematic':
        # Map complexity or difficulty to DifficultyLevel
        diff_enum = _map_to_difficulty_level(difficulty, complexity)
        spec = enhanced_generator.generate_systematic_question(diff_enum)
        web_question = _convert_systematic_question_to_web(spec)
        web_question['mode'] = 'systematic'
    else:
        try:
            pattern_enum = PatternType(pattern_type.upper())
        except ValueError:
            pattern_enum = PatternType.ROTATION
        question_data = question_generator.generate_question(pattern_enum, difficulty)
        web_question = _convert_question_to_web(question_data)
        web_question['mode'] = 'simple'
    
    return jsonify(web_question)

@app.route('/check_answer', methods=['POST'])
def check_answer():
    """Check user's answer"""
    data = request.get_json()
    user_answer = data.get('answer')
    correct_answer = data.get('correct_answer')
    question_type = data.get('question_type', 'rotation')
    
    language = session.get('language', 'en')
    
    is_correct = user_answer == correct_answer
    
    response = {
        'correct': is_correct,
        'message': CONTENT[language]['exercise']['correct'] if is_correct else CONTENT[language]['exercise']['incorrect'],
        'explanation': data.get('explanation', '')
    }
    
    return jsonify(response)

@app.route('/get_tutorial/<pattern_type>')
def get_tutorial(pattern_type):
    """Get step-by-step tutorial for a pattern type"""
    try:
        pattern_enum = PatternType(pattern_type.upper())
    except ValueError:
        pattern_enum = PatternType.ROTATION
        
    tutorial_data = visualizer.create_step_by_step_tutorial(pattern_enum)
    web_tutorial = _convert_tutorial_to_web(tutorial_data)
    
    return jsonify(web_tutorial)

def _generate_introduction_examples():
    """Generate examples for introduction section"""
    examples = {}
    
    for pattern_type in PatternType:
        try:
            question = question_generator.generate_question(pattern_type, "easy")
            examples[pattern_type.value] = _convert_question_to_web(question, show_answer=True)
        except:
            continue
            
    return examples

def _convert_question_to_web(question_data: Dict[str, Any], show_answer: bool = False):
    """Convert question data to web-friendly format with base64 images"""
    web_question = {
        'type': question_data['type'],
        'difficulty': question_data['difficulty'],
        'explanation_en': question_data['explanation_en'],
        'explanation_np': question_data['explanation_np'],
        'frames': [],
        'options': [],
        'correct_option': question_data['correct_option']
    }
    
    # Convert problem frames to base64 images
    for i, frame in enumerate(question_data['frames']):
        img_data = _render_frame_to_base64(frame, f"Frame {i+1}")
        web_question['frames'].append({
            'image': img_data,
            'title': f"Frame {i+1}"
        })
    
    # Add question mark frame
    question_mark_img = _create_question_mark_image()
    web_question['frames'].append({
        'image': question_mark_img,
        'title': "Next Frame?"
    })
    
    # Convert option frames to base64 images
    for i, option in enumerate(question_data['options']):
        option_label = chr(65 + i)  # A, B, C, D
        img_data = _render_frame_to_base64(option, f"Option {option_label}")
        web_question['options'].append({
            'image': img_data,
            'label': option_label,
            'index': i
        })
    
    if show_answer:
        web_question['show_answer'] = True
        
    return web_question

def _convert_systematic_question_to_web(spec) -> Dict[str, Any]:
    """Convert EnhancedQuestionGenerator output to web format"""
    web = {
        'type': 'systematic',
        'difficulty': spec.difficulty.value,
        'explanation_en': spec.explanation_en,
        'explanation_np': spec.explanation_np,
        'frames': [],
        'options': [],
        'correct_option': 0
    }
    # Problem frames
    for i, frame in enumerate(spec.question_frames):
        img = _render_objects_to_base64(frame, f"Frame {i+1}")
        web['frames'].append({'image': img, 'title': f"Frame {i+1}"})
    # Question mark frame
    web['frames'].append({'image': _create_question_mark_image(), 'title': 'Next Frame?'})
    # Options: answer + distractors
    all_options = [spec.answer_frame] + spec.distractor_frames
    for i, frame in enumerate(all_options):
        label = chr(65 + i)
        img = _render_objects_to_base64(frame, f"Option {label}")
        web['options'].append({'image': img, 'label': label, 'index': i})
    return web

def _convert_tutorial_to_web(tutorial_data: Dict[str, Any]):
    """Convert tutorial data to web format"""
    web_tutorial = {
        'pattern_type': tutorial_data['pattern_type'].value,
        'steps': []
    }
    
    for step in tutorial_data['tutorial_steps']:
        web_step = {
            'title': step['title'],
            'description_en': step['description_en'],
            'description_np': step['description_np'],
            'frames': []
        }
        
        for i, frame in enumerate(step['frames']):
            img_data = _render_frame_to_base64(frame, f"Frame {i+1}")
            web_step['frames'].append({
                'image': img_data,
                'title': f"Frame {i+1}"
            })
            
        web_tutorial['steps'].append(web_step)
        
    return web_tutorial

def _render_frame_to_base64(frame, title: str = "") -> str:
    """Render a frame to base64 encoded image"""
    fig, ax = plt.subplots(1, 1, figsize=(4, 4))
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_title(title, fontsize=12, fontweight='bold')
    
    # Render all objects in frame
    for obj in frame.objects:
        obj.render(ax)
    
    # Convert to base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
    buffer.seek(0)
    img_data = buffer.getvalue()
    buffer.close()
    plt.close(fig)
    
    img_base64 = base64.b64encode(img_data).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"

def _render_objects_to_base64(objects, title: str = "") -> str:
    """Render a list of BaseGeometricObject to base64 image (for systematic mode)"""
    fig, ax = plt.subplots(1, 1, figsize=(4, 4))
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.set_title(title, fontsize=12, fontweight='bold')
    for obj in objects:
        obj.render(ax)
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
    buffer.seek(0)
    img_data = buffer.getvalue()
    buffer.close()
    plt.close(fig)
    img_base64 = base64.b64encode(img_data).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"

def _map_to_difficulty_level(difficulty: str, complexity: str) -> DifficultyLevel:
    """Map UI difficulty/complexity to DifficultyLevel enum"""
    if complexity:
        try:
            c = float(complexity)
        except:
            c = None
        if c is not None:
            if c < 25:
                return DifficultyLevel.EASY
            elif c < 50:
                return DifficultyLevel.MEDIUM
            elif c < 75:
                return DifficultyLevel.HARD
            else:
                return DifficultyLevel.EXPERT
    # Fallback on difficulty string
    mapping = {
        'easy': DifficultyLevel.EASY,
        'medium': DifficultyLevel.MEDIUM,
        'hard': DifficultyLevel.HARD,
        'expert': DifficultyLevel.EXPERT
    }
    return mapping.get(difficulty.lower(), DifficultyLevel.EASY)

def _create_question_mark_image() -> str:
    """Create question mark image"""
    fig, ax = plt.subplots(1, 1, figsize=(4, 4))
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    ax.text(0, 0, '?', fontsize=60, ha='center', va='center', 
            fontweight='bold', color='red')
    ax.set_title('Next Frame?', fontsize=12, fontweight='bold')
    
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
    buffer.seek(0)
    img_data = buffer.getvalue()
    buffer.close()
    plt.close(fig)
    
    img_base64 = base64.b64encode(img_data).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
