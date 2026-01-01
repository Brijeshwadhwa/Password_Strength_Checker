"""
Password Strength Calculator Module

This module provides functions to:
1. Calculate password strength based on length and character variety
2. Estimate brute-force attack time
"""

import re
import math


def analyze_password(password):
    """
    Analyze password characteristics.
    
    Returns:
        dict: Contains boolean flags for character types and length
    """
    has_lowercase = bool(re.search(r'[a-z]', password))
    has_uppercase = bool(re.search(r'[A-Z]', password))
    has_numbers = bool(re.search(r'[0-9]', password))
    has_special = bool(re.search(r'[^a-zA-Z0-9]', password))
    
    return {
        'length': len(password),
        'has_lowercase': has_lowercase,
        'has_uppercase': has_uppercase,
        'has_numbers': has_numbers,
        'has_special': has_special
    }


def calculate_character_set_size(analysis):
    """
    Calculate the size of the character set used in the password.
    
    Args:
        analysis: Dictionary from analyze_password()
    
    Returns:
        int: Size of character set
    """
    size = 0
    if analysis['has_lowercase']:
        size += 26  # a-z
    if analysis['has_uppercase']:
        size += 26  # A-Z
    if analysis['has_numbers']:
        size += 10  # 0-9
    if analysis['has_special']:
        # Common special characters: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
        # Approximately 32 common special characters
        size += 32
    
    return size


def calculate_strength_score(analysis):
    """
    Calculate password strength score based on length and character variety.
    
    Args:
        analysis: Dictionary from analyze_password()
    
    Returns:
        tuple: (score out of 100, strength_level, explanation)
    """
    length = analysis['length']
    char_types = sum([
        analysis['has_lowercase'],
        analysis['has_uppercase'],
        analysis['has_numbers'],
        analysis['has_special']
    ])
    
    # Base score from length (0-50 points)
    if length < 6:
        length_score = 0
    elif length < 8:
        length_score = 10
    elif length < 12:
        length_score = 20
    elif length < 16:
        length_score = 35
    else:
        length_score = 50
    
    # Character variety score (0-30 points)
    if char_types == 1:
        variety_score = 0
    elif char_types == 2:
        variety_score = 10
    elif char_types == 3:
        variety_score = 20
    else:
        variety_score = 30
    
    # Bonus for very long passwords (0-20 points)
    if length >= 20:
        bonus = 20
    elif length >= 16:
        bonus = 15
    elif length >= 12:
        bonus = 10
    else:
        bonus = 0
    
    total_score = length_score + variety_score + bonus
    
    # Determine strength level
    if total_score < 20:
        strength_level = "Very Weak"
    elif total_score < 40:
        strength_level = "Weak"
    elif total_score < 60:
        strength_level = "Moderate"
    elif total_score < 80:
        strength_level = "Strong"
    else:
        strength_level = "Very Strong"
    
    # Generate explanation
    explanations = []
    if length < 6:
        explanations.append("Password is too short (minimum 6 characters recommended)")
    elif length < 8:
        explanations.append("Password is short")
    elif length >= 16:
        explanations.append(f"Excellent length ({length} characters)")
    else:
        explanations.append(f"Good length ({length} characters)")
    
    if char_types == 1:
        explanations.append("Uses only one character type - very vulnerable")
    elif char_types == 2:
        explanations.append("Uses two character types - consider adding more variety")
    elif char_types == 3:
        explanations.append("Uses three character types - good variety")
    else:
        explanations.append("Uses all four character types - excellent variety")
    
    if not analysis['has_lowercase']:
        explanations.append("Missing lowercase letters")
    if not analysis['has_uppercase']:
        explanations.append("Missing uppercase letters")
    if not analysis['has_numbers']:
        explanations.append("Missing numbers")
    if not analysis['has_special']:
        explanations.append("Missing special characters")
    
    explanation = " | ".join(explanations)
    
    return total_score, strength_level, explanation


def estimate_brute_force_time(password):
    """
    Estimate brute-force attack time based on password characteristics.
    
    Assumptions:
    - Attacker speed: 10 billion guesses per second (10^10)
    - Character set size is calculated from actual password content
    
    Args:
        password: The password to analyze
    
    Returns:
        dict: Contains combinations, time estimates in various units
    """
    if not password:
        return {
            'combinations': 0,
            'seconds': 0,
            'formatted_time': format_time(0),
            'character_set_size': 0,
            'length': 0
        }
    
    analysis = analyze_password(password)
    char_set_size = calculate_character_set_size(analysis)
    length = analysis['length']
    
    # Calculate total possible combinations
    # combinations = character_set_size ^ password_length
    combinations = char_set_size ** length
    
    # Attacker speed: 10 billion guesses per second
    guesses_per_second = 10_000_000_000
    
    # Time in seconds (average case: half of all combinations)
    # Using average case for more realistic estimate
    seconds = (combinations / 2) / guesses_per_second
    
    # Format time in human-readable units
    formatted_time = format_time(seconds)
    
    return {
        'combinations': combinations,
        'seconds': seconds,
        'formatted_time': formatted_time,
        'character_set_size': char_set_size,
        'length': length
    }


def format_time(seconds):
    """
    Format time in seconds to human-readable format.
    
    Returns:
        dict: Time broken down into seconds, minutes, hours, days, years
    """
    if seconds <= 0:
        return {
            'seconds': 0,
            'minutes': 0,
            'hours': 0,
            'days': 0,
            'years': 0,
            'display': 'Instant'
        }
    
    # Calculate time units
    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365.25
    
    # Build display string
    time_parts = []
    
    if years >= 1:
        if years >= 1_000_000:
            time_parts.append(f"{years:.2e} years")
        else:
            time_parts.append(f"{years:.2f} years")
    
    if days >= 1 and years < 1:
        if days >= 1_000:
            time_parts.append(f"{days:.2e} days")
        else:
            time_parts.append(f"{days:.2f} days")
    
    if hours >= 1 and days < 1:
        if hours >= 1_000:
            time_parts.append(f"{hours:.2e} hours")
        else:
            time_parts.append(f"{hours:.2f} hours")
    
    if minutes >= 1 and hours < 1:
        if minutes >= 1_000:
            time_parts.append(f"{minutes:.2e} minutes")
        else:
            time_parts.append(f"{minutes:.2f} minutes")
    
    if seconds < 60:
        if seconds < 1:
            time_parts.append(f"{seconds:.6f} seconds")
        else:
            time_parts.append(f"{seconds:.2f} seconds")
    
    display = " | ".join(time_parts) if time_parts else "Instant"
    
    return {
        'seconds': seconds,
        'minutes': minutes,
        'hours': hours,
        'days': days,
        'years': years,
        'display': display
    }


def check_password_strength(password):
    """
    Main function to check password strength and estimate brute-force time.
    
    Args:
        password: The password to analyze
    
    Returns:
        dict: Complete analysis including strength, score, and brute-force estimates
    """
    if not password:
        return {
            'score': 0,
            'strength': 'Very Weak',
            'explanation': 'No password provided',
            'brute_force': estimate_brute_force_time(''),
            'analysis': {}
        }
    
    analysis = analyze_password(password)
    score, strength, explanation = calculate_strength_score(analysis)
    brute_force = estimate_brute_force_time(password)
    
    return {
        'score': score,
        'strength': strength,
        'explanation': explanation,
        'brute_force': brute_force,
        'analysis': analysis
    }

