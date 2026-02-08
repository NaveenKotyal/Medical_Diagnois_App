/**
 * CliniSight AI - Frontend Application
 * Handles UI interactions and API communication
 */

// API Configuration
const API_BASE_URL = window.location.origin;

// DOM Elements
const symptomInput = document.getElementById('symptom-input');
const charCount = document.getElementById('char-count');
const analyzeBtn = document.getElementById('analyze-btn');
const resultsSection = document.getElementById('results-section');
const symptomsList = document.getElementById('symptoms-list');
const diagnosisContent = document.getElementById('diagnosis-content');
const summaryContent = document.getElementById('summary-content');
const articlesList = document.getElementById('articles-list');
const statusIndicator = document.getElementById('status-indicator');

// Initialize Application
document.addEventListener('DOMContentLoaded', () => {
    initializeParticles();
    initializeEventListeners();
    checkAPIHealth();
});

/**
 * Create floating particles for background effect
 */
function initializeParticles() {
    const container = document.getElementById('particles');
    const particleCount = 20;

    for (let i = 0; i < particleCount; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        particle.style.left = `${Math.random() * 100}%`;
        particle.style.animationDelay = `${Math.random() * 20}s`;
        particle.style.animationDuration = `${15 + Math.random() * 10}s`;
        container.appendChild(particle);
    }
}

/**
 * Initialize all event listeners
 */
function initializeEventListeners() {
    // Character counter
    symptomInput.addEventListener('input', () => {
        charCount.textContent = symptomInput.value.length;
    });

    // Analyze button
    analyzeBtn.addEventListener('click', handleAnalysis);

    // Quick symptom chips
    document.querySelectorAll('.symptom-chip').forEach(chip => {
        chip.addEventListener('click', () => {
            const symptom = chip.dataset.symptom;
            const currentText = symptomInput.value.trim();
            
            if (currentText) {
                if (!currentText.toLowerCase().includes(symptom)) {
                    symptomInput.value = `${currentText}, ${symptom}`;
                }
            } else {
                symptomInput.value = `I am experiencing ${symptom}`;
            }
            
            charCount.textContent = symptomInput.value.length;
            symptomInput.focus();
        });
    });

    // Enter key to submit
    symptomInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && e.ctrlKey) {
            handleAnalysis();
        }
    });
}

