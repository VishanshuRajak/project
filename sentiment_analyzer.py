"""
Sentiment Analysis Web Application
Flask-based web app that analyzes sentiment of user-entered text.
"""

from flask import Flask, render_template, request, jsonify
from textblob import TextBlob
import datetime
import json
from typing import Dict, Any

app = Flask(__name__)

# Store analysis history
analysis_history = []


class SentimentAnalyzer:
    """Handler for sentiment analysis operations."""
    
    @staticmethod
    def analyze_text(text: str) -> Dict[str, Any]:
        """
        Analyze sentiment of given text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary containing sentiment analysis results
        """
        if not text or not text.strip():
            return {
                'error': 'Please provide valid text for analysis',
                'success': False
            }
        
        try:
            # Create TextBlob object
            blob = TextBlob(text)
            
            # Get sentiment polarity and subjectivity
            polarity = blob.sentiment.polarity
            subjectivity = blob.sentiment.subjectivity
            
            # Classify sentiment based on polarity
            if polarity > 0.1:
                sentiment = 'Positive'
                emoji = '😊'
            elif polarity < -0.1:
                sentiment = 'Negative'
                emoji = '😞'
            else:
                sentiment = 'Neutral'
                emoji = '😐'
            
            # Determine intensity
            intensity = abs(polarity)
            if intensity > 0.6:
                intensity_level = 'Strong'
            elif intensity > 0.3:
                intensity_level = 'Moderate'
            else:
                intensity_level = 'Mild'
            
            # Determine subjectivity level
            if subjectivity > 0.6:
                subjectivity_level = 'Highly Subjective'
            elif subjectivity > 0.3:
                subjectivity_level = 'Moderately Subjective'
            else:
                subjectivity_level = 'Mostly Objective'
            
            result = {
                'success': True,
                'text': text,
                'sentiment': sentiment,
                'emoji': emoji,
                'polarity': round(polarity, 3),
                'subjectivity': round(subjectivity, 3),
                'intensity': intensity_level,
                'subjectivity_level': subjectivity_level,
                'word_count': len(text.split()),
                'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return result
            
        except Exception as e:
            return {
                'error': f'Analysis failed: {str(e)}',
                'success': False
            }
    
    @staticmethod
    def get_sentiment_description(polarity: float, subjectivity: float) -> str:
        """Generate human-readable description of sentiment."""
        descriptions = []
        
        if polarity > 0.5:
            descriptions.append("The text expresses very positive emotions.")
        elif polarity > 0.1:
            descriptions.append("The text has a positive tone.")
        elif polarity < -0.5:
            descriptions.append("The text expresses very negative emotions.")
        elif polarity < -0.1:
            descriptions.append("The text has a negative tone.")
        else:
            descriptions.append("The text is neutral in sentiment.")
        
        if subjectivity > 0.6:
            descriptions.append("It's highly opinionated and subjective.")
        elif subjectivity > 0.3:
            descriptions.append("It contains both facts and opinions.")
        else:
            descriptions.append("It's mostly factual and objective.")
        
        return " ".join(descriptions)


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """Endpoint for sentiment analysis."""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'success': False,
                'error': 'No text provided'
            }), 400
        
        # Perform analysis
        result = SentimentAnalyzer.analyze_text(text)
        
        if result.get('success'):
            # Add description
            result['description'] = SentimentAnalyzer.get_sentiment_description(
                result['polarity'],
                result['subjectivity']
            )
            
            # Store in history
            analysis_history.append(result)
            
            # Keep only last 50 analyses
            if len(analysis_history) > 50:
                analysis_history.pop(0)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/history')
def get_history():
    """Get analysis history."""
    return jsonify({
        'success': True,
        'history': analysis_history[-10:]  # Return last 10
    })


@app.route('/stats')
def get_stats():
    """Get statistics about analyzed texts."""
    if not analysis_history:
        return jsonify({
            'success': True,
            'message': 'No analysis history yet'
        })
    
    positive = sum(1 for a in analysis_history if a['sentiment'] == 'Positive')
    negative = sum(1 for a in analysis_history if a['sentiment'] == 'Negative')
    neutral = sum(1 for a in analysis_history if a['sentiment'] == 'Neutral')
    
    avg_polarity = sum(a['polarity'] for a in analysis_history) / len(analysis_history)
    avg_subjectivity = sum(a['subjectivity'] for a in analysis_history) / len(analysis_history)
    
    return jsonify({
        'success': True,
        'total_analyses': len(analysis_history),
        'positive_count': positive,
        'negative_count': negative,
        'neutral_count': neutral,
        'avg_polarity': round(avg_polarity, 3),
        'avg_subjectivity': round(avg_subjectivity, 3)
    })


