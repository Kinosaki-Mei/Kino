"""Send a test message to LINE without Grok.

Usage:
  python test_send.py                  -> broadcast to all friends of the bot
  python test_send.py U1234abcd...     -> push to one user ID
"""
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

token = os.environ.get("LINE_CHANNEL_ACCESS_TOKEN")
if not token:
    sys.exit("LINE_CHANNEL_ACCESS_TOKEN is missing. Check your .env file.")

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
}
message = {"type": "text", "text": "Test message from the bot. LINE connection works!"}

if len(sys.argv) > 1:
    url = "https://api.line.me/v2/bot/message/push"
    body = {"to": sys.argv[1], "messages": [message]}
    print(f"Pushing to {sys.argv[1]} ...")
else:
    url = "https://api.line.me/v2/bot/message/broadcast"
    body = {"messages": [message]}
    print("Broadcasting to all friends ...")

resp = requests.post(url, headers=headers, json=body, timeout=15)

if resp.status_code == 200:
    print("Success! Check LINE.")
else:
    print(f"Failed: HTTP {resp.status_code}")
    print(resp.text)
    if resp.status_code == 401:
        print("-> The channel access token is wrong or expired. Issue a new one.")
    elif resp.status_code == 400 and len(sys.argv) > 1:
        print("-> The user ID is wrong, or this user hasn't added the bot as a friend.")
