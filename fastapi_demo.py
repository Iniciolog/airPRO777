from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="FastAPI Demo", description="Test application for Python web preview")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FastAPI Demo</title>
        <style>
            body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; 
                  margin: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                  color: white; min-height: 100vh; }
            .container { max-width: 700px; margin: 0 auto; background: rgba(255,255,255,0.1); 
                        padding: 40px; border-radius: 15px; backdrop-filter: blur(10px); }
            h1 { font-size: 2.5em; margin-bottom: 10px; }
            .badge { background: #ff6b6b; padding: 4px 12px; border-radius: 20px; 
                    font-size: 0.8em; display: inline-block; margin-left: 10px; }
            .feature { background: rgba(255,255,255,0.1); margin: 15px 0; 
                      padding: 15px; border-radius: 8px; border-left: 4px solid #4ecdc4; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>⚡ FastAPI Application <span class="badge">MODERN</span></h1>
            <p>Your FastAPI server is running with asynchronous capabilities!</p>
            
            <div class="feature">
                <h3>🔥 Performance Features</h3>
                <p>Async/await support, automatic API documentation, and high performance.</p>
            </div>
            
            <div class="feature">
                <h3>📊 API Endpoints Available</h3>
                <p>Visit <code>/docs</code> for interactive API documentation</p>
                <p>Visit <code>/api/info</code> for JSON response</p>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/api/info")
async def get_info():
    return {
        "framework": "FastAPI",
        "version": "modern",
        "async": True,
        "features": ["Auto docs", "Type hints", "High performance"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "FastAPI server is running!"}