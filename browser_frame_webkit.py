#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
macOS-native Browser Frame App using WebKit (WKWebView) via PyObjC
Features: Multiple frames, Set URL, Toggle Stay On Top, Close All Frames, basic keyboard shortcuts
"""

import sys
import threading
import objc

from Cocoa import (
    NSObject,
    NSApplication,
    NSApp,
    NSAutoreleasePool,
    NSApplicationActivationPolicyRegular,
    NSMenu,
    NSMenuItem,
    NSWindow,
    NSAlert,
    NSAlertStyleInformational,
    NSRect,
    NSMakeRect,
    NSPoint,
    NSSize,
    NSBackingStoreBuffered,
    NSPasteboard,
    NSStringPboardType,
    NSRunningApplication,
    NSApplicationActivateIgnoringOtherApps,
    NSEventModifierFlagCommand,
    NSTextView,
    NSScrollView,
)
from Cocoa import NSWindowStyleMaskTitled, NSWindowStyleMaskClosable, NSWindowStyleMaskResizable, NSWindowStyleMaskMiniaturizable
from Cocoa import NSFloatingWindowLevel, NSNormalWindowLevel
from WebKit import WKWebView, WKWebViewConfiguration
from Foundation import NSURL, NSURLRequest


DEFAULT_URL = "https://www.google.com"


class BrowserFrame(NSObject):
    def initWithURL_stayOnTop_(self, url, stay_on_top):
        self = objc.super(BrowserFrame, self).init()
        if self is None:
            return None
        self.stay_on_top = bool(stay_on_top)

        # Create window
        rect = NSMakeRect(100.0, 100.0, 900.0, 600.0)
        style = (
            NSWindowStyleMaskTitled
            | NSWindowStyleMaskClosable
            | NSWindowStyleMaskResizable
            | NSWindowStyleMaskMiniaturizable
        )
        self.window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
            rect, style, NSBackingStoreBuffered, False
        )
        self.window.setTitle_("Browser Frame (WebKit)")

        # Create web view
        config = WKWebViewConfiguration.alloc().init()
        self.webview = WKWebView.alloc().initWithFrame_configuration_(self.window.contentView().frame(), config)
        self.webview.setAutoresizingMask_(
            1 << 1  # NSViewWidthSizable
            | 1 << 4  # NSViewHeightSizable
        )
        self.window.contentView().addSubview_(self.webview)

        self.setURL_(url or DEFAULT_URL)
        if self.stay_on_top:
            self.toggleStayOnTop()

        self.window.makeKeyAndOrderFront_(None)
        return self

    def setURL_(self, url):
        if not url:
            url = DEFAULT_URL
        if not (url.startswith("http://") or url.startswith("https://")):
            url = "https://" + url
        nsurl = NSURL.URLWithString_(url)
        if nsurl is not None:
            request = NSURLRequest.requestWithURL_(nsurl)
            self.webview.loadRequest_(request)
            self.window.setTitle_(f"Browser Frame (WebKit) - {url}")

    def toggleStayOnTop(self):
        self.stay_on_top = not getattr(self, "stay_on_top", False)
        self.window.setLevel_(NSFloatingWindowLevel if self.stay_on_top else NSNormalWindowLevel)

    def startElementPicker(self):
        """Inject JS to enable element picking and extraction within the page"""
        js = r"""
        (function(){
          if (window.__pageletPicking) return;
          window.__pageletPicking = true;

          const overlay = document.createElement('div');
          overlay.id = 'pagelet-overlay';
          overlay.style.cssText = 'position:fixed;inset:0;z-index:2147483646;pointer-events:none;';
          document.documentElement.appendChild(overlay);

          const highlight = document.createElement('div');
          highlight.id = 'pagelet-highlight';
          highlight.style.cssText = 'position:fixed;border:2px solid #4A90E2;background:rgba(74,144,226,0.2);z-index:2147483647;pointer-events:none;display:none;';
          document.documentElement.appendChild(highlight);

          function getTarget(e){
            const el = document.elementFromPoint(e.clientX, e.clientY);
            if (!el) return null;
            if (el === highlight || el.closest && el.closest('#pagelet-highlight')) return null;
            return el;
          }

          let last = null;
          function move(e){
            const t = getTarget(e);
            if (!t || t===document.documentElement || t===document.body){
              highlight.style.display = 'none';
              last = null;
              return;
            }
            last = t;
            const r = t.getBoundingClientRect();
            highlight.style.display = 'block';
            highlight.style.left = r.left + 'px';
            highlight.style.top = r.top + 'px';
            highlight.style.width = r.width + 'px';
            highlight.style.height = r.height + 'px';
          }

          function cleanup(){
            window.removeEventListener('mousemove', move, true);
            window.removeEventListener('click', click, true);
            window.removeEventListener('keydown', key, true);
            if (highlight.parentNode) highlight.parentNode.removeChild(highlight);
            if (overlay.parentNode) overlay.parentNode.removeChild(overlay);
            window.__pageletPicking = false;
          }

          function key(e){
            if (e.key === 'Escape'){ cleanup(); }
          }

          function click(e){
            e.preventDefault();
            e.stopPropagation();
            const t = last || getTarget(e);
            if (!t) { cleanup(); return; }
            cleanup();
            extract(t);
          }

          function extract(el){
            try{ if (window.__pageletRestore) { window.__pageletRestore(); } } catch(_){ }
            const container = document.createElement('div');
            container.id = 'pagelet-container';
            container.style.cssText = 'position:fixed;inset:0;z-index:2147483645;background:black;display:flex;align-items:center;justify-content:center;';

            const placeholder = document.createElement('div');
            placeholder.id = 'pagelet-placeholder';
            el.parentNode && el.parentNode.insertBefore(placeholder, el);
            container.appendChild(el);

            // Fit element to container
            el.style.maxWidth = '100%';
            el.style.maxHeight = '100%';
            el.style.width = '100%';
            el.style.height = '100%';
            const tag = (el.tagName||'').toLowerCase();
            if (tag === 'video' || tag === 'img' || tag === 'iframe') {
              el.style.objectFit = 'contain';
            }

            document.documentElement.appendChild(container);

            const style = document.createElement('style');
            style.id = 'pagelet-style';
            style.textContent = 'html, body{margin:0 !important; padding:0 !important; overflow:hidden !important;} body > *:not(#pagelet-container){ display:none !important;}';
            (document.head || document.documentElement).appendChild(style);

            window.__pageletRestore = function(){
              const s = document.getElementById('pagelet-style'); if (s) s.remove();
              const c = document.getElementById('pagelet-container');
              const ph = document.getElementById('pagelet-placeholder');
              if (c && ph){
                const child = c.firstElementChild;
                if (child && ph.parentNode){ ph.parentNode.insertBefore(child, ph); }
              }
              if (ph) ph.remove();
              if (c) c.remove();
            };

            function escHandler(e){ if (e.key === 'Escape'){ try{ window.__pageletRestore(); }catch(_){} window.removeEventListener('keydown', escHandler, true);} }
            window.addEventListener('keydown', escHandler, true);
          }

          window.addEventListener('mousemove', move, true);
          window.addEventListener('click', click, true);
          window.addEventListener('keydown', key, true);
        })();
        """
        try:
            self.webview.evaluateJavaScript_completionHandler_(js, None)
        except Exception:
            # Some sites may block injection; ignore errors quietly
            pass

    def clearExtraction(self):
        """Restore the page if an element was previously extracted"""
        js = r"""
        (function(){ try { if (window.__pageletRestore) { window.__pageletRestore(); } } catch(_){} })();
        """
        try:
            self.webview.evaluateJavaScript_completionHandler_(js, None)
        except Exception:
            pass


import objc


class AppDelegate(NSObject):
    def applicationDidFinishLaunching_(self, notification):
        self.frames = []
        self.createMenus()
        # Create an initial frame and prompt for URL
        self.createNewFrame_(None)
        self.setURLForActiveFrameDialog_(None)

    def createMenus(self):
        mainMenu = NSMenu.alloc().init()
        NSApp().setMainMenu_(mainMenu)

        frameMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(frameMenuItem)

        frameMenu = NSMenu.alloc().initWithTitle_("Frame")
        frameMenuItem.setSubmenu_(frameMenu)

        # New Frame
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("New Frame", objc.selector(self.createNewFrame_, signature=b"v@:@"), "n")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand)
        frameMenu.addItem_(item)

        # Set URL… (textarea dialog)
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Set URL…", objc.selector(self.setURLForActiveFrameDialog_, signature=b"v@:@"), "l")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand)
        frameMenu.addItem_(item)

        # Set URL from Clipboard
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Set URL from Clipboard", objc.selector(self.setURLForActiveFrameFromPasteboard_, signature=b"v@:@"), "L")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand | (1 << 17))  # Command+Shift
        frameMenu.addItem_(item)

        # Toggle Stay On Top
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Toggle Stay On Top", objc.selector(self.toggleStayOnTopForActiveFrame_, signature=b"v@:@"), "t")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand)
        frameMenu.addItem_(item)

        # Extract Element… (element picker)
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Extract Element…", objc.selector(self.extractElementForActiveFrame_, signature=b"v@:@"), "e")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand)
        frameMenu.addItem_(item)

        # Clear Extraction
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Clear Extraction", objc.selector(self.clearExtractionForActiveFrame_, signature=b"v@:@"), "E")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand | (1 << 17))  # Command+Shift
        frameMenu.addItem_(item)

        # Separator
        frameMenu.addItem_(NSMenuItem.separatorItem())

        # Close All
        item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Close All Frames", objc.selector(self.closeAllFrames_, signature=b"v@:@"), "W")
        item.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand | (1 << 17))  # Command+Shift
        frameMenu.addItem_(item)

        # App menu (About/Quit)
        appMenuItem = NSMenuItem.alloc().init()
        mainMenu.addItem_(appMenuItem)
        appMenu = NSMenu.alloc().initWithTitle_("App")
        appMenuItem.setSubmenu_(appMenu)

        quitItem = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_("Quit", objc.selector(self.terminate_, signature=b"v@:@"), "q")
        quitItem.setKeyEquivalentModifierMask_(NSEventModifierFlagCommand)
        appMenu.addItem_(quitItem)

    def activeFrame(self):
        key_win = NSApp().keyWindow()
        for f in self.frames:
            if f.window == key_win:
                return f
        # fallback last
        if self.frames:
            return self.frames[-1]
        return None

    def createNewFrame_(self, sender):
        frame = BrowserFrame.alloc().initWithURL_stayOnTop_(DEFAULT_URL, False)
        self.frames.append(frame)

    def setURLForActiveFrameFromPasteboard_(self, sender):
        f = self.activeFrame()
        if not f:
            return
        pb = NSPasteboard.generalPasteboard()
        text = pb.stringForType_(NSStringPboardType)
        if text:
            f.setURL_(text.strip())

    def setURLForActiveFrameDialog_(self, sender):
        """Show a textarea dialog to enter/paste a URL and load it in the active frame"""
        f = self.activeFrame()
        if not f:
            return

        # Prepare default text: clipboard or current title URL
        pb = NSPasteboard.generalPasteboard()
        clip = pb.stringForType_(NSStringPboardType)
        default_text = clip.strip() if clip else "https://www.google.com"

        alert = NSAlert.alloc().init()
        alert.setMessageText_("Set URL")
        alert.setInformativeText_("Enter or paste a URL:")
        alert.setAlertStyle_(NSAlertStyleInformational)

        # Create a scrollable text view as accessory
        content_size = NSSize(480.0, 100.0)
        scroll = NSScrollView.alloc().initWithFrame_(NSMakeRect(0, 0, content_size.width, content_size.height))
        scroll.setHasVerticalScroller_(True)
        scroll.setHasHorizontalScroller_(False)
        text_view = NSTextView.alloc().initWithFrame_(NSMakeRect(0, 0, content_size.width, content_size.height))
        text_view.setString_(default_text)
        scroll.setDocumentView_(text_view)
        alert.setAccessoryView_(scroll)

        alert.addButtonWithTitle_("Load")
        alert.addButtonWithTitle_("Cancel")
        response = alert.runModal()
        # NSAlertFirstButtonReturn == 1000 typically, but pyobjc maps using response codes; just check first button
        if response == 1000:
            url_text = text_view.string().strip()
            if url_text:
                f.setURL_(url_text)

    def toggleStayOnTopForActiveFrame_(self, sender):
        f = self.activeFrame()
        if f:
            f.toggleStayOnTop()

    def extractElementForActiveFrame_(self, sender):
        f = self.activeFrame()
        if f:
            f.startElementPicker()

    def clearExtractionForActiveFrame_(self, sender):
        f = self.activeFrame()
        if f:
            f.clearExtraction()

    def closeAllFrames_(self, sender):
        for f in list(self.frames):
            f.window.close()
        self.frames.clear()

    def terminate_(self, sender):
        NSApp().terminate_(self)


def main():
    # Create the app
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(NSApplicationActivationPolicyRegular)

    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)

    # Ensure the app comes to front
    NSRunningApplication.currentApplication().activateWithOptions_(NSApplicationActivateIgnoringOtherApps)

    app.run()


if __name__ == "__main__":
    main()
