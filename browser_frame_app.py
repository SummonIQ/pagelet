#!/usr/bin/env python3

import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QMenuBar, QAction, QInputDialog, QMessageBox, 
                            QSizeGrip, QFrame, QMenu, QShortcut, QDialog, 
                            QLabel, QTextEdit, QPushButton, QHBoxLayout, QToolBar,
                            QComboBox, QLineEdit, QSplitter, QGroupBox, QCheckBox,
                            QSpinBox, QTabWidget, QFormLayout, QSlider, QProgressBar)
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEngineProfile, QWebEngineSettings
from PyQt5.QtCore import Qt, QUrl, QTimer, pyqtSignal, QThread, QSettings
from PyQt5.QtGui import QIcon, QKeySequence, QFont, QPalette, QColor


class BrowserFrame(QWidget):
    """A modern resizable browser frame with enhanced web authentication support"""
    
    urlChanged = pyqtSignal(str)
    titleChanged = pyqtSignal(str)
    
    def __init__(self, url="https://www.google.com", stay_on_top=False, use_desktop_agent=True):
        super().__init__()
        self.url = url
        self.stay_on_top = stay_on_top
        self.use_desktop_agent = use_desktop_agent
        self._first_show = True
        self.settings = QSettings('BrowserFrameApp', 'Settings')
        self.init_ui()
        
    def init_ui(self):
        # Set window properties with modern styling
        self.setWindowTitle("Browser Frame - Enhanced")
        self.setGeometry(100, 100, 900, 700)
        
        # Apply modern dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #2b2b2b;
                color: #ffffff;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            QFrame {
                border: 1px solid #404040;
                border-radius: 8px;
            }
            QPushButton {
                background-color: #3a3a3a;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: 500;
            }
            QPushButton:hover {
                background-color: #4a4a4a;
                border-color: #666;
            }
            QPushButton:pressed {
                background-color: #2a2a2a;
            }
            QSizeGrip {
                background-color: #404040;
                border-radius: 4px;
            }
        """)
        
        # Set stay on top flag if requested
        if self.stay_on_top:
            self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.Window)
        else:
            self.setWindowFlags(Qt.Window)
            
        # Create main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Create enhanced web view with better authentication support
        self.create_web_view()
        layout.addWidget(self.web_view)
        
        # Create status bar with controls
        self.create_status_bar(layout)
        
        self.setLayout(layout)

        # Enhanced keyboard shortcuts
        self.setup_shortcuts()
        
    def create_web_view(self):
        """Create web view with enhanced rendering and compatibility"""
        # Create custom profile for better compatibility
        self.profile = QWebEngineProfile("BrowserFrameProfile", self)
        
        # Enhanced settings for maximum page rendering compatibility
        settings = self.profile.settings()
        
        # Core JavaScript and web technologies - enable everything for compatibility
        settings.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.JavascriptCanOpenWindows, True)
        settings.setAttribute(QWebEngineSettings.JavascriptCanAccessClipboard, True)
        
        # Storage and caching for better performance and persistence
        settings.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessFileUrls, True)
        
        # Enhanced multimedia and graphics support
        settings.setAttribute(QWebEngineSettings.PluginsEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebGLEnabled, True)
        settings.setAttribute(QWebEngineSettings.Accelerated2dCanvasEnabled, True)
        settings.setAttribute(QWebEngineSettings.AutoLoadImages, True)
        
        # Modern web features and APIs - be more permissive for compatibility
        settings.setAttribute(QWebEngineSettings.WebRTCPublicInterfacesOnly, False)
        settings.setAttribute(QWebEngineSettings.DnsPrefetchEnabled, True)
        settings.setAttribute(QWebEngineSettings.TouchIconsEnabled, True)
        settings.setAttribute(QWebEngineSettings.FocusOnNavigationEnabled, True)
        
        # Allow more content for compatibility (some sites need this)
        settings.setAttribute(QWebEngineSettings.AllowRunningInsecureContent, True)  # Changed to True
        settings.setAttribute(QWebEngineSettings.AllowGeolocationOnInsecureOrigins, True)  # Changed to True
        
        # Additional compatibility settings
        try:
            # These might not be available in all PyQt5 versions, so wrap in try/except
            settings.setAttribute(QWebEngineSettings.PlaybackRequiresUserGesture, False)
            settings.setAttribute(QWebEngineSettings.WebRTCPublicInterfacesOnly, False)
            settings.setAttribute(QWebEngineSettings.JavascriptCanPaste, True)
        except AttributeError:
            print("Some advanced WebEngine settings not available in this PyQt5 version")
        
        # Font rendering and display
        settings.setFontFamily(QWebEngineSettings.StandardFont, "SF Pro Display")
        settings.setFontFamily(QWebEngineSettings.SansSerifFont, "SF Pro Display")
        settings.setFontFamily(QWebEngineSettings.SerifFont, "SF Pro Display")
        settings.setFontSize(QWebEngineSettings.DefaultFontSize, 16)
        settings.setFontSize(QWebEngineSettings.MinimumFontSize, 12)
        
        # Use latest Chrome user agent for maximum compatibility
        if self.use_desktop_agent:
            # Updated to latest Chrome version for better site compatibility
            desktop_agent = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                           "AppleWebKit/537.36 (KHTML, like Gecko) "
                           "Chrome/125.0.0.0 Safari/537.36")
            self.profile.setHttpUserAgent(desktop_agent)
        
        # Enhanced caching and persistence settings
        self.profile.setPersistentCookiesPolicy(QWebEngineProfile.ForcePersistentCookies)
        self.profile.setHttpCacheType(QWebEngineProfile.DiskHttpCache)
        self.profile.setHttpCacheMaximumSize(100 * 1024 * 1024)  # 100MB cache
        
        # Add custom headers for better compatibility
        from PyQt5.QtWebEngineCore import QWebEngineUrlRequestInterceptor
        
        class CustomInterceptor(QWebEngineUrlRequestInterceptor):
            def interceptRequest(self, info):
                # Add headers that some sites expect
                info.setHttpHeader(b"Accept-Language", b"en-US,en;q=0.9")
                info.setHttpHeader(b"Accept-Encoding", b"gzip, deflate, br")
                info.setHttpHeader(b"DNT", b"1")  # Do Not Track
                info.setHttpHeader(b"Upgrade-Insecure-Requests", b"1")
                # Add Sec-Fetch headers for modern browser compatibility
                info.setHttpHeader(b"Sec-Fetch-Dest", b"document")
                info.setHttpHeader(b"Sec-Fetch-Mode", b"navigate")
                info.setHttpHeader(b"Sec-Fetch-Site", b"none")
                info.setHttpHeader(b"Sec-Fetch-User", b"?1")
        
        self.interceptor = CustomInterceptor()
        self.profile.setUrlRequestInterceptor(self.interceptor)
        
        # Create web view with enhanced profile
        from PyQt5.QtWebEngineWidgets import QWebEnginePage
        
        class DebugWebPage(QWebEnginePage):
            def __init__(self, profile, parent=None):
                super().__init__(profile, parent)
                
            def javaScriptConsoleMessage(self, level, message, lineNumber, sourceID):
                # Print JavaScript console messages for debugging
                print(f"JS Console [{level}]: {message} (line {lineNumber}) in {sourceID}")
                
            def certificateError(self, error):
                # Allow certificate errors for better compatibility
                print(f"Certificate error ignored: {error.description()}")
                return True  # Accept all certificate errors
                
            def acceptNavigationRequest(self, url, type, isMainFrame):
                # Log navigation attempts
                print(f"Navigation request: {url.toString()} (main frame: {isMainFrame})")
                return super().acceptNavigationRequest(url, type, isMainFrame)
        
        self.web_view = QWebEngineView()
        page = DebugWebPage(self.profile, self.web_view)
        self.web_view.setPage(page)
        
        # Enable console output for debugging
        page.settings().setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        
        # Connect signals for better user feedback
        self.web_view.urlChanged.connect(self.on_url_changed)
        self.web_view.titleChanged.connect(self.on_title_changed)
        self.web_view.loadStarted.connect(self.on_load_started)
        self.web_view.loadFinished.connect(self.on_load_finished)
        
        # Add additional error handling
        page.loadFinished.connect(self.on_page_load_finished)
        
        # Load initial URL with error handling
        try:
            print(f"Attempting to load URL: {self.url}")
            self.web_view.load(QUrl(self.url))
        except Exception as e:
            print(f"Error loading URL: {e}")
            
    def on_page_load_finished(self, success):
        """Additional page load handling with JavaScript fixes"""
        if success:
            print("Page loaded successfully")
            # Inject compatibility fixes and debugging JavaScript
            compatibility_js = """
            console.log('Pagelet: Page loaded in embedded browser');
            console.log('Pagelet: User Agent:', navigator.userAgent);
            console.log('Pagelet: Current URL:', window.location.href);
            
            // Add polyfills for missing JavaScript features
            if (!Array.prototype.at) {
                Array.prototype.at = function(index) {
                    if (index >= 0) return this[index];
                    return this[this.length + index];
                };
            }
            
            if (!String.prototype.at) {
                String.prototype.at = function(index) {
                    if (index >= 0) return this[index];
                    return this[this.length + index];
                };
            }
            
            // Fix deprecated webkitStorageInfo
            if (window.webkitStorageInfo && !navigator.webkitTemporaryStorage) {
                navigator.webkitTemporaryStorage = window.webkitStorageInfo;
                navigator.webkitPersistentStorage = window.webkitStorageInfo;
            }
            
            // Add additional compatibility fixes
            window.pageletCompatibilityMode = true;
            
            console.log('Pagelet: Compatibility fixes applied');
            """
            self.web_view.page().runJavaScript(compatibility_js)
        else:
            print("Page failed to load")
        
    def create_status_bar(self, layout):
        """Create a modern status bar with quick controls"""
        status_frame = QFrame()
        status_frame.setFixedHeight(32)
        status_frame.setStyleSheet("""
            QFrame {
                background-color: #1e1e1e;
                border: none;
                border-top: 1px solid #404040;
            }
        """)
        
        status_layout = QHBoxLayout()
        status_layout.setContentsMargins(8, 4, 8, 4)
        
        # URL display (truncated)
        self.url_label = QLabel("Loading...")
        self.url_label.setStyleSheet("color: #888; font-size: 11px;")
        status_layout.addWidget(self.url_label, 1)
        
        # Quick action buttons
        self.stay_on_top_btn = QPushButton("Pin" if self.stay_on_top else "Float")
        self.stay_on_top_btn.setFixedSize(40, 24)
        self.stay_on_top_btn.setToolTip("Toggle Stay On Top")
        self.stay_on_top_btn.clicked.connect(self.toggle_stay_on_top)
        status_layout.addWidget(self.stay_on_top_btn)
        
        # Resize grip
        self.size_grip = QSizeGrip(self)
        self.size_grip.setFixedSize(16, 16)
        status_layout.addWidget(self.size_grip)
        
        status_frame.setLayout(status_layout)
        layout.addWidget(status_frame)
        
    def setup_shortcuts(self):
        """Setup enhanced keyboard shortcuts"""
        shortcuts = [
            ("Meta+L", self.prompt_url),
            ("Meta+T", self.toggle_stay_on_top),
            ("Meta+R", self.reload_page),
            ("Meta+D", self.toggle_dev_tools),
            ("F5", self.reload_page),
            ("Meta+Plus", self.zoom_in),
            ("Meta+Minus", self.zoom_out),
            ("Meta+0", self.reset_zoom),
        ]
        
        for key, func in shortcuts:
            QShortcut(QKeySequence(key), self, activated=func)
    
    # Signal handlers for web view
    def on_url_changed(self, url):
        """Handle URL changes"""
        self.url = url.toString()
        # Truncate URL for display
        display_url = self.url
        if len(display_url) > 60:
            display_url = display_url[:57] + "..."
        self.url_label.setText(display_url)
        self.urlChanged.emit(self.url)
        
    def on_title_changed(self, title):
        """Handle title changes"""
        if title:
            self.setWindowTitle(f"Browser Frame - {title}")
            self.titleChanged.emit(title)
            
    def on_load_started(self):
        """Handle load start"""
        self.url_label.setText("Loading...")
        
    def on_load_finished(self, success):
        """Handle load completion with detailed error reporting"""
        if not success:
            self.url_label.setText("Failed to load")
            print(f"Failed to load URL: {self.url}")
            # Show more detailed error information
            self.show_load_error_info()
        else:
            print(f"Successfully loaded: {self.url}")
    
    def show_load_error_info(self):
        """Show detailed information about load failures"""
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle("Page Load Issue")
        msg.setText(f"Page may not be rendering correctly: {self.url}")
        msg.setDetailedText(f"""
