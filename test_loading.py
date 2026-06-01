#!/usr/bin/env python3

"""
Simple test script to debug page loading issues
Run this to test specific URLs and see detailed output
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEngineProfile, QWebEngineSettings
from PyQt5.QtCore import QUrl

def test_url(url):
    """Test loading a specific URL with debugging"""
    print(f"\n=== Testing URL: {url} ===")
    
    app = QApplication.processEvents() if QApplication.instance() else QApplication(sys.argv)
    
    # Create profile with same settings as main app
    profile = QWebEngineProfile("TestProfile")
    settings = profile.settings()
    
    # Enable all compatibility settings
    settings.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
    settings.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
    settings.setAttribute(QWebEngineSettings.PluginsEnabled, True)
    settings.setAttribute(QWebEngineSettings.WebGLEnabled, True)
    settings.setAttribute(QWebEngineSettings.AutoLoadImages, True)
    settings.setAttribute(QWebEngineSettings.AllowRunningInsecureContent, True)
    
    # Set desktop user agent
    desktop_agent = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/125.0.0.0 Safari/537.36")
    profile.setHttpUserAgent(desktop_agent)
    
    # Create web view
    view = QWebEngineView()
    view.resize(800, 600)
    view.show()
    
    # Connect load signals
    def on_load_started():
        print("Load started...")
        
    def on_load_finished(success):
        print(f"Load finished: {'SUCCESS' if success else 'FAILED'}")
        if success:
            print(f"Final URL: {view.url().toString()}")
            print(f"Title: {view.title()}")
        else:
            print("Load failed - check network, SSL certificates, or site compatibility")
            
    def on_url_changed(url):
        print(f"URL changed to: {url.toString()}")
        
    view.loadStarted.connect(on_load_started)
    view.loadFinished.connect(on_load_finished) 
    view.urlChanged.connect(on_url_changed)
    
    # Load the URL
    print(f"Loading: {url}")
    view.load(QUrl(url))
    
    return app, view

if __name__ == "__main__":
    # Test URLs
    test_urls = [
        "https://www.google.com",
        "https://locals.com", 
        "https://www.youtube.com",
        "https://httpbin.org/user-agent"  # Shows our user agent
    ]
    
    if len(sys.argv) > 1:
        # Test specific URL from command line
        test_urls = [sys.argv[1]]
    
    for url in test_urls:
        app, view = test_url(url)
        input(f"\nPress Enter to continue to next URL (or Ctrl+C to exit)...")
        view.close()
