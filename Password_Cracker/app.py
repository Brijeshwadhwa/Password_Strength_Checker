"""
Flask Backend for Password Strength Checker

This is the main Flask application that serves the password strength checker website.
"""

from flask import Flask, render_template, request, jsonify
from strength import check_password_strength

app = Flask(__name__)


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/api/check', methods=['POST'])
def check_password():
    """
    API endpoint to check password strength.
    
    Expects JSON with 'password' field.
    Returns JSON with strength analysis.
    """
    try:
        data = request.get_json()
        password = data.get('password', '')
        
        # Security: Never log the password
        result = check_password_strength(password)
        
        # Format the response
        response = {
            'success': True,
            'score': result['score'],
            'strength': result['strength'],
            'explanation': result['explanation'],
            'brute_force': {
                'combinations': result['brute_force']['combinations'],
                'formatted_time': result['brute_force']['formatted_time'],
                'time_breakdown': result['brute_force']['formatted_time'],
                'character_set_size': result['brute_force']['character_set_size'],
                'length': result['brute_force']['length']
            },
            'analysis': {
                'length': result['analysis']['length'],
                'has_lowercase': result['analysis']['has_lowercase'],
                'has_uppercase': result['analysis']['has_uppercase'],
                'has_numbers': result['analysis']['has_numbers'],
                'has_special': result['analysis']['has_special']
            }
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'An error occurred while analyzing the password.'
        }), 500


if __name__ == '__main__':
    # Run in debug mode for development
    # In production, use a proper WSGI server like Gunicorn
    app.run(debug=True, host='127.0.0.1', port=8080)
