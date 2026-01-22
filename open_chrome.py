import webbrowser
import time

# Path to Chrome (update if your path is different)
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Register Chrome
webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))

# Wait a bit (optional)
time.sleep(2)

# Open URL
webbrowser.get('chrome').open("https://www.google.com")

print("Chrome opened with Google page")
