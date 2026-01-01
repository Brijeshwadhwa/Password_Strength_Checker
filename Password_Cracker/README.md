# 🔐 Password Strength Checker

A professional, production-quality web application that evaluates password strength and estimates brute-force attack time. Built with Python Flask backend and modern HTML/CSS/JavaScript frontend.

## 🎯 Features

- **Real-time Password Strength Analysis** - Instant feedback as you type
- **Brute-Force Attack Estimation** - Calculates time required to crack passwords
- **Character Variety Analysis** - Checks for lowercase, uppercase, numbers, and special characters
- **Dark Mode Professional UI** - Modern, clean, and responsive design
- **Security-First** - Passwords are never stored, logged, or transmitted externally
- **No External Dependencies** - Uses only mathematical calculations, no password dictionaries

## 📋 Requirements

- Python 3.7 or higher
- Flask 3.0.0 or higher

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Access the Website

Open your browser and navigate to:
```
http://localhost:5000
```

## 📁 Project Structure

```
password-strength-website/
├── app.py                 # Flask backend application
├── strength.py            # Password strength calculation logic
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # Dark mode styling
    └── script.js         # Frontend JavaScript
```

## 🔬 How Password Strength is Calculated

The password strength algorithm evaluates passwords based on two main factors:

### 1. Length Score (0-50 points)
- **0 points**: Less than 6 characters
- **10 points**: 6-7 characters
- **20 points**: 8-11 characters
- **35 points**: 12-15 characters
- **50 points**: 16+ characters

### 2. Character Variety Score (0-30 points)
- **0 points**: Only one character type
- **10 points**: Two character types
- **20 points**: Three character types
- **30 points**: All four character types (lowercase, uppercase, numbers, special)

### 3. Length Bonus (0-20 points)
- **0 points**: Less than 12 characters
- **10 points**: 12-15 characters
- **15 points**: 16-19 characters
- **20 points**: 20+ characters

### Strength Ratings

Based on the total score (0-100):
- **❌ Very Weak**: 0-19 points
- **⚠️ Weak**: 20-39 points
- **✅ Moderate**: 40-59 points
- **🔐 Strong**: 60-79 points
- **🛡️ Very Strong**: 80-100 points

## ⏱️ How Brute-Force Time is Estimated

The brute-force attack time estimation uses real cryptographic mathematics:

### Formula

```
Total Combinations = (Character Set Size) ^ (Password Length)
Estimated Time = (Total Combinations / 2) / (10 billion guesses/second)
```

### Assumptions

- **Attacker Speed**: 10 billion guesses per second (10^10)
- **Average Case**: Uses half of all possible combinations (more realistic than worst-case)
- **Character Set Size**: Calculated from actual password content:
  - Lowercase letters (a-z): +26
  - Uppercase letters (A-Z): +26
  - Numbers (0-9): +10
  - Special characters: +32

### Example Calculation

For password `"P@ssw0rd"`:
- Length: 8 characters
- Character set: 26 (lowercase) + 26 (uppercase) + 10 (numbers) + 32 (special) = 94
- Combinations: 94^8 = 6,095,689,385,410,816
- Time: (6,095,689,385,410,816 / 2) / 10,000,000,000 ≈ 304,784 seconds ≈ 3.5 days

## 🔒 Security Features

- **No Password Storage**: Passwords are never saved to disk or database
- **No Logging**: Passwords are never logged in server logs
- **No External APIs**: All analysis is performed locally
- **No Dictionary Files**: Uses only mathematical calculations
- **Secure Input Handling**: Proper input validation and sanitization

## 🎨 UI Features

- **Dark Mode**: Professional dark theme with gradient backgrounds
- **Real-time Updates**: Instant feedback as you type (with debouncing)
- **Progress Bar**: Visual strength indicator
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Accessibility**: Proper ARIA labels and keyboard navigation

## 🛠️ Development

### Running in Development Mode

The application runs in debug mode by default:

```bash
python app.py
```

### Production Deployment

For production, use a proper WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📝 API Endpoint

### POST `/api/check`

Check password strength.

**Request:**
```json
{
  "password": "YourPassword123!"
}
```

**Response:**
```json
{
  "success": true,
  "score": 85,
  "strength": "Very Strong",
  "explanation": "Excellent length (16 characters) | Uses all four character types - excellent variety",
  "brute_force": {
    "combinations": 12345678901234567890,
    "formatted_time": {
      "display": "1.23e+10 years",
      "seconds": 388800000000000,
      "minutes": 6480000000000,
      "hours": 108000000000,
      "days": 4500000000,
      "years": 12328767.12
    },
    "character_set_size": 94,
    "length": 16
  },
  "analysis": {
    "length": 16,
    "has_lowercase": true,
    "has_uppercase": true,
    "has_numbers": true,
    "has_special": true
  }
}
```

## 🐛 Troubleshooting

### Port Already in Use

If port 5000 is already in use, modify `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change port number
```

### Module Not Found Error

Ensure you're in the project directory and have installed dependencies:

```bash
cd password-strength-website
pip install -r requirements.txt
```

## 📄 License

This project is open source and available for educational and portfolio purposes.

## 👨‍💻 Author

Built as a portfolio-level security project demonstrating:
- Full-stack web development
- Security best practices
- Cryptographic mathematics
- Modern UI/UX design

---

**Note**: This tool is for educational purposes. Always follow your organization's password policies and security guidelines.

