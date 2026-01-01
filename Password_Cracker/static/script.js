/**
 * Password Strength Checker - Frontend JavaScript
 * Handles user interaction and API communication
 */

// DOM Elements
const passwordInput = document.getElementById('passwordInput');
const toggleVisibility = document.getElementById('toggleVisibility');
const results = document.getElementById('results');
const strengthBadge = document.getElementById('strengthBadge');
const progressBar = document.getElementById('progressBar');
const strengthScore = document.getElementById('strengthScore');
const explanation = document.getElementById('explanation');
const passwordLength = document.getElementById('passwordLength');
const charSetSize = document.getElementById('charSetSize');
const combinations = document.getElementById('combinations');
const crackTime = document.getElementById('crackTime');
const lowercaseIcon = document.getElementById('lowercaseIcon');
const uppercaseIcon = document.getElementById('uppercaseIcon');
const numbersIcon = document.getElementById('numbersIcon');
const specialIcon = document.getElementById('specialIcon');

// Debounce function to limit API calls
let debounceTimer;
const DEBOUNCE_DELAY = 300; // milliseconds

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Password input event listener
    passwordInput.addEventListener('input', handlePasswordInput);
    
    // Toggle visibility button
    toggleVisibility.addEventListener('click', togglePasswordVisibility);
});

/**
 * Handle password input with debouncing
 */
function handlePasswordInput() {
    const password = passwordInput.value;
    
    // Clear previous timer
    clearTimeout(debounceTimer);
    
    // Hide results if password is empty
    if (!password) {
        results.classList.add('hidden');
        return;
    }
    
    // Debounce API call
    debounceTimer = setTimeout(() => {
        checkPasswordStrength(password);
    }, DEBOUNCE_DELAY);
}

/**
 * Toggle password visibility
 */
function togglePasswordVisibility() {
    const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
    passwordInput.setAttribute('type', type);
    toggleVisibility.textContent = type === 'password' ? '👁️' : '🙈';
}

/**
 * Check password strength via API
 */
async function checkPasswordStrength(password) {
    try {
        const response = await fetch('/api/check', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ password: password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            console.error('Error:', data.error);
            showError('Failed to analyze password. Please try again.');
        }
    } catch (error) {
        console.error('Network error:', error);
        showError('Network error. Please check your connection.');
    }
}

/**
 * Display results on the page
 */
function displayResults(data) {
    // Show results section
    results.classList.remove('hidden');
    
    // Update strength badge and progress bar
    const strength = data.strength.toLowerCase().replace(/\s+/g, '-');
    strengthBadge.textContent = getStrengthEmoji(data.strength) + ' ' + data.strength;
    strengthBadge.className = 'strength-badge ' + strength;
    
    // Update progress bar
    progressBar.className = 'progress-bar ' + strength;
    
    // Update score
    strengthScore.textContent = `Score: ${data.score}/100`;
    
    // Update explanation
    explanation.textContent = data.explanation;
    
    // Update brute-force information
    passwordLength.textContent = data.analysis.length;
    charSetSize.textContent = formatNumber(data.brute_force.character_set_size);
    combinations.textContent = formatNumber(data.brute_force.combinations);
    
    // Handle formatted_time (can be dict or string)
    const timeData = data.brute_force.formatted_time;
    if (typeof timeData === 'object' && timeData.display) {
        crackTime.textContent = timeData.display;
    } else if (typeof timeData === 'string') {
        crackTime.textContent = timeData;
    } else {
        crackTime.textContent = 'Calculating...';
    }
    
    // Update character analysis icons
    updateAnalysisIcons(data.analysis);
}

/**
 * Get emoji for strength level
 */
function getStrengthEmoji(strength) {
    const emojiMap = {
        'Very Weak': '❌',
        'Weak': '⚠️',
        'Moderate': '✅',
        'Strong': '🔐',
        'Very Strong': '🛡️'
    };
    return emojiMap[strength] || '❓';
}

/**
 * Update character analysis icons
 */
function updateAnalysisIcons(analysis) {
    lowercaseIcon.textContent = analysis.has_lowercase ? '✅' : '❌';
    uppercaseIcon.textContent = analysis.has_uppercase ? '✅' : '❌';
    numbersIcon.textContent = analysis.has_numbers ? '✅' : '❌';
    specialIcon.textContent = analysis.has_special ? '✅' : '❌';
}

/**
 * Format large numbers with scientific notation if needed
 */
function formatNumber(num) {
    if (num === 0) return '0';
    if (num < 1000) return num.toString();
    if (num < 1000000) return (num / 1000).toFixed(2) + 'K';
    if (num < 1000000000) return (num / 1000000).toFixed(2) + 'M';
    if (num < 1000000000000) return (num / 1000000000).toFixed(2) + 'B';
    return num.toExponential(2);
}

/**
 * Show error message
 */
function showError(message) {
    explanation.textContent = message;
    explanation.style.color = '#f44336';
}

