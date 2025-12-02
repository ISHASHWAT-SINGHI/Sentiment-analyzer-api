from flask import Flask, request, jsonify, render_template_string
from textblob import TextBlob

app = Flask(__name__)

# HTML + CSS + JavaScript in one string
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Sentiment Analyzer</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            margin: 0;
            padding: 20px;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            background: white;
            border-radius: 15px;
            padding: 30px;
            width: 100%;
            max-width: 600px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }
        h1 {
            color: #333;
            text-align: center;
            margin-bottom: 20px;
        }
        textarea {
            width: 100%;
            height: 120px;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            resize: vertical;
            margin-bottom: 15px;
        }
        button {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            padding: 15px 25px;
            font-size: 16px;
            border-radius: 10px;
            cursor: pointer;
            width: 100%;
            font-weight: bold;
        }
        button:hover {
            opacity: 0.9;
        }
        .result {
            margin-top: 20px;
            padding: 20px;
            border-radius: 10px;
            display: none;
        }
        .positive { background: #d4edda; color: #155724; }
        .negative { background: #f8d7da; color: #721c24; }
        .neutral { background: #fff3cd; color: #856404; }
        .emoji { font-size: 24px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 Sentiment Analyzer</h1>
        <textarea id="textInput" placeholder="Type your text here...">I love this product! It's amazing!</textarea>
        <button onclick="analyze()">Analyze Sentiment</button>
        
        <div id="loading" style="text-align: center; display: none;">
            <p>Analyzing... ⏳</p>
        </div>
        
        <div id="result" class="result">
            <h3>Result:</h3>
            <p><strong>Text:</strong> <span id="resultText"></span></p>
            <p><strong>Sentiment:</strong> <span id="resultSentiment"></span> <span id="emoji" class="emoji"></span></p>
            <p><strong>Score:</strong> <span id="resultScore"></span> (Range: -1 to 1)</p>
        </div>
    </div>

    <script>
        async function analyze() {
            const text = document.getElementById('textInput').value;
            if (!text.trim()) {
                alert('Please enter some text!');
                return;
            }
            
            // Show loading
            document.getElementById('loading').style.display = 'block';
            document.getElementById('result').style.display = 'none';
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({text: text})
                });
                
                const data = await response.json();
                
                // Display results
                document.getElementById('resultText').textContent = data.text;
                document.getElementById('resultSentiment').textContent = data.sentiment;
                document.getElementById('resultScore').textContent = data.score;
                
                // Set emoji
                const emoji = document.getElementById('emoji');
                if (data.sentiment.includes('Positive')) emoji.textContent = '😊';
                else if (data.sentiment.includes('Negative')) emoji.textContent = '😠';
                else emoji.textContent = '😐';
                
                // Set result style
                const resultDiv = document.getElementById('result');
                resultDiv.className = 'result ';
                if (data.sentiment.includes('Positive')) resultDiv.className += 'positive';
                else if (data.sentiment.includes('Negative')) resultDiv.className += 'negative';
                else resultDiv.className += 'neutral';
                
                // Show result
                document.getElementById('loading').style.display = 'none';
                document.getElementById('result').style.display = 'block';
                
            } catch (error) {
                document.getElementById('loading').style.display = 'none';
                alert('Error analyzing text. Please try again.');
                console.error(error);
            }
        }
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get('text', '')
    
    # Analyze sentiment with TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    # Determine sentiment
    if polarity > 0.2:
        sentiment = "Positive"
    elif polarity < -0.2:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    return jsonify({
        'text': text,
        'sentiment': sentiment,
        'score': round(polarity, 3)
    })

if __name__ == '__main__':
    print("🌐 Starting Sentiment Analyzer...")
    print("📡 Open browser to: http://localhost:5000")
    print("📊 Enter text and click 'Analyze Sentiment'")
    app.run(debug=True, host='0.0.0.0', port=5000)