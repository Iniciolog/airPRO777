from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask Demo</title>
        <style>
            body { font-family: Arial; margin: 40px; background: #f5f5f5; }
            .container { max-width: 600px; margin: 0 auto; background: white; 
                        padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #2c3e50; }
            .highlight { background: #3498db; color: white; padding: 2px 8px; border-radius: 4px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Flask Web Application</h1>
            <p>Congratulations! Your <span class="highlight">Flask</span> server is running successfully.</p>
            <p>This is a demo application created to test the Python web preview functionality.</p>
            <h3>Features tested:</h3>
            <ul>
                <li>Flask framework detection ✅</li>
                <li>Automatic server startup ✅</li>
                <li>HTML rendering ✅</li>
                <li>CSS styling ✅</li>
            </ul>
        </div>
    </body>
    </html>
    ''')

@app.route('/api/test')
def api_test():
    return {'message': 'API endpoint working!', 'status': 'success'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)