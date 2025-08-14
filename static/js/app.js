// Figure Series Learning Platform JavaScript

// Global variables
let currentQuestion = null;
let selectedOption = null;
let currentLanguage = 'en';
let currentTutorial = null;
let currentTutorialStep = 0;
let practiceStats = {
    questionsAnswered: 0,
    correctAnswers: 0,
    currentStreak: 0
};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Set up event listeners
    setupEventListeners();
    
    // Load initial content
    showSection('introduction');
    loadIntroductionContent();
    
    // Initialize concept icons
    initializeConceptIcons();
    
    console.log('Figure Series Learning Platform initialized');
}

function setupEventListeners() {
    // Pattern type selector
    document.querySelectorAll('input[name="pattern"]').forEach(radio => {
        radio.addEventListener('change', function() {
            if (document.getElementById('exercises-section').style.display !== 'none') {
                loadNewQuestion();
            }
        });
    });
    
    // Difficulty selector
    document.querySelectorAll('input[name="difficulty"]').forEach(radio => {
        radio.addEventListener('change', function() {
            if (document.getElementById('exercises-section').style.display !== 'none') {
                loadNewQuestion();
            }
        });
    });
}

// Language Management
function setLanguage(lang) {
    currentLanguage = lang;
    fetch(`/set_language/${lang}`)
        .then(response => response.json())
        .then(data => {
            if (data.status === 'success') {
                location.reload(); // Reload to apply new language
            }
        })
        .catch(error => {
            console.error('Error setting language:', error);
        });
}

// Section Management
function showSection(sectionName) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(section => {
        section.classList.add('d-none');
    });
    
    // Show selected section
    const targetSection = document.getElementById(sectionName + '-section');
    if (targetSection) {
        targetSection.classList.remove('d-none');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
    });
    
    // Load section-specific content
    switch(sectionName) {
        case 'introduction':
            loadIntroductionContent();
            break;
        case 'exercises':
            loadExercisesContent();
            break;
        case 'practice':
            loadPracticeContent();
            break;
    }
}

// Introduction Section
function loadIntroductionContent() {
    fetch('/get_introduction')
        .then(response => response.json())
        .then(data => {
            displayIntroductionExamples(data.examples);
        })
        .catch(error => {
            console.error('Error loading introduction:', error);
        });
}

function displayIntroductionExamples(examples) {
    const container = document.getElementById('example-content');
    if (!container) return;
    
    container.innerHTML = '';
    
    for (const [patternType, example] of Object.entries(examples)) {
        const exampleDiv = document.createElement('div');
        exampleDiv.className = 'example-item mb-4';
        exampleDiv.innerHTML = `
            <h5 class="text-primary">${patternType.charAt(0).toUpperCase() + patternType.slice(1)} Pattern</h5>
            <div class="figure-series">
                ${example.frames.map(frame => `
                    <div class="figure-frame">
                        <img src="${frame.image}" alt="${frame.title}">
                        <div class="frame-title">${frame.title}</div>
                    </div>
                `).join('')}
            </div>
            <p class="text-muted">${example.explanation_en}</p>
            <button class="btn btn-sm btn-outline-primary" onclick="showTutorial('${patternType}')">
                <i class="fas fa-play"></i> Learn This Pattern
            </button>
        `;
        container.appendChild(exampleDiv);
    }
}

function initializeConceptIcons() {
    document.querySelectorAll('.concept-card').forEach((card, index) => {
        const concepts = ['rotation', 'movement', 'addition', 'deletion', 'size_change', 'fill_change'];
        const concept = concepts[index];
        if (concept) {
            card.setAttribute('data-concept', concept);
        }
    });
}

function showConcept(conceptKey) {
    showTutorial(conceptKey);
}

// Exercises Section
function loadExercisesContent() {
    loadNewQuestion();
}

function loadNewQuestion() {
    const pattern = document.querySelector('input[name="pattern"]:checked').value;
    const difficulty = document.querySelector('input[name="difficulty"]:checked').value;
    const mode = document.getElementById('generation-mode') ? document.getElementById('generation-mode').value : 'systematic';
    const complexity = document.getElementById('complexity-slider') ? document.getElementById('complexity-slider').value : '';
    
    showLoading();
    
    const url = `/generate_question?pattern=${pattern}&difficulty=${difficulty}&mode=${mode}&complexity=${complexity}`;
    fetch(url)
        .then(response => response.json())
        .then(data => {
            currentQuestion = data;
            displayQuestion(data);
            hideLoading();
        })
        .catch(error => {
            console.error('Error loading question:', error);
            hideLoading();
        });
}