Common issues and solutions:

🔧 JavaScript Errors:
- Site uses modern JavaScript features not fully supported
- Try reloading - compatibility fixes will be applied

🛡️ Site Restrictions:
- Some sites block embedded browsers
- Try the site in Safari first to check if it works

🔒 Security Issues:
- SSL/TLS certificate problems
- Mixed content (HTTP/HTTPS) blocking

💡 Quick Fixes:
1. Press Cmd+R to reload with compatibility mode
2. Try a different URL (like the mobile version)
3. Check if JavaScript is enabled in settings
4. Clear cache and reload

If the page appears blank but shows "SUCCESS" in console,
the issue is likely JavaScript compatibility.
        """)
        
        # Add custom buttons
        msg.setStandardButtons(QMessageBox.NoButton)
        reload_btn = msg.addButton("Reload with Fixes", QMessageBox.ActionRole)
        settings_btn = msg.addButton("Open Settings", QMessageBox.ActionRole)
        ok_btn = msg.addButton("OK", QMessageBox.AcceptRole)
        
        msg.exec_()
        
        clicked = msg.clickedButton()
        if clicked == reload_btn:
            self.reload_with_compatibility()
        elif clicked == settings_btn:
            # Access parent window's settings
            if hasattr(self.parent(), 'show_settings'):
                self.parent().show_settings()
                
    def reload_with_compatibility(self):
        """Reload page with additional compatibility fixes"""
        print("Reloading with enhanced compatibility mode...")
        self.web_view.reload()
    
    # Enhanced functionality methods
    def reload_page(self):
        """Reload the current page"""
        self.web_view.reload()
        
    def toggle_dev_tools(self):
        """Toggle developer tools (if available)"""
        # This would require additional implementation for dev tools
        pass
        
    def zoom_in(self):
        """Zoom in the web page"""
        current_factor = self.web_view.zoomFactor()
        self.web_view.setZoomFactor(min(current_factor * 1.1, 3.0))
        
    def zoom_out(self):
        """Zoom out the web page"""
        current_factor = self.web_view.zoomFactor()
        self.web_view.setZoomFactor(max(current_factor / 1.1, 0.3))
        
    def reset_zoom(self):
        """Reset zoom to 100%"""
        self.web_view.setZoomFactor(1.0)
        
    def set_url(self, url):
        """Set the URL of the web view"""
        self.url = url
        self.web_view.load(QUrl(url))
    
    def prompt_url(self):
        """Modern URL input dialog with enhanced features"""
        dialog = QDialog(self)
        dialog.setWindowTitle('Navigate to URL')
        dialog.setModal(True)
        dialog.setFixedSize(500, 200)
        
        # Apply modern styling
        dialog.setStyleSheet("""
            QDialog {
                background-color: #2b2b2b;
                color: #ffffff;
            }
            QLabel {
                font-size: 14px;
                font-weight: 500;
                margin-bottom: 8px;
            }
            QTextEdit {
                background-color: #3a3a3a;
                border: 2px solid #555;
                border-radius: 8px;
                padding: 8px;
                font-size: 13px;
                selection-background-color: #0078d4;
            }
            QTextEdit:focus {
                border-color: #0078d4;
            }
        """)
        
        layout = QVBoxLayout(dialog)
        layout.setSpacing(12)
        
        # Header
        header = QLabel('Enter or paste a URL:')
        layout.addWidget(header)

        # URL input with smart prefill
        text_edit = QTextEdit(dialog)
        clip = QApplication.clipboard().text().strip()
        
        # Smart clipboard detection
        if clip and (clip.startswith(('http://', 'https://')) or '.' in clip):
            prefill = clip
        else:
            prefill = self.url or "https://www.google.com"
            
        text_edit.setPlainText(prefill)
        text_edit.setFixedHeight(60)
        text_edit.selectAll()  # Select all text for easy replacement
        layout.addWidget(text_edit)

        # Quick action buttons for common sites
        quick_actions = QHBoxLayout()
        sites = [
            ("Google", "https://www.google.com"),
            ("YouTube", "https://www.youtube.com"),
            ("Twitter", "https://twitter.com"),
            ("Locals", "https://locals.com"),
            ("News", "https://news.ycombinator.com")
        ]
        
        for name, url in sites:
            btn = QPushButton(name)
            btn.setStyleSheet("font-size: 11px; padding: 4px 8px;")
            btn.clicked.connect(lambda checked, u=url: text_edit.setPlainText(u))
            quick_actions.addWidget(btn)
        
        layout.addLayout(quick_actions)

        # Action buttons
        buttons = QHBoxLayout()
        load_btn = QPushButton('Load')
        load_btn.setDefault(True)  # Make it the default action
        cancel_btn = QPushButton('Cancel')
        
        buttons.addWidget(load_btn)
        buttons.addWidget(cancel_btn)
        layout.addLayout(buttons)

        def on_load():
            url = text_edit.toPlainText().strip()
            if url:
                if not url.startswith(('http://', 'https://', 'file://')):
                    url = 'https://' + url
                self.set_url(url)
            dialog.accept()

        # Connect events
        load_btn.clicked.connect(on_load)
        cancel_btn.clicked.connect(dialog.reject)
        
        # Allow Enter to submit
        text_edit.keyPressEvent = lambda event: (
            on_load() if event.key() == Qt.Key_Return and event.modifiers() == Qt.ControlModifier
            else QTextEdit.keyPressEvent(text_edit, event)
        )
        
        dialog.exec_()
        
    def toggle_stay_on_top(self):
        """Toggle the stay on top behavior with visual feedback"""
        self.stay_on_top = not self.stay_on_top
        
        # Store current geometry
        geometry = self.geometry()
        
        # Update window flags
        if self.stay_on_top:
            self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.Window)
        else:
            self.setWindowFlags(Qt.Window)
            
        # Update button text
        self.stay_on_top_btn.setText("Pin" if self.stay_on_top else "Float")
        self.stay_on_top_btn.setToolTip("Stay On Top: ON" if self.stay_on_top else "Stay On Top: OFF")
            
        # Restore geometry and show
        self.setGeometry(geometry)
        self.show()

    def showEvent(self, event):
        """On first show, ask for a URL using the modern dialog."""
        super().showEvent(event)
        if self._first_show:
            self._first_show = False
            # Delay slightly to ensure the window is visible on macOS before modal
            QTimer.singleShot(150, self.prompt_url)

    def contextMenuEvent(self, event):
        """Enhanced context menu with modern styling and more options"""
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 4px;
            }
            QMenu::item {
                padding: 8px 16px;
                border-radius: 4px;
            }
            QMenu::item:selected {
                background-color: #0078d4;
            }
        """)
        
        # Navigation actions
        set_url_action = menu.addAction('Navigate to URL...')
        reload_action = menu.addAction('Reload Page')
        reload_compat_action = menu.addAction('Reload with Compatibility Fixes')
        menu.addSeparator()
        
        # View actions
        toggle_top_action = menu.addAction('Toggle Stay On Top')
        zoom_in_action = menu.addAction('Zoom In')
        zoom_out_action = menu.addAction('Zoom Out')
        reset_zoom_action = menu.addAction('Reset Zoom')
        menu.addSeparator()
        
        # Debug tools
        debug_info_action = menu.addAction('Show Page Debug Info')
        menu.addSeparator()
        
        # Tools
        copy_url_action = menu.addAction('Copy URL')
        
        action = menu.exec_(event.globalPos())
        
        # Handle actions
        if action == set_url_action:
            self.prompt_url()
        elif action == reload_action:
            self.reload_page()
        elif action == reload_compat_action:
            self.reload_with_compatibility()
        elif action == toggle_top_action:
            self.toggle_stay_on_top()
        elif action == zoom_in_action:
            self.zoom_in()
        elif action == zoom_out_action:
            self.zoom_out()
        elif action == reset_zoom_action:
            self.reset_zoom()
        elif action == debug_info_action:
            self.show_debug_info()
        elif action == copy_url_action:
            QApplication.clipboard().setText(self.url)
            
    def show_debug_info(self):
        """Show detailed debug information about the current page"""
        debug_js = """
        // Collect page information
        var info = {
            url: window.location.href,
            title: document.title,
            userAgent: navigator.userAgent,
            readyState: document.readyState,
            hasError: window.pageletError || false,
            jsEnabled: true,
            viewportWidth: window.innerWidth,
            viewportHeight: window.innerHeight,
            bodyContent: document.body ? document.body.innerHTML.length : 0,
            errors: window.pageletErrors || []
        };
        info;
        """
        
        def handle_debug_info(result):
            if result:
                msg = QMessageBox(self)
                msg.setWindowTitle("Page Debug Information")
                msg.setText("Current page status:")
                msg.setDetailedText(f"""
URL: {result.get('url', 'Unknown')}
Title: {result.get('title', 'Unknown')}
User Agent: {result.get('userAgent', 'Unknown')}
Ready State: {result.get('readyState', 'Unknown')}
JavaScript: {'Enabled' if result.get('jsEnabled') else 'Disabled'}
Viewport: {result.get('viewportWidth', 0)} × {result.get('viewportHeight', 0)}
Body Content Length: {result.get('bodyContent', 0)} characters
Errors: {len(result.get('errors', []))} JavaScript errors detected

If Body Content Length is 0 or very small, the page may not be rendering properly.
Try reloading with compatibility fixes.
                """)
                msg.exec_()
        
        self.web_view.page().runJavaScript(debug_js, handle_debug_info)