/**
 * Check API health status
 */
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/health`);
        if (response.ok) {
            updateStatus('online');
        } else {
            updateStatus('offline');
        }
    } catch (error) {
        updateStatus('offline');
    }
}

/**
 * Update status indicator
 */
function updateStatus(status) {
    const dot = statusIndicator.querySelector('.status-dot');
    const text = statusIndicator.querySelector('.status-text');
    
    if (status === 'online') {
        dot.style.background = '#10B981';
        text.textContent = 'Online';
    } else {
        dot.style.background = '#EF4444';
        text.textContent = 'Offline';
    }
}

/**
 * Handle symptom analysis
 */
async function handleAnalysis() {
    const description = symptomInput.value.trim();
    
    if (!description) {
        showNotification('Please describe your symptoms first.', 'warning');
        symptomInput.focus();
        return;
    }

    if (description.length < 10) {
        showNotification('Please provide a more detailed description.', 'warning');
        return;
    }

    // Set loading state
    setLoading(true);

    try {
        const response = await fetch(`${API_BASE_URL}/api/diagnosis`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ description }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        displayResults(data);
        
    } catch (error) {
        console.error('Analysis error:', error);
        showNotification('Failed to analyze symptoms. Please try again.', 'error');
    } finally {
        setLoading(false);
    }
}

/**
 * Set loading state for button
 */
function setLoading(loading) {
    if (loading) {
        analyzeBtn.classList.add('loading');
        analyzeBtn.disabled = true;
    } else {
        analyzeBtn.classList.remove('loading');
        analyzeBtn.disabled = false;
    }
}

/**
 * Display analysis results
 */
function displayResults(data) {
    resultsSection.style.display = 'flex';
    
    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);

    // Display detected symptoms
    displaySymptoms(data.symptoms_detected || []);
    
    // Display diagnosis
    displayDiagnosis(data.diagnosis || 'No diagnosis available.');
    
    // Display summary
    displaySummary(data.summary || 'No summary available.');
    
    // Display articles
    displayArticles(data.pubmed_articles || []);
}

/**
 * Display detected symptoms
 */
function displaySymptoms(symptoms) {
    if (symptoms.length === 0) {
        symptomsList.innerHTML = `
            <div class="symptom-tag" style="opacity: 0.7;">
                <svg viewBox="0 0 16 16" fill="currentColor">
                    <path d="M8 15A7 7 0 1 1 8 1a7 7 0 0 1 0 14zm0 1A8 8 0 1 0 8 0a8 8 0 0 0 0 16z"/>
                    <path d="M7.002 11a1 1 0 1 1 2 0 1 1 0 0 1-2 0zM7.1 4.995a.905.905 0 1 1 1.8 0l-.35 3.507a.552.552 0 0 1-1.1 0L7.1 4.995z"/>
                </svg>
                No specific symptoms detected
            </div>
        `;
        return;
    }

    symptomsList.innerHTML = symptoms.map((symptom, index) => `
        <span class="symptom-tag" style="animation-delay: ${index * 0.1}s">
            <svg viewBox="0 0 16 16" fill="currentColor">
                <path d="M16 8A8 8 0 1 1 0 8a8 8 0 0 1 16 0zm-3.97-3.03a.75.75 0 0 0-1.08.022L7.477 9.417 5.384 7.323a.75.75 0 0 0-1.06 1.06L6.97 11.03a.75.75 0 0 0 1.079-.02l3.992-4.99a.75.75 0 0 0-.01-1.05z"/>
            </svg>
            ${capitalizeFirst(symptom)}
        </span>
    `).join('');
}

/**
 * Display AI diagnosis
 */
function displayDiagnosis(diagnosis) {
    // Convert markdown-like formatting to HTML
    const formatted = formatText(diagnosis);
    diagnosisContent.innerHTML = formatted;
}

/**
 * Display research summary
 */
function displaySummary(summary) {
    const formatted = formatText(summary);
    summaryContent.innerHTML = formatted;
}

/**
 * Display PubMed articles
 */
function displayArticles(articles) {
    if (articles.length === 0) {
        articlesList.innerHTML = `
            <div class="article-item" style="opacity: 0.7; text-align: center;">
                <p style="color: var(--gray-400);">No related research articles found.</p>
            </div>
        `;
        return;
    }

    articlesList.innerHTML = articles.map(article => `
        <div class="article-item">
            <div class="article-title">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
                    <path d="M1 2.828c.885-.37 2.154-.769 3.388-.893 1.33-.134 2.458.063 3.112.752v9.746c-.935-.53-2.12-.603-3.213-.493-1.18.12-2.37.461-3.287.811V2.828zm7.5-.141c.654-.689 1.782-.886 3.112-.752 1.234.124 2.503.523 3.388.893v9.923c-.918-.35-2.107-.692-3.287-.81-1.094-.111-2.278-.039-3.213.492V2.687zM8 1.783C7.015.936 5.587.81 4.287.94c-1.514.153-3.042.672-3.994 1.105A.5.5 0 0 0 0 2.5v11a.5.5 0 0 0 .707.455c.882-.4 2.303-.881 3.68-1.02 1.409-.142 2.59.087 3.223.877a.5.5 0 0 0 .78 0c.633-.79 1.814-1.019 3.222-.877 1.378.139 2.8.62 3.681 1.02A.5.5 0 0 0 16 13.5v-11a.5.5 0 0 0-.293-.455c-.952-.433-2.48-.952-3.994-1.105C10.413.809 8.985.936 8 1.783z"/>
                </svg>
                ${escapeHtml(article.title)}
            </div>
            <div class="article-meta">
                <span>
                    <svg width="12" height="12" viewBox="0 0 16 16" fill="currentColor">
                        <path d="M3 14s-1 0-1-1 1-4 6-4 6 3 6 4-1 1-1 1H3zm5-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/>
                    </svg>
                    ${escapeHtml(article.authors.slice(0, 2).join(', '))}${article.authors.length > 2 ? ' et al.' : ''}
                </span>
                <span>
                    <svg width="12" height="12" viewBox="0 0 16 16" fill="currentColor">
                        <path d="M11 6.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm-3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm-5 3a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1z"/>
                        <path d="M3.5 0a.5.5 0 0 1 .5.5V1h8V.5a.5.5 0 0 1 1 0V1h1a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2h1V.5a.5.5 0 0 1 .5-.5zM1 4v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V4H1z"/>
                    </svg>
                    ${escapeHtml(article.publication_date)}
                </span>
            </div>
            <p class="article-abstract">${escapeHtml(article.abstract)}</p>
            <a href="${escapeHtml(article.article_url)}" target="_blank" rel="noopener noreferrer" class="article-link">
                <svg width="14" height="14" viewBox="0 0 16 16" fill="currentColor">
                    <path fill-rule="evenodd" d="M8.636 3.5a.5.5 0 0 0-.5-.5H1.5A1.5 1.5 0 0 0 0 4.5v10A1.5 1.5 0 0 0 1.5 16h10a1.5 1.5 0 0 0 1.5-1.5V7.864a.5.5 0 0 0-1 0V14.5a.5.5 0 0 1-.5.5h-10a.5.5 0 0 1-.5-.5v-10a.5.5 0 0 1 .5-.5h6.636a.5.5 0 0 0 .5-.5z"/>
                    <path fill-rule="evenodd" d="M16 .5a.5.5 0 0 0-.5-.5h-5a.5.5 0 0 0 0 1h3.793L6.146 9.146a.5.5 0 1 0 .708.708L15 1.707V5.5a.5.5 0 0 0 1 0v-5z"/>
                </svg>
                Read on PubMed
            </a>
        </div>
    `).join('');
}

/**
 * Format text with basic markdown support
 */
function formatText(text) {
    if (!text) return '';
    
    return escapeHtml(text)
        // Bold text
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        // Numbered lists
        .replace(/^(\d+\.\s)/gm, '<br><strong>$1</strong>')
        // Bullet points
        .replace(/^[-•]\s/gm, '<br>• ')
        // Line breaks
        .replace(/\n\n/g, '<br><br>')
        .replace(/\n/g, '<br>');
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Capitalize first letter
 */
function capitalizeFirst(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}

/**
 * Show notification toast
 */
function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existing = document.querySelector('.notification');
    if (existing) existing.remove();

    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span>${message}</span>
        <button onclick="this.parentElement.remove()">&times;</button>
    `;
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        bottom: 20px;
        right: 20px;
        padding: 16px 24px;
        background: ${type === 'error' ? '#EF4444' : type === 'warning' ? '#F59E0B' : '#6366F1'};
        color: white;
        border-radius: 8px;
        display: flex;
        align-items: center;
        gap: 12px;
        font-size: 14px;
        font-weight: 500;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
    `;

    // Add animation keyframes
    if (!document.getElementById('notification-styles')) {
        const style = document.createElement('style');
        style.id = 'notification-styles';
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            .notification button {
                background: none;
                border: none;
                color: white;
                font-size: 20px;
                cursor: pointer;
                opacity: 0.8;
            }
            .notification button:hover { opacity: 1; }
        `;
        document.head.appendChild(style);
    }

    document.body.appendChild(notification);

    // Auto remove after 5 seconds
    setTimeout(() => {
        if (notification.parentElement) {
            notification.style.animation = 'slideIn 0.3s ease-out reverse';
            setTimeout(() => notification.remove(), 300);
        }
    }, 5000);
}