function displayQuestion(questionData) {
    const problemFrames = document.getElementById('problem-frames');
    const optionsGrid = document.getElementById('options-grid');
    
    if (!problemFrames || !optionsGrid) return;
    
    // Display problem frames
    problemFrames.innerHTML = questionData.frames.map(frame => `
        <div class="figure-frame ${frame.title.includes('?') ? 'question-frame' : ''}">
            ${frame.title.includes('?') ? 
                '<div class="question-mark">?</div>' : 
                `<img src="${frame.image}" alt="${frame.title}">`
            }
            <div class="frame-title">${frame.title}</div>
        </div>
    `).join('');
    
    // Display options
    optionsGrid.innerHTML = questionData.options.map((option, index) => `
        <div class="col-6 col-md-3">
            <div class="option-card" onclick="selectOption(${index})" data-option="${index}">
                <img src="${option.image}" alt="Option ${option.label}">
                <div class="option-label">${option.label}</div>
            </div>
        </div>
    `).join('');
    
    // Reset UI state
    selectedOption = null;
    document.getElementById('check-btn').classList.remove('d-none');
    document.getElementById('next-btn').classList.add('d-none');
    document.getElementById('feedback-container').classList.add('d-none');
    
    // Show question content
    document.getElementById('question-content').classList.remove('d-none');
}

function updateComplexityLabel(value) {
    const el = document.getElementById('complexity-label');
    if (el) el.textContent = value;
}

function selectOption(optionIndex) {
    // Remove previous selection
    document.querySelectorAll('.option-card').forEach(card => {
        card.classList.remove('selected');
    });
    
    // Add selection to clicked option
    const selectedCard = document.querySelector(`[data-option="${optionIndex}"]`);
    if (selectedCard) {
        selectedCard.classList.add('selected');
        selectedOption = optionIndex;
    }
}

function checkAnswer() {
    if (selectedOption === null) {
        alert('Please select an option first!');
        return;
    }
    
    const isCorrect = selectedOption === currentQuestion.correct_option;
    
    // Send answer to server for validation
    fetch('/check_answer', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            answer: selectedOption,
            correct_answer: currentQuestion.correct_option,
            question_type: currentQuestion.type,
            explanation: isCorrect ? currentQuestion.explanation_en : currentQuestion.explanation_en
        })
    })
    .then(response => response.json())
    .then(data => {
        displayFeedback(data, isCorrect);
    })
    .catch(error => {
        console.error('Error checking answer:', error);
    });
}

function displayFeedback(feedbackData, isCorrect) {
    const feedbackContainer = document.getElementById('feedback-container');
    const selectedCard = document.querySelector(`[data-option="${selectedOption}"]`);
    const correctCard = document.querySelector(`[data-option="${currentQuestion.correct_option}"]`);
    
    // Update option cards
    if (isCorrect) {
        selectedCard.classList.add('correct', 'bounce');
    } else {
        selectedCard.classList.add('incorrect', 'shake');
        correctCard.classList.add('correct');
    }
    
    // Show feedback
    feedbackContainer.innerHTML = `
        <div class="feedback-container ${isCorrect ? 'feedback-correct' : 'feedback-incorrect'}">
            <i class="fas ${isCorrect ? 'fa-check-circle' : 'fa-times-circle'} feedback-icon"></i>
            <strong>${feedbackData.message}</strong>
            <br>
            <small>${feedbackData.explanation}</small>
        </div>
    `;
    feedbackContainer.classList.remove('d-none');
    
    // Update buttons
    document.getElementById('check-btn').classList.add('d-none');
    document.getElementById('next-btn').classList.remove('d-none');
    
    // Update practice stats if in practice mode
    if (document.getElementById('practice-section').style.display !== 'none') {
        updatePracticeStats(isCorrect);
    }
}

function nextQuestion() {
    loadNewQuestion();
}

