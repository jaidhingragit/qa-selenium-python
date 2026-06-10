VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"

INVALID_CREDENTIALS = [
    {"username": "wronguser", "password": "SuperSecretPassword!", "label": "invalid_username"},
    {"username": "tomsmith", "password": "wrongpassword", "label": "invalid_password"},
    {"username": "", "password": "", "label": "empty_credentials"},
]

DROPDOWN_OPTIONS = {
    "1": "Option 1",
    "2": "Option 2",
}
DROPDOWN_DEFAULT_TEXT = "Please select an option"

CHECKBOX_STATES = {
    0: False,
    1: True,
}

ALERT_TEXTS = {
    "js_alert": "I am a JS Alert",
    "js_confirm": "I am a JS Confirm",
    "js_prompt": "I am a JS prompt",
}

PROMPT_INPUT_TEXT = "Hello Selenium"

RESULT_MESSAGES = {
    "alert_accepted": "You successfully clicked an alert",
    "confirm_accepted": "You clicked: Ok",
    "confirm_dismissed": "You clicked: Cancel",
    "prompt_accepted": f"You entered: {PROMPT_INPUT_TEXT}",
}

NEW_WINDOW_TEXT = "New Window"