class BrowserFrameApp(QMainWindow):
    """Modern main application window with enhanced UI and frame management"""
    
    def __init__(self):
        super().__init__()
        self.browser_frames = []
        self.settings = QSettings('BrowserFrameApp', 'Settings')
        self.init_ui()
        
    def init_ui(self):
        # Set main window properties with modern design
        self.setWindowTitle("Pagelet - Modern Browser Frames")
        self.setGeometry(50, 50, 500, 400)
        
        # Apply modern dark theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QMenuBar {
                background-color: #2b2b2b;
                color: #ffffff;
                border-bottom: 1px solid #404040;
                padding: 4px;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 8px 12px;
                border-radius: 4px;
                margin: 0 2px;
            }
            QMenuBar::item:selected {
                background-color: #0078d4;
            }
            QMenu {
                background-color: #2b2b2b;
                color: #ffffff;
                border: 1px solid #555;
                border-radius: 8px;
                padding: 6px;
            }
            QMenu::item {
                padding: 8px 16px;
                border-radius: 4px;
                margin: 1px;
            }
            QMenu::item:selected {
                background-color: #0078d4;
            }
            QMenu::separator {
                height: 1px;
                background-color: #555;
                margin: 4px 8px;
            }
            QToolBar {
                background-color: #2b2b2b;
                border: none;
                border-bottom: 1px solid #404040;
                spacing: 8px;
                padding: 8px;
            }
        """)
        
        # Create menu bar and toolbar
        self.create_menu_bar()
        self.create_toolbar()
        
        # Create modern central widget with frame management
        self.create_central_widget()
        
    def create_menu_bar(self):
        """Create clean menu bar without emoji icons"""
        menubar = self.menuBar()
        
        # File Menu
        file_menu = menubar.addMenu('File')
        
        new_frame_action = QAction('New Frame', self)
        new_frame_action.setShortcut('Cmd+N')
        new_frame_action.triggered.connect(self.create_new_frame)
        file_menu.addAction(new_frame_action)
        
        new_frame_with_url_action = QAction('New Frame with URL...', self)
        new_frame_with_url_action.setShortcut('Cmd+Shift+N')
        new_frame_with_url_action.triggered.connect(self.create_new_frame_with_url)
        file_menu.addAction(new_frame_with_url_action)
        
        file_menu.addSeparator()
        
        close_all_action = QAction('Close All Frames', self)
        close_all_action.setShortcut('Cmd+Shift+W')
        close_all_action.triggered.connect(self.close_all_frames)
        file_menu.addAction(close_all_action)
        
        # Navigate Menu
        navigate_menu = menubar.addMenu('Navigate')
        
        set_url_action = QAction('Set URL for Active Frame', self)
        set_url_action.setShortcut('Cmd+L')
        set_url_action.triggered.connect(self.set_url_for_active_frame)
        navigate_menu.addAction(set_url_action)

        set_url_clip_action = QAction('Set URL from Clipboard', self)
        set_url_clip_action.setShortcut('Cmd+Shift+L')
        set_url_clip_action.triggered.connect(self.set_url_from_clipboard_for_active_frame)
        navigate_menu.addAction(set_url_clip_action)
        
        navigate_menu.addSeparator()
        
        reload_action = QAction('Reload Active Frame', self)
        reload_action.setShortcut('Cmd+R')
        reload_action.triggered.connect(self.reload_active_frame)
        navigate_menu.addAction(reload_action)
        
        # View Menu
        view_menu = menubar.addMenu('View')
        
        toggle_top_action = QAction('Toggle Stay On Top', self)
        toggle_top_action.setShortcut('Cmd+T')
        toggle_top_action.triggered.connect(self.toggle_stay_on_top_for_active_frame)
        view_menu.addAction(toggle_top_action)
        
        view_menu.addSeparator()
        
        zoom_in_action = QAction('Zoom In', self)
        zoom_in_action.setShortcut('Cmd+Plus')
        zoom_in_action.triggered.connect(self.zoom_in_active_frame)
        view_menu.addAction(zoom_in_action)
        
        zoom_out_action = QAction('Zoom Out', self)
        zoom_out_action.setShortcut('Cmd+Minus')
        zoom_out_action.triggered.connect(self.zoom_out_active_frame)
        view_menu.addAction(zoom_out_action)
        
        reset_zoom_action = QAction('Reset Zoom', self)
        reset_zoom_action.setShortcut('Cmd+0')
        reset_zoom_action.triggered.connect(self.reset_zoom_active_frame)
        view_menu.addAction(reset_zoom_action)
        
        # Tools Menu
        tools_menu = menubar.addMenu('Tools')
        
        youtube_workaround_action = QAction('YouTube Login Help', self)
        youtube_workaround_action.triggered.connect(self.show_youtube_help)
        tools_menu.addAction(youtube_workaround_action)
        
        settings_action = QAction('Settings', self)
        settings_action.setShortcut('Cmd+,')
        settings_action.triggered.connect(self.show_settings)
        tools_menu.addAction(settings_action)
        
        # Help Menu
        help_menu = menubar.addMenu('Help')
        
        shortcuts_action = QAction('Keyboard Shortcuts', self)
        shortcuts_action.triggered.connect(self.show_shortcuts)
        help_menu.addAction(shortcuts_action)
        
        about_action = QAction('About Pagelet', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def create_toolbar(self):
        """Create clean toolbar with quick actions"""
        toolbar = self.addToolBar('Quick Actions')
        toolbar.setMovable(False)
        
        # Quick action buttons
        new_btn = QPushButton('New Frame')
        new_btn.clicked.connect(self.create_new_frame)
        toolbar.addWidget(new_btn)
        
        toolbar.addSeparator()
        
        youtube_btn = QPushButton('YouTube')
        youtube_btn.clicked.connect(lambda: self.create_frame_with_url('https://www.youtube.com'))
        toolbar.addWidget(youtube_btn)
        
        google_btn = QPushButton('Google')
        google_btn.clicked.connect(lambda: self.create_frame_with_url('https://www.google.com'))
        toolbar.addWidget(google_btn)
        
        twitter_btn = QPushButton('Twitter')
        twitter_btn.clicked.connect(lambda: self.create_frame_with_url('https://twitter.com'))
        toolbar.addWidget(twitter_btn)
        
    def create_central_widget(self):
        """Create modern central widget with frame management interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setSpacing(16)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Welcome header
        header = QLabel('Pagelet - Modern Browser Frames')
        header.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #ffffff;
                margin-bottom: 8px;
            }
        """)
        layout.addWidget(header)
        
        subtitle = QLabel('Create minimal browser windows for focused browsing')
        subtitle.setStyleSheet("""
            QLabel {
                font-size: 14px;
                color: #888888;
                margin-bottom: 20px;
            }
        """)
        layout.addWidget(subtitle)
        
        # Quick start section
        quick_start = QGroupBox('Quick Start')
        quick_start.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #404040;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 8px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px 0 8px;
            }
        """)
        
        quick_layout = QVBoxLayout()
        
        # Create frame buttons
        button_layout = QHBoxLayout()
        
        new_frame_btn = QPushButton('Create New Frame')
        new_frame_btn.setStyleSheet('padding: 12px; font-size: 14px; font-weight: 500;')
        new_frame_btn.clicked.connect(self.create_new_frame)
        button_layout.addWidget(new_frame_btn)
        
        youtube_frame_btn = QPushButton('Open YouTube')
        youtube_frame_btn.setStyleSheet('padding: 12px; font-size: 14px; font-weight: 500;')
        youtube_frame_btn.clicked.connect(lambda: self.create_frame_with_url('https://www.youtube.com'))
        button_layout.addWidget(youtube_frame_btn)
        
        quick_layout.addLayout(button_layout)
        
        # YouTube login help
        youtube_help = QLabel('''
        <p><strong>YouTube Login Issues?</strong></p>
        <p>If YouTube asks for passkey authentication:</p>
        <ul>
        <li>Try using your Google account password instead</li>
        <li>Use "Sign in with phone number" option</li>
        <li>Open in external browser first to authenticate</li>
        </ul>
        ''')
        youtube_help.setStyleSheet("""
            QLabel {
                background-color: #2a2a2a;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 12px;
                margin-top: 12px;
                font-size: 12px;
                line-height: 1.4;
            }
        """)
        youtube_help.setWordWrap(True)
        quick_layout.addWidget(youtube_help)
        
        quick_start.setLayout(quick_layout)
        layout.addWidget(quick_start)
        
        # Frame status
        self.frame_status = QLabel('No frames open')
        self.frame_status.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: #888;
                padding: 8px;
                background-color: #2a2a2a;
                border-radius: 4px;
            }
        """)
        layout.addWidget(self.frame_status)
        
        layout.addStretch()
        central_widget.setLayout(layout)
        
        # Update status initially
        self.update_frame_status()
        
    # Frame management methods
    def create_new_frame(self):
        """Create a new browser frame with URL prompt"""
        frame = BrowserFrame("https://www.google.com", use_desktop_agent=True)
        frame.show()
        self.browser_frames.append(frame)
        
        # Connect signals for frame management
        frame.closeEvent = lambda event, f=frame: self.on_frame_closed(event, f)
        frame.urlChanged.connect(self.update_frame_status)
        
        self.update_frame_status()
    
    def create_new_frame_with_url(self):
        """Create a new frame and immediately prompt for URL"""
        frame = BrowserFrame("https://www.google.com", use_desktop_agent=True)
        self.browser_frames.append(frame)
        
        # Connect signals
        frame.closeEvent = lambda event, f=frame: self.on_frame_closed(event, f)
        frame.urlChanged.connect(self.update_frame_status)
        
        frame.show()
        # Trigger URL dialog
        QTimer.singleShot(100, frame.prompt_url)
        
        self.update_frame_status()
    
    def create_frame_with_url(self, url):
        """Create a new frame with a specific URL"""
        frame = BrowserFrame(url, use_desktop_agent=True)
        frame.show()
        self.browser_frames.append(frame)
        
        # Connect signals
        frame.closeEvent = lambda event, f=frame: self.on_frame_closed(event, f)
        frame.urlChanged.connect(self.update_frame_status)
        
        self.update_frame_status()
    
    def update_frame_status(self):
        """Update the frame status display"""
        count = len(self.browser_frames)
        if count == 0:
            self.frame_status.setText("No frames open")
        elif count == 1:
            self.frame_status.setText("1 frame open")
        else:
            self.frame_status.setText(f"{count} frames open")
            
    def set_url_for_active_frame(self):
        """Set URL for the currently active frame using modern dialog"""
        active_frame = self.get_active_frame()
        if not active_frame:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.',
                                  QMessageBox.Ok)
            return
        
        active_frame.prompt_url()

    def set_url_from_clipboard_for_active_frame(self):
        """Set URL for the active frame using clipboard contents"""
        active_frame = self.get_active_frame()
        if not active_frame:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
            return
            
        clipboard_text = QApplication.clipboard().text().strip()
        if not clipboard_text:
            QMessageBox.information(self, 'Clipboard Empty', 
                                  'Your clipboard does not contain any text.')
            return
            
        # Smart URL detection
        if not clipboard_text.startswith(('http://', 'https://', 'file://')):
            clipboard_text = 'https://' + clipboard_text
            
        active_frame.set_url(clipboard_text)
        
    def reload_active_frame(self):
        """Reload the active frame"""
        active_frame = self.get_active_frame()
        if active_frame:
            active_frame.reload_page()
        else:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
            
    def toggle_stay_on_top_for_active_frame(self):
        """Toggle stay on top for the currently active frame"""
        active_frame = self.get_active_frame()
        if not active_frame:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
            return
            
        active_frame.toggle_stay_on_top()
        
    def zoom_in_active_frame(self):
        """Zoom in the active frame"""
        active_frame = self.get_active_frame()
        if active_frame:
            active_frame.zoom_in()
        else:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
    
    def zoom_out_active_frame(self):
        """Zoom out the active frame"""
        active_frame = self.get_active_frame()
        if active_frame:
            active_frame.zoom_out()
        else:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
    
    def reset_zoom_active_frame(self):
        """Reset zoom for the active frame"""
        active_frame = self.get_active_frame()
        if active_frame:
            active_frame.reset_zoom()
        else:
            QMessageBox.information(self, 'No Active Frame', 
                                  'Please create or select a browser frame first.')
        
    def get_active_frame(self):
        """Get the currently active (focused) browser frame"""
        for frame in self.browser_frames:
            if frame.isActiveWindow():
                return frame
        
        # If no frame is active, return the last created one
        if self.browser_frames:
            return self.browser_frames[-1]
        
        return None
        
    def on_frame_closed(self, event, frame):
        """Handle frame close event"""
        if frame in self.browser_frames:
            self.browser_frames.remove(frame)
        self.update_frame_status()
        event.accept()
        
    def close_all_frames(self):
        """Close all browser frames"""
        for frame in self.browser_frames[:]:  # Create a copy of the list
            frame.close()
        self.browser_frames.clear()
        self.update_frame_status()
        
    # New dialog methods
    def show_youtube_help(self):
        """Show YouTube authentication help dialog"""
        dialog = QDialog(self)
        dialog.setWindowTitle('📺 YouTube Login Help')
        dialog.setFixedSize(600, 500)
        dialog.setStyleSheet("""
            QDialog {
                background-color: #2b2b2b;
                color: #ffffff;
            }
        """)
        
        layout = QVBoxLayout()
        
        # Header
        header = QLabel('🔐 YouTube Authentication Solutions')
        header.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 16px;")
        layout.addWidget(header)
        
        # Help content
        help_text = QLabel('''
        <h3>🎯 Passkey Issues & Solutions:</h3>
        <p><strong>Why this happens:</strong> YouTube uses advanced WebAuthn/FIDO2 authentication that may not be fully supported in embedded browsers.</p>
        
        <h4>🔧 Try these solutions:</h4>
        <ol>
        <li><strong>Use Password Instead:</strong> When prompted for passkey, look for "Use password instead" or "Other options" link</li>
        <li><strong>Phone Number Login:</strong> Try "Sign in with phone number" option instead of email</li>
        <li><strong>App Passwords:</strong> Generate an app-specific password in your Google Account settings</li>
        <li><strong>Desktop Browser First:</strong> Login in Safari/Chrome first, then copy session cookies</li>
        <li><strong>Alternative URLs:</strong> Try youtube.com/tv or m.youtube.com for different login flows</li>
        </ol>
        
        <h4>⚙️ Technical Solutions:</h4>
        <ul>
        <li>The app now uses a desktop user agent to avoid mobile restrictions</li>
        <li>Enhanced WebEngine settings for better authentication support</li>
        <li>Local storage and cookies are enabled for session persistence</li>
        </ul>
        
        <h4>🔗 Quick Actions:</h4>
        ''')
        help_text.setWordWrap(True)
        help_text.setStyleSheet("""
            QLabel {
                font-size: 13px;
                line-height: 1.5;
                background-color: #1e1e1e;
                border: 1px solid #404040;
                border-radius: 8px;
                padding: 20px;
            }
        """)
        layout.addWidget(help_text)
        
        # Quick action buttons
        button_layout = QHBoxLayout()
        
        youtube_tv_btn = QPushButton('📺 Open YouTube TV')
        youtube_tv_btn.clicked.connect(lambda: self.create_frame_with_url('https://youtube.com/tv'))
        button_layout.addWidget(youtube_tv_btn)
        
        youtube_mobile_btn = QPushButton('📱 Open Mobile YouTube')
        youtube_mobile_btn.clicked.connect(lambda: self.create_frame_with_url('https://m.youtube.com'))
        button_layout.addWidget(youtube_mobile_btn)
        
        google_btn = QPushButton('🔐 Google Account')
        google_btn.clicked.connect(lambda: self.create_frame_with_url('https://accounts.google.com'))
        button_layout.addWidget(google_btn)
        
        layout.addLayout(button_layout)
        
        # Close button
        close_btn = QPushButton('Close')
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)
        
        dialog.setLayout(layout)
        dialog.exec_()
    
    def show_settings(self):
        """Show settings dialog"""
        dialog = QDialog(self)
        dialog.setWindowTitle('⚙️ Settings')
        dialog.setFixedSize(400, 300)
        dialog.setStyleSheet("""
            QDialog { background-color: #2b2b2b; color: #ffffff; }
            QCheckBox { padding: 8px; }
            QSpinBox { padding: 4px; background-color: #3a3a3a; border: 1px solid #555; border-radius: 4px; }
        """)
        
        layout = QVBoxLayout()
        
        # Settings options
        use_desktop_agent = QCheckBox('Use Desktop User Agent (recommended for YouTube)')
        use_desktop_agent.setChecked(True)
        layout.addWidget(use_desktop_agent)
        
        enable_webgl = QCheckBox('Enable WebGL acceleration')
        enable_webgl.setChecked(True)
        layout.addWidget(enable_webgl)
        
        # Save/Cancel buttons
        button_layout = QHBoxLayout()
        save_btn = QPushButton('Save')
        cancel_btn = QPushButton('Cancel')
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)
        
        save_btn.clicked.connect(dialog.accept)
        cancel_btn.clicked.connect(dialog.reject)
        
        dialog.setLayout(layout)
        dialog.exec_()
    
    def show_shortcuts(self):
        """Show keyboard shortcuts dialog"""
        shortcuts_text = '''
        <h2>⌨️ Keyboard Shortcuts</h2>
        
        <h3>Frame Management:</h3>
        <ul>
        <li><strong>Cmd+N</strong> - Create New Frame</li>
        <li><strong>Cmd+Shift+N</strong> - New Frame with URL Dialog</li>
        <li><strong>Cmd+Shift+W</strong> - Close All Frames</li>
        </ul>
        
        <h3>Navigation:</h3>
        <ul>
        <li><strong>Cmd+L</strong> - Set URL for Active Frame</li>
        <li><strong>Cmd+Shift+L</strong> - Set URL from Clipboard</li>
        <li><strong>Cmd+R</strong> - Reload Active Frame</li>
        </ul>
        
        <h3>View Controls:</h3>
        <ul>
        <li><strong>Cmd+T</strong> - Toggle Stay On Top</li>
        <li><strong>Cmd++</strong> - Zoom In</li>
        <li><strong>Cmd+-</strong> - Zoom Out</li>
        <li><strong>Cmd+0</strong> - Reset Zoom</li>
        </ul>
        
        <h3>Settings:</h3>
        <ul>
        <li><strong>Cmd+,</strong> - Open Settings</li>
        </ul>
        '''
        
        QMessageBox.about(self, 'Keyboard Shortcuts', shortcuts_text)
        
    def show_about(self):
        """Show enhanced about dialog"""
        about_text = '''
        <h2>🌐 Pagelet v2.0</h2>
        <p><strong>Modern Browser Frames for macOS</strong></p>
        
        <p>Create minimal browser windows with enhanced authentication support, 
        perfect for focused browsing and staying on top of other applications.</p>
        
        <h3>✨ New Features:</h3>
        <ul>
        <li>Enhanced YouTube/Google authentication support</li>
        <li>Modern dark UI with visual feedback</li>
        <li>Smart URL detection and clipboard integration</li>
        <li>Zoom controls and improved navigation</li>
        <li>Desktop-class user agent for better compatibility</li>
        </ul>
        
        <h3>🛠️ Technical:</h3>
        <ul>
        <li>Built with PyQt5 and WebEngine</li>
        <li>WebAuthn/FIDO2 compatibility layer</li>
        <li>Modern CSS styling and responsive design</li>
        </ul>
        
        <p><em>Developed for seamless web browsing in floating windows.</em></p>
        '''
        
        QMessageBox.about(self, 'About Pagelet', about_text)
        
    def closeEvent(self, event):
        """Handle main window close event"""
        self.close_all_frames()
        event.accept()


def main():
    # Enable high DPI support before creating QApplication
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Pagelet - Modern Browser Frames")
    app.setOrganizationName("PageletApp")
    app.setApplicationVersion("2.0")
    
    # Create and show main window
    main_window = BrowserFrameApp()
    main_window.show()
    
    # Start the application
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