// Practice Section
function loadPracticeContent() {
    document.getElementById('practice-stats').classList.remove('d-none');
    updatePracticeDisplay();
}

function startPractice() {
    const pattern = document.getElementById('practice-pattern').value;
    const difficulty = document.getElementById('practice-difficulty').value;
    
    // Generate question based on selection
    const actualPattern = pattern === 'random' ? getRandomPattern() : pattern;
    
    fetch(`/generate_question?pattern=${actualPattern}&difficulty=${difficulty}`)
        .then(response => response.json())
        .then(data => {
            currentQuestion = data;
            displayPracticeQuestion(data);
        })
        .catch(error => {
            console.error('Error starting practice:', error);
        });
}

function displayPracticeQuestion(questionData) {
    const container = document.getElementById('practice-question-container');
    container.innerHTML = `
        <div class="card">
            <div class="card-body">
                <h5 class="card-title">Practice Question</h5>
                <div class="figure-series">
                    ${questionData.frames.map(frame => `
                        <div class="figure-frame ${frame.title.includes('?') ? 'question-frame' : ''}">
                            ${frame.title.includes('?') ? 
                                '<div class="question-mark">?</div>' : 
                                `<img src="${frame.image}" alt="${frame.title}">`
                            }
                            <div class="frame-title">${frame.title}</div>
                        </div>
                    `).join('')}
                </div>
                <div class="options-grid">
                    ${questionData.options.map((option, index) => `
                        <div class="option-card" onclick="selectPracticeOption(${index})" data-practice-option="${index}">
                            <img src="${option.image}" alt="Option ${option.label}">
                            <div class="option-label">${option.label}</div>
                        </div>
                    `).join('')}
                </div>
                <div class="mt-3">
                    <button id="practice-check-btn" class="btn btn-primary" onclick="checkPracticeAnswer()">
                        Check Answer
                    </button>
                    <button id="practice-next-btn" class="btn btn-success d-none" onclick="nextPracticeQuestion()">
                        Next Question
                    </button>
                </div>
                <div id="practice-feedback-container" class="mt-3 d-none">
                    <!-- Feedback will appear here -->
                </div>
            </div>
        </div>
    `;
    
    selectedOption = null;
}

function selectPracticeOption(optionIndex) {
    document.querySelectorAll('[data-practice-option]').forEach(card => {
        card.classList.remove('selected');
    });
    
    const selectedCard = document.querySelector(`[data-practice-option="${optionIndex}"]`);
    if (selectedCard) {
        selectedCard.classList.add('selected');
        selectedOption = optionIndex;
    }
}

function checkPracticeAnswer() {
    if (selectedOption === null) {
        alert('Please select an option first!');
        return;
    }
    
    const isCorrect = selectedOption === currentQuestion.correct_option;
    displayPracticeFeedback(isCorrect);
    updatePracticeStats(isCorrect);
}

function displayPracticeFeedback(isCorrect) {
    const feedbackContainer = document.getElementById('practice-feedback-container');
    const selectedCard = document.querySelector(`[data-practice-option="${selectedOption}"]`);
    const correctCard = document.querySelector(`[data-practice-option="${currentQuestion.correct_option}"]`);
    
    if (isCorrect) {
        selectedCard.classList.add('correct', 'bounce');
    } else {
        selectedCard.classList.add('incorrect', 'shake');
        correctCard.classList.add('correct');
    }
    
    feedbackContainer.innerHTML = `
        <div class="feedback-container ${isCorrect ? 'feedback-correct' : 'feedback-incorrect'}">
            <i class="fas ${isCorrect ? 'fa-check-circle' : 'fa-times-circle'} feedback-icon"></i>
            <strong>${isCorrect ? 'Correct! Well done!' : 'Incorrect. Try again!'}</strong>
            <br>
            <small>${currentQuestion.explanation_en}</small>
        </div>
    `;
    feedbackContainer.classList.remove('d-none');
    
    document.getElementById('practice-check-btn').classList.add('d-none');
    document.getElementById('practice-next-btn').classList.remove('d-none');
}

function nextPracticeQuestion() {
    startPractice();
}

function updatePracticeStats(isCorrect) {
    practiceStats.questionsAnswered++;
    
    if (isCorrect) {
        practiceStats.correctAnswers++;
        practiceStats.currentStreak++;
    } else {
        practiceStats.currentStreak = 0;
    }
    
    updatePracticeDisplay();
}

