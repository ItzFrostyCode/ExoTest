const views = {
    home: document.getElementById('home-view'),
    exam: document.getElementById('exam-view'),
    review: document.getElementById('review-view'),
    reviewer: document.getElementById('reviewer-view')
};
const homeElems = {
    examSelect: document.getElementById('exam-select'),
    termBtns: document.querySelectorAll('.term-btn'),
    startBtn: document.getElementById('start-btn'),
    openReviewerBtn: document.getElementById('open-reviewer-btn'),
    errorMsg: document.getElementById('start-error')
};
const navElems = {
    termDisplay: document.getElementById('nav-term-display')
};
const examElems = {
    titleDisplay: document.getElementById('exam-title-display'),
    termDisplay: document.getElementById('exam-term-display'),
    progressText: document.getElementById('progress-text'),
    progressBar: document.getElementById('progress-bar'),
    questionText: document.getElementById('question-text'),
    optionsGrid: document.getElementById('options-grid'),
    prevBtn: document.getElementById('prev-btn'),
    nextBtn: document.getElementById('next-btn'),
    submitBtn: document.getElementById('submit-btn'),
    questionContainer: document.getElementById('question-container')
};
const reviewElems = {
    finalScore: document.getElementById('final-score-val'),
    scoreCircle: document.getElementById('score-circle'),
    correctCount: document.getElementById('correct-count'),
    incorrectCount: document.getElementById('incorrect-count'),
    questionsContainer: document.getElementById('review-questions-container'),
    retakeBtn: document.getElementById('retake-incorrect-btn'),
    finishBtn: document.getElementById('finish-btn')
};
const reviewerElems = {
    closeBtn: document.getElementById('close-reviewer-btn'),
    fileCounter: document.getElementById('file-counter'),
    fileInput: document.getElementById('file-upload'),
    carousel: document.getElementById('reviewer-carousel'),
    emptyState: document.getElementById('reviewer-empty-state'),
    indicators: document.getElementById('swipe-indicators')
};
let state = {
    subject: '',
    subjectName: '',
    term: '',
    questions: [],          
    originalQuestions: [],  
    currentIndex: 0,
    userAnswers: {},        
    mode: 'exam',           
    incorrectIds: []        
};
document.addEventListener('DOMContentLoaded', () => {
    homeElems.termBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            homeElems.termBtns.forEach(b => b.classList.remove('selected'));
            e.target.classList.add('selected');
            state.term = e.target.dataset.term;
            checkStartEligibility();
        });
    });
    homeElems.examSelect.addEventListener('change', (e) => {
        state.subject = e.target.value;
        state.subjectName = e.target.options[e.target.selectedIndex].text;
        checkStartEligibility();
    });
    homeElems.startBtn.addEventListener('click', startExam);
    examElems.prevBtn.addEventListener('click', () => navigateExam(-1));
    examElems.nextBtn.addEventListener('click', () => navigateExam(1));
    examElems.submitBtn.addEventListener('click', submitExam);
    reviewElems.finishBtn.addEventListener('click', resetToHome);
    reviewElems.retakeBtn.addEventListener('click', startRetake);
    homeElems.openReviewerBtn.addEventListener('click', () => switchView('reviewer'));
    reviewerElems.closeBtn.addEventListener('click', () => switchView('home'));
    reviewerElems.fileInput.addEventListener('change', handleReviewFiles);
    reviewerElems.carousel.addEventListener('scroll', updateSwipeIndicators);
});
function checkStartEligibility() {
    if (state.subject && state.term) {
        const completedKey = `exam_completed_${state.subject}_${state.term}`;
        if (localStorage.getItem(completedKey)) {
            homeElems.errorMsg.textContent = "You have already submitted this exam and cannot retake it fully.";
            homeElems.startBtn.disabled = true;
        } else {
            homeElems.errorMsg.textContent = "";
            homeElems.startBtn.disabled = false;
        }
    }
}
function switchView(viewName) {
    Object.values(views).forEach(v => v.classList.remove('active-view'));
    views[viewName].classList.add('active-view');
}
function handleReviewFiles(e) {
    const files = Array.from(e.target.files);
    if (!files.length) return;
    state.reviewFiles.forEach(url => URL.revokeObjectURL(url));
    state.reviewFiles = [];
    reviewerElems.emptyState.style.display = 'none';
    reviewerElems.carousel.innerHTML = '';
    reviewerElems.indicators.innerHTML = '';
    files.forEach((file, index) => {
        const url = URL.createObjectURL(file);
        state.reviewFiles.push(url);
        const container = document.createElement('div');
        container.className = 'review-file-container';
        const viewer = document.createElement('iframe');
        viewer.src = url;
        container.appendChild(viewer);
        reviewerElems.carousel.appendChild(container);
        const dot = document.createElement('div');
        dot.className = `swipe-dot ${index === 0 ? 'active' : ''}`;
        reviewerElems.indicators.appendChild(dot);
    });
    reviewerElems.fileCounter.textContent = `${files.length} File${files.length > 1 ? 's' : ''}`;
}
function updateSwipeIndicators() {
    const scrollPos = reviewerElems.carousel.scrollLeft;
    const width = reviewerElems.carousel.offsetWidth;
    const activeIndex = Math.round(scrollPos / width);
    const dots = reviewerElems.indicators.querySelectorAll('.swipe-dot');
    dots.forEach((dot, idx) => {
        if (idx === activeIndex) dot.classList.add('active');
        else dot.classList.remove('active');
    });
}
function shuffleArray(array) {
    let curId = array.length;
    while (0 !== curId) {
        let randId = Math.floor(Math.random() * curId);
        curId -= 1;
        let tmp = array[curId];
        array[curId] = array[randId];
        array[randId] = tmp;
    }
    return array;
}
async function startExam() {
    try {
        const response = await fetch(`data/${state.subject}.json`);
        if (!response.ok) throw new Error("Failed to load question bank.");
        let data = await response.json();
        data = data.map((q, i) => ({ ...q, id: i }));
        state.originalQuestions = [...data];
        state.questions = shuffleArray([...data]).map(q => {
            return {
                ...q,
                options: shuffleArray([...q.options])
            };
        });
        state.currentIndex = 0;
        state.userAnswers = {};
        state.mode = 'exam';
        setupExamUI();
        switchView('exam');
        renderQuestion();
    } catch (err) {
        homeElems.errorMsg.textContent = "Error loading exam data. Ensure JSON files are accessible.";
        console.error(err);
    }
}
function setupExamUI() {
    examElems.titleDisplay.textContent = state.subjectName;
    examElems.termDisplay.textContent = state.term;
    navElems.termDisplay.innerHTML = `<span class="badge">${state.term} Mode</span>`;
}
function renderQuestion(skipAnimation = false) {
    const q = state.questions[state.currentIndex];
    if (!skipAnimation) {
        examElems.questionContainer.classList.remove('fade-in');
        void examElems.questionContainer.offsetWidth; 
        examElems.questionContainer.classList.add('fade-in');
    }
    examElems.questionText.textContent = `${state.currentIndex + 1}. ${q.question}`;
    examElems.optionsGrid.innerHTML = '';
    const letters = ['A', 'B', 'C', 'D'];
    q.options.forEach((opt, idx) => {
        const optCard = document.createElement('div');
        optCard.className = 'option-card';
        const hasAnswered = !!state.userAnswers[q.id];
        if (hasAnswered) {
            optCard.style.cursor = 'default';
            if (opt === q.answer) {
                optCard.classList.add('correct-option');
            } else if (state.userAnswers[q.id] === opt) {
                optCard.classList.add('incorrect-option');
            }
        } else {
            optCard.addEventListener('click', () => {
                state.userAnswers[q.id] = opt;
                renderQuestion(true); 
            });
        }
        optCard.innerHTML = `
            <div class="option-letter">${letters[idx]}</div>
            <div class="option-text">${opt}</div>
        `;
        examElems.optionsGrid.appendChild(optCard);
    });
    updateProgress();
    updateControls();
}
function updateProgress() {
    const total = state.questions.length;
    const current = state.currentIndex + 1;
    examElems.progressText.textContent = `${current} / ${total}`;
    const percent = (current / total) * 100;
    examElems.progressBar.style.width = `${percent}%`;
}
function updateControls() {
    examElems.prevBtn.style.visibility = state.currentIndex === 0 ? 'hidden' : 'visible';
    if (state.currentIndex === state.questions.length - 1) {
        examElems.nextBtn.style.display = 'none';
        examElems.submitBtn.style.display = 'block';
    } else {
        examElems.nextBtn.style.display = 'block';
        examElems.submitBtn.style.display = 'none';
    }
}
function navigateExam(dir) {
    if (dir === -1 && state.currentIndex > 0) {
        state.currentIndex--;
        renderQuestion();
    } else if (dir === 1 && state.currentIndex < state.questions.length - 1) {
        state.currentIndex++;
        renderQuestion();
    }
}
function submitExam() {
    if (state.mode === 'exam') {
        const completedKey = `exam_completed_${state.subject}_${state.term}`;
        localStorage.setItem(completedKey, 'true');
    }
    calculateScore();
    renderReview();
    switchView('review');
}
function calculateScore() {
    let correct = 0;
    state.incorrectIds = [];
    state.questions.forEach(q => {
        if (state.userAnswers[q.id] === q.answer) {
            correct++;
        } else {
            state.incorrectIds.push(q.id);
        }
    });
    const total = state.questions.length;
    const percent = Math.round((correct / total) * 100);
    reviewElems.correctCount.textContent = correct;
    reviewElems.incorrectCount.textContent = state.incorrectIds.length;
    animateValue(reviewElems.finalScore, 0, percent, 1000);
    setTimeout(() => {
        reviewElems.scoreCircle.setAttribute('stroke-dasharray', `${percent}, 100`);
    }, 100);
    if (state.incorrectIds.length === 0) {
        reviewElems.retakeBtn.style.display = 'none';
    } else {
        reviewElems.retakeBtn.style.display = 'block';
    }
}
function renderReview() {
    reviewElems.questionsContainer.innerHTML = '';
    state.questions.forEach((q, idx) => {
        const isCorrect = state.userAnswers[q.id] === q.answer;
        const userAns = state.userAnswers[q.id] || 'No answer selected';
        const item = document.createElement('div');
        item.className = `review-item ${isCorrect ? 'is-correct' : 'is-incorrect'}`;
        item.innerHTML = `
            <div class="review-question">${idx + 1}. ${q.question}</div>
            <div class="review-meta">
                <div class="meta-row">
                    <span class="meta-lbl">Your Answer:</span>
                    <span class="meta-val ${isCorrect ? 'correct-val' : 'incorrect-val'}">${userAns}</span>
                </div>
                ${!isCorrect ? `
                <div class="meta-row">
                    <span class="meta-lbl">Correct:</span>
                    <span class="meta-val correct-val">${q.answer}</span>
                </div>
                ` : ''}
            </div>
        `;
        reviewElems.questionsContainer.appendChild(item);
    });
}
function startRetake() {
    if (state.incorrectIds.length === 0) return;
    let retakeQuestions = state.originalQuestions.filter(q => state.incorrectIds.includes(q.id));
    state.questions = shuffleArray(retakeQuestions).map(q => {
        return {
            ...q,
            options: shuffleArray([...q.options])
        };
    });
    state.currentIndex = 0;
    state.mode = 'retake';
    setupExamUI();
    examElems.termDisplay.textContent = `${state.term} (Retake)`;
    switchView('exam');
    renderQuestion();
}
function resetToHome() {
    state = {
        subject: '',
        subjectName: '',
        term: '',
        questions: [],
        originalQuestions: [],
        currentIndex: 0,
        userAnswers: {},
        mode: 'exam',
        incorrectIds: []
    };
    homeElems.termBtns.forEach(b => b.classList.remove('selected'));
    homeElems.examSelect.value = '';
    homeElems.startBtn.disabled = true;
    navElems.termDisplay.innerHTML = '';
    reviewElems.scoreCircle.setAttribute('stroke-dasharray', `0, 100`);
    switchView('home');
}
function animateValue(obj, start, end, duration) {
    let startTimestamp = null;
    const step = (timestamp) => {
        if (!startTimestamp) startTimestamp = timestamp;
        const progress = Math.min((timestamp - startTimestamp) / duration, 1);
        obj.innerHTML = Math.floor(progress * (end - start) + start);
        if (progress < 1) {
            window.requestAnimationFrame(step);
        }
    };
    window.requestAnimationFrame(step);
}
