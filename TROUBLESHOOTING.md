# Pagelet Troubleshooting Guide

## Common Issues and Solutions

### 🚫 Pages Not Loading or Appearing Blank

#### Symptoms:
- Page shows "SUCCESS" in console but appears blank
- Content doesn't render properly
- JavaScript errors in console

#### Solutions:

1. **Right-click on the frame → "Show Page Debug Info"**
   - Check if Body Content Length is very small (< 1000 characters)
   - Look for JavaScript errors
   - Verify the page actually loaded

2. **Try Compatibility Mode:**
   - Right-click → "Reload with Compatibility Fixes"
   - Or press `Cmd+R` to reload
   - This adds JavaScript polyfills for newer features

3. **Check Console Output:**
   - Run the app from Terminal: `python3 browser_frame_app.py`
   - Look for JavaScript errors like "TypeError: i.at is not a function"
   - These indicate missing modern JavaScript features

4. **Test with Simple Sites First:**
   - Try Google.com to verify basic functionality
   - Then test problematic sites like locals.com

### 🔧 Site-Specific Issues

#### locals.com:
- Often loads but has JavaScript errors
- Try: Right-click → "Reload with Compatibility Fixes"
- The site may work but with reduced functionality

#### YouTube:
- Use Tools → YouTube Login Help for authentication issues
- May work better than other embedded solutions

#### Other Modern Sites:
- Sites using cutting-edge JavaScript may not work perfectly
- WebEngine in PyQt5 is based on Chromium but may lag behind

### 🛠️ Advanced Debugging

#### Run Test Script:
```bash
python3 test_loading.py https://example.com
```

#### Enable Console Output:
- JavaScript console messages appear in Terminal
- Look for specific error messages
- Check network requests and responses

#### Debug Information:
- Right-click frame → "Show Page Debug Info"
- Shows viewport size, content length, errors
- Helps identify if page loaded but didn't render

### 💡 Workarounds

1. **Use Mobile Versions:**
   - Try m.site.com instead of www.site.com
   - Mobile sites often have simpler JavaScript

2. **Alternative URLs:**
   - For YouTube: youtube.com/tv
   - Often have different compatibility requirements

3. **Browser Comparison:**
   - Test the same URL in Safari first
   - If it doesn't work there, it won't work in Pagelet

4. **Clear Cache:**
   - Restart the app to clear WebEngine cache
   - Sometimes helps with persistent issues

### 🔍 Understanding Error Messages

- **"TypeError: i.at is not a function"**: Site uses Array.at() - fixed by compatibility mode
- **"webkitStorageInfo is deprecated"**: Old API usage - automatically handled
- **Certificate errors**: SSL issues - automatically bypassed for compatibility
- **"Load finished: FAILED"**: Network/DNS issue - check internet connection

### 📋 Reporting Issues

When reporting problems, include:
1. The specific URL that's not working
2. Console output (JavaScript errors)
3. Debug info from right-click menu
4. Whether it works in Safari/Chrome
5. Your macOS version and Python version

### ⚡ Quick Fixes Checklist

- [ ] Try Cmd+R (reload with compatibility)
- [ ] Right-click → "Show Page Debug Info"
- [ ] Check console output in Terminal
- [ ] Test with google.com first
- [ ] Try mobile version of the site
- [ ] Restart the app completely

Most issues are related to modern JavaScript features not being fully supported in the embedded WebEngine. The compatibility fixes resolve many common problems.