# HTML Template
HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sentiment Analyzer</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
        }
        
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 10px;
            font-size: 2.5em;
        }
        
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-size: 1.1em;
        }
        
        .input-section {
            margin-bottom: 30px;
        }
        
        textarea {
            width: 100%;
            min-height: 150px;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            font-family: inherit;
            resize: vertical;
            transition: border-color 0.3s;
        }
        
        textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .button-group {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }
        
        button {
            flex: 1;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }
        
        .secondary-btn {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }
        
        .results {
            display: none;
            margin-top: 30px;
            padding: 25px;
            background: #f8f9fa;
            border-radius: 15px;
        }
        
        .results.show {
            display: block;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .sentiment-badge {
            display: inline-block;
            padding: 10px 20px;
            border-radius: 25px;
            font-size: 1.2em;
            font-weight: 600;
            margin: 15px 0;
        }
        
        .positive {
            background: #d4edda;
            color: #155724;
        }
        
        .negative {
            background: #f8d7da;
            color: #721c24;
        }
        
        .neutral {
            background: #d1ecf1;
            color: #0c5460;
        }
        
        .metric {
            margin: 15px 0;
        }
        
        .metric-label {
            font-weight: 600;
            color: #555;
            margin-bottom: 5px;
        }
        
        .progress-bar {
            height: 30px;
            background: #e9ecef;
            border-radius: 15px;
            overflow: hidden;
            position: relative;
        }
        
        .progress-fill {
            height: 100%;
            border-radius: 15px;
            transition: width 0.5s ease-out;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 600;
        }
        
        .polarity-fill {
            background: linear-gradient(90deg, #f5576c 0%, #ffa726 50%, #4caf50 100%);
        }
        
        .subjectivity-fill {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        }
        
        .description {
            margin-top: 20px;
            padding: 15px;
            background: white;
            border-radius: 10px;
            border-left: 4px solid #667eea;
            color: #555;
            line-height: 1.6;
        }
        
        .error {
            padding: 15px;
            background: #f8d7da;
            color: #721c24;
            border-radius: 10px;
            margin-top: 15px;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 20px;
        }
        
        .loading.show {
            display: block;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .footer {
            text-align: center;
            margin-top: 30px;
            color: #666;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎭 Sentiment Analyzer</h1>
        <p class="subtitle">Analyze the emotion and tone of any text</p>
        
        <div class="input-section">
            <textarea id="textInput" placeholder="Enter your text here... Try typing something positive, negative, or neutral!"></textarea>
            <div class="button-group">
                <button id="analyzeBtn" onclick="analyzeText()">Analyze Sentiment</button>
                <button class="secondary-btn" onclick="clearAll()">Clear</button>
            </div>
        </div>
        
        <div class="loading" id="loading">
            <div class="spinner"></div>
            <p style="margin-top: 15px;">Analyzing...</p>
        </div>
        
        <div class="results" id="results">
            <h2 style="margin-bottom: 20px;">Analysis Results</h2>
            
            <div style="text-align: center;">
                <div class="sentiment-badge" id="sentimentBadge"></div>
            </div>
            
            <div class="metric">
                <div class="metric-label">Polarity Score (Negative ← → Positive)</div>
                <div class="progress-bar">
                    <div class="progress-fill polarity-fill" id="polarityBar"></div>
                </div>
            </div>
            
            <div class="metric">
                <div class="metric-label">Subjectivity Score (Objective ← → Subjective)</div>
                <div class="progress-bar">
                    <div class="progress-fill subjectivity-fill" id="subjectivityBar"></div>
                </div>
            </div>
            
            <div class="description" id="description"></div>
        </div>
        
        <div class="footer">
            Made with ❤️ using Flask & TextBlob
        </div>
    </div>
    
    <script>
        async function analyzeText() {
            const textInput = document.getElementById('textInput');
            const text = textInput.value.trim();
            
            if (!text) {
                alert('Please enter some text to analyze!');
                return;
            }
            
            // Show loading
            document.getElementById('loading').classList.add('show');
            document.getElementById('results').classList.remove('show');
            document.getElementById('analyzeBtn').disabled = true;
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ text: text })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayResults(data);
                } else {
                    alert('Error: ' + (data.error || 'Analysis failed'));
                }
            } catch (error) {
                alert('Error: ' + error.message);
            } finally {
                document.getElementById('loading').classList.remove('show');
                document.getElementById('analyzeBtn').disabled = false;
            }
        }
        
        function displayResults(data) {
            // Show results container
            const results = document.getElementById('results');
            results.classList.add('show');
            
            // Update sentiment badge
            const badge = document.getElementById('sentimentBadge');
            badge.textContent = `${data.emoji} ${data.sentiment} (${data.intensity})`;
            badge.className = `sentiment-badge ${data.sentiment.toLowerCase()}`;
            
            // Update polarity bar
            const polarityBar = document.getElementById('polarityBar');
            const polarityPercent = ((data.polarity + 1) / 2) * 100;
            polarityBar.style.width = polarityPercent + '%';
            polarityBar.textContent = data.polarity;
            
            // Update subjectivity bar
            const subjectivityBar = document.getElementById('subjectivityBar');
            const subjectivityPercent = data.subjectivity * 100;
            subjectivityBar.style.width = subjectivityPercent + '%';
            subjectivityBar.textContent = data.subjectivity;
            
            // Update description
            const description = document.getElementById('description');
            description.innerHTML = `
                <strong>Analysis:</strong> ${data.description}<br><br>
                <strong>Word Count:</strong> ${data.word_count}<br>
                <strong>Intensity:</strong> ${data.intensity}<br>
                <strong>Subjectivity Level:</strong> ${data.subjectivity_level}
            `;
        }
        
        function clearAll() {
            document.getElementById('textInput').value = '';
            document.getElementById('results').classList.remove('show');
        }
        
        // Allow Enter key to submit (with Shift+Enter for new line)
        document.getElementById('textInput').addEventListener('keydown', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                analyzeText();
            }
        });
    </script>
</body>
</html>'''


# Create templates directory and save HTML
import os

def setup_templates():
    """Create templates directory and save HTML template."""
    os.makedirs('templates', exist_ok=True)
    with open('templates/index.html', 'w', encoding='utf-8') as f:
        f.write(HTML_TEMPLATE)


if __name__ == '__main__':
    setup_templates()
    print("\n" + "=" * 60)
    print("SENTIMENT ANALYSIS WEB APPLICATION")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("\nPress Ctrl+C to stop the server.\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
