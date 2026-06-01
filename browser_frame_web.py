#!/usr/bin/env python3

import http.server
import socketserver
import webbrowser
import threading
import json
import urllib.parse
import os
import sys
from datetime import datetime


class BrowserFrameHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP handler for the browser frame app"""
    
    def __init__(self, *args, **kwargs):
        self.frames_data = {}
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/':
            self.serve_main_page()
        elif self.path.startswith('/frame/'):
            self.serve_frame_page()
        elif self.path == '/api/frames':
            self.serve_frames_api()
        else:
            super().do_GET()
    
    def do_POST(self):
        """Handle POST requests"""
        if self.path == '/api/create_frame':
            self.create_frame()
        elif self.path == '/api/update_frame':
            self.update_frame()
        else:
            self.send_error(404)
    
    def serve_main_page(self):
        """Serve the main control page"""
        html = """
<!DOCTYPE html>
<html>
<head>
    <title>Browser Frame Manager</title>
    <style>
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; 
            margin: 40px; 
            background: #f5f5f5; 
        }
        .container { 
            max-width: 600px; 
            margin: 0 auto; 
            background: white; 
            padding: 30px; 
            border-radius: 10px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1); 
        }
        h1 { color: #333; text-align: center; }
        .form-group { margin: 20px 0; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input[type="text"] { 
            width: 100%; 
            padding: 10px; 
            border: 1px solid #ddd; 
            border-radius: 5px; 
            font-size: 14px; 
        }
        button { 
            background: #007AFF; 
            color: white; 
            border: none; 
            padding: 12px 24px; 
            border-radius: 5px; 
            cursor: pointer; 
            font-size: 14px; 
            margin: 5px; 
        }
        button:hover { background: #0056CC; }
        .frame-list { margin-top: 30px; }
        .frame-item { 
            background: #f8f8f8; 
            padding: 15px; 
            margin: 10px 0; 
            border-radius: 5px; 
            border-left: 4px solid #007AFF; 
        }
        .shortcuts { 
            background: #f0f0f0; 
            padding: 15px; 
            border-radius: 5px; 
            margin-top: 20px; 
            font-size: 12px; 
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌐 Browser Frame Manager</h1>
        
        <div class="form-group">
            <label for="url">URL:</label>
            <input type="text" id="url" value="https://www.google.com" placeholder="Enter URL...">
        </div>
        
        <div class="form-group">
            <button onclick="createFrame()">Create New Frame</button>
            <button onclick="openAllFrames()">Open All Frames</button>
            <button onclick="refreshFrameList()">Refresh List</button>
        </div>
        
        <div class="frame-list">
            <h3>Active Frames:</h3>
            <div id="frames"></div>
        </div>
        
        <div class="shortcuts">
            <strong>Instructions:</strong><br>
            • Enter a URL and click "Create New Frame" to open a new browser window<br>
            • Each frame opens in a separate browser window/tab<br>
            • Use your browser's window controls to resize and position frames<br>
            • Set browser windows to "Stay on Top" using your browser's View menu<br>
            • Close frames by closing the browser window/tab
        </div>
    </div>

    <script>
        let frameCount = 0;
        
        function createFrame() {
            const url = document.getElementById('url').value;
            if (!url) {
                alert('Please enter a URL');
                return;
            }
            
            frameCount++;
            const frameId = 'frame_' + frameCount;
            
            // Open the frame in a new window
            const frameWindow = window.open('/frame/?url=' + encodeURIComponent(url) + '&id=' + frameId, 
                                           frameId, 
                                           'width=800,height=600,scrollbars=yes,resizable=yes');
            
            if (frameWindow) {
                // Add to frame list
                addFrameToList(frameId, url);
            } else {
                alert('Popup blocked! Please allow popups for this site.');
            }
        }
        
        function addFrameToList(frameId, url) {
            const framesDiv = document.getElementById('frames');
            const frameDiv = document.createElement('div');
            frameDiv.className = 'frame-item';
            frameDiv.id = 'list_' + frameId;
            frameDiv.innerHTML = `
                <strong>Frame ${frameCount}</strong><br>
                URL: <a href="${url}" target="_blank">${url}</a><br>
                <small>ID: ${frameId}</small>
            `;
            framesDiv.appendChild(frameDiv);
        }
        
        function openAllFrames() {
            const frames = document.querySelectorAll('.frame-item a');
            frames.forEach(link => {
                window.open(link.href, '_blank', 'width=800,height=600,scrollbars=yes,resizable=yes');
            });
        }
        
        function refreshFrameList() {
            location.reload();
        }
        
        // Auto-refresh frame list every 30 seconds
        setInterval(refreshFrameList, 30000);
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_frame_page(self):
        """Serve individual frame pages"""
        # Parse URL parameters
        query = urllib.parse.urlparse(self.path).query
        params = urllib.parse.parse_qs(query)
        
        url = params.get('url', ['https://www.google.com'])[0]
        frame_id = params.get('id', ['frame_1'])[0]
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Browser Frame - {frame_id}</title>
    <style>
        body {{ 
            margin: 0; 
            padding: 0; 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; 
        }}
        .header {{ 
            background: #f0f0f0; 
            padding: 10px; 
            border-bottom: 1px solid #ddd; 
            font-size: 12px; 
        }}
        .url-bar {{ 
            display: flex; 
            align-items: center; 
            gap: 10px; 
        }}
        .url-input {{ 
            flex: 1; 
            padding: 5px; 
            border: 1px solid #ccc; 
            border-radius: 3px; 
        }}
        .btn {{ 
            padding: 5px 10px; 
            background: #007AFF; 
            color: white; 
            border: none; 
            border-radius: 3px; 
            cursor: pointer; 
            font-size: 11px; 
        }}
        .btn:hover {{ background: #0056CC; }}
        iframe {{ 
            width: 100%; 
            height: calc(100vh - 60px); 
            border: none; 
        }}
        .resize-handle {{ 
            position: fixed; 
            bottom: 0; 
            right: 0; 
            width: 20px; 
            height: 20px; 
            background: #ccc; 
            cursor: nw-resize; 
            opacity: 0.7; 
        }}
        .resize-handle:hover {{ opacity: 1; }}
    </style>
</head>
<body>
    <div class="header">
        <div class="url-bar">
            <span>Frame {frame_id}:</span>
            <input type="text" class="url-input" id="urlInput" value="{url}">
            <button class="btn" onclick="loadUrl()">Go</button>
            <button class="btn" onclick="toggleStayOnTop()">Stay On Top</button>
            <button class="btn" onclick="window.close()">Close</button>
        </div>
    </div>
    
    <iframe id="contentFrame" src="{url}"></iframe>
    
    <div class="resize-handle" title="Drag to resize window"></div>
    
    <script>
        let stayOnTop = false;
        
        function loadUrl() {{
            const url = document.getElementById('urlInput').value;
            if (url) {{
                document.getElementById('contentFrame').src = url;
                document.title = 'Browser Frame - {frame_id} - ' + url;
            }}
        }}
        
        function toggleStayOnTop() {{
            stayOnTop = !stayOnTop;
            if (stayOnTop) {{
                alert('Stay on top enabled! Use your browser\\'s View menu to keep this window on top.');
            }} else {{
                alert('Stay on top disabled.');
            }}
        }}
        
        // Handle Enter key in URL input
        document.getElementById('urlInput').addEventListener('keypress', function(e) {{
            if (e.key === 'Enter') {{
                loadUrl();
            }}
        }});
        
        // Simple resize handle functionality
        let isResizing = false;
        const resizeHandle = document.querySelector('.resize-handle');
        
        resizeHandle.addEventListener('mousedown', function(e) {{
            isResizing = true;
            document.addEventListener('mousemove', handleResize);
            document.addEventListener('mouseup', stopResize);
        }});
        
        function handleResize(e) {{
            if (isResizing) {{
                const newWidth = e.clientX;
                const newHeight = e.clientY;
                window.resizeTo(Math.max(newWidth, 300), Math.max(newHeight, 200));
            }}
        }}
        
        function stopResize() {{
            isResizing = false;
            document.removeEventListener('mousemove', handleResize);
            document.removeEventListener('mouseup', stopResize);
        }}
    </script>
</body>
</html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode())


def start_server(port=8080):
    """Start the HTTP server"""
    handler = BrowserFrameHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"🌐 Browser Frame Manager running at http://localhost:{port}")
        print("Opening control panel in your default browser...")
        
        # Open the control panel in the default browser
        threading.Timer(1.0, lambda: webbrowser.open(f'http://localhost:{port}')).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Browser Frame Manager stopped.")
            httpd.shutdown()


def main():
    """Main entry point"""
    port = 8080
    
    # Check if port is available
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if s.connect_ex(('localhost', port)) == 0:
            print(f"Port {port} is already in use. Trying port {port + 1}...")
            port += 1
    
    print("🚀 Starting Browser Frame Manager...")
    print("📝 Instructions:")
    print("   • A control panel will open in your browser")
    print("   • Use it to create new browser frames")
    print("   • Each frame opens in a separate browser window")
    print("   • Resize windows using browser controls")
    print("   • Press Ctrl+C to stop the server")
    print()
    
    start_server(port)


if __name__ == '__main__':
    main()