function updatePracticeDisplay() {
    const accuracy = practiceStats.questionsAnswered > 0 ? 
        Math.round((practiceStats.correctAnswers / practiceStats.questionsAnswered) * 100) : 0;
    
    document.getElementById('questions-answered').textContent = practiceStats.questionsAnswered;
    document.getElementById('correct-answers').textContent = practiceStats.correctAnswers;
    document.getElementById('accuracy-rate').textContent = accuracy + '%';
    document.getElementById('current-streak').textContent = practiceStats.currentStreak;
}

function getRandomPattern() {
    const patterns = ['rotation', 'movement', 'addition', 'deletion', 'size_change', 'fill_change'];
    return patterns[Math.floor(Math.random() * patterns.length)];
}

// Tutorial System
function showTutorial(patternType) {
    fetch(`/get_tutorial/${patternType}`)
        .then(response => response.json())
        .then(data => {
            currentTutorial = data;
            currentTutorialStep = 0;
            displayTutorialStep();
            
            const modal = new bootstrap.Modal(document.getElementById('tutorialModal'));
            modal.show();
        })
        .catch(error => {
            console.error('Error loading tutorial:', error);
        });
}

function displayTutorialStep() {
    if (!currentTutorial || currentTutorialStep >= currentTutorial.steps.length) {
        return;
    }
    
    const step = currentTutorial.steps[currentTutorialStep];
    const container = document.getElementById('tutorial-content');
    
    container.innerHTML = `
        <div class="tutorial-step">
            <h4>${step.title}</h4>
            <p class="lead">${step.description_en}</p>
            <p class="text-muted">${step.description_np}</p>
            <div class="tutorial-frames">
                ${step.frames.map((frame, index) => `
                    <div class="tutorial-frame pattern-highlight">
                        <img src="${frame.image}" alt="${frame.title}" style="max-width: 100px;">
                        <div class="mt-2"><small>${frame.title}</small></div>
                    </div>
                `).join('')}
            </div>
            <div class="mt-3">
                <span class="badge bg-primary">Step ${currentTutorialStep + 1} of ${currentTutorial.steps.length}</span>
            </div>
        </div>
    `;
    
    // Update navigation buttons
    document.getElementById('prev-step-btn').style.display = currentTutorialStep > 0 ? 'inline-block' : 'none';
    document.getElementById('next-step-btn').style.display = currentTutorialStep < currentTutorial.steps.length - 1 ? 'inline-block' : 'none';
    document.getElementById('finish-tutorial-btn').style.display = currentTutorialStep === currentTutorial.steps.length - 1 ? 'inline-block' : 'none';
}

function nextTutorialStep() {
    if (currentTutorialStep < currentTutorial.steps.length - 1) {
        currentTutorialStep++;
        displayTutorialStep();
    }
}

function previousTutorialStep() {
    if (currentTutorialStep > 0) {
        currentTutorialStep--;
        displayTutorialStep();
    }
}

// Utility Functions
function showLoading() {
    document.getElementById('loading-indicator').style.display = 'block';
    document.getElementById('question-content').classList.add('d-none');
}

function hideLoading() {
    document.getElementById('loading-indicator').style.display = 'none';
    document.getElementById('question-content').classList.remove('d-none');
}

// Animation helpers
function addAnimation(element, animationClass) {
    element.classList.add(animationClass);
    setTimeout(() => {
        element.classList.remove(animationClass);
    }, 600);
}

// Error handling
window.addEventListener('error', function(e) {
    console.error('Application error:', e.error);
});

// Keyboard navigation
document.addEventListener('keydown', function(e) {
    if (e.key >= '1' && e.key <= '4') {
        const optionIndex = parseInt(e.key) - 1;
        if (selectedOption !== null) {
            selectOption(optionIndex);
        }
    } else if (e.key === 'Enter') {
        const checkBtn = document.getElementById('check-btn');
        const nextBtn = document.getElementById('next-btn');
        
        if (!checkBtn.classList.contains('d-none')) {
            checkAnswer();
        } else if (!nextBtn.classList.contains('d-none')) {
            nextQuestion();
        }
    }
});
