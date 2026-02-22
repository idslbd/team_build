# 🚀 Detailed Setup Guide - Toss Bot

This guide provides step-by-step instructions for setting up and running the Toss Bot on your system.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Configuration](#configuration)
4. [Running the Bot](#running-the-bot)
5. [Deployment Options](#deployment-options)
6. [Troubleshooting](#troubleshooting)

## Prerequisites

Before you begin, ensure you have:
- **Python 3.8+** installed ([Download here](https://www.python.org/downloads/))
- **Git** installed (optional, for cloning the repository)
- **Telegram App** on your device
- **Internet connection**

### Verify Python Installation

Open terminal/command prompt and run:
```bash
python --version
# or on macOS/Linux:
python3 --version
```

You should see Python 3.8 or higher.

## Installation Steps

### Step 1: Get the Code

**Option A: Clone from GitHub**
```bash
git clone https://github.com/yourusername/toss-bot.git
cd toss-bot
```

**Option B: Download ZIP**
1. Visit the GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open terminal in the extracted folder

### Step 2: Create Virtual Environment (Recommended)

Virtual environments keep project dependencies isolated from system Python.

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows (Command Prompt):**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

You should see `(venv)` at the start of your terminal line when activated.

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This installs:
- `python-telegram-bot` - Telegram Bot API wrapper

### Step 4: Get Telegram Bot Token

1. Open Telegram and find [@BotFather](https://t.me/botfather)
2. Send `/start` to begin
3. Send `/newbot` to create a new bot
4. Follow prompts:
   - Bot name: Enter a friendly name (e.g., "Toss Bot")
   - Bot username: Enter unique username ending with `bot` (e.g., `my_toss_bot`)
5. BotFather will provide your token
6. Keep the token safe and private

### Step 5: Configure Bot Token

Edit `bot.py` and find this line (around line 11):
```python
TOKEN = "8358239987:AAGqmCu7YSSsdR_VL92Bzmo9x-ko2Jw8KCc"
```

Replace it with your token:
```python
TOKEN = "YOUR_ACTUAL_TOKEN_HERE"
```

⚠️ **Important**: Never commit your real token to public GitHub repositories!

### Step 6: Create Initial Data Files (Optional)

The bot auto-creates JSON files on first run, but you can create them manually:

**players.json** (Sample):
```json
{
    "Rakib": 9,
    "Ali Noman": 9,
    "Aushraful Alam": 5
}
```

**admins.json** (Empty at start):
```json
[]
```

**users.json, attendance.json, moderators.json** (Empty):
```json
{}
```

## Configuration

### Setting First Admin

Run the bot and send any message:

```
$ python bot.py
✅ Bot is starting...
✅ Bot is running!
⚠️  To set up the first admin, send /addadmin YOUR_USER_ID
    To find your user ID, send any message to the bot and check logs
```

To find your User ID:
1. Send any message to the bot in Telegram
2. Check terminal for your User ID
3. Send `/addadmin YOUR_USER_ID` in Telegram chat

Example in terminal:
```
Message from user 123456789: /start
```

Then in Telegram:
```
/addadmin 123456789
```

### Customizing Players

Edit `players.json` or add players through bot using:
1. Click "➕ Add New Player" button, or
2. Type player name directly in chat

### Changing Player Weights

Use bot menu:
1. Send `/start`
2. Click "⚖️ Set Player Weights"
3. Select a player
4. Choose new strength (1-10)

## Running the Bot

### Start the Bot

```bash
python bot.py
```

Expected output:
```
✅ Bot is starting...
✅ Bot is running!
```

### In Telegram

1. Find your bot (search by username)
2. Send `/start`
3. You'll see the main menu

### Stop the Bot

Press `Ctrl + C` in terminal to stop the bot.

## Deployment Options

### Option 1: Local Machine (Simple)

Run the bot on your personal computer:

**Pros:**
- Easy to set up and test
- Full control

**Cons:**
- Must keep computer running
- Internet interruptions stop the bot

### Option 2: Cloud Hosting (Recommended for Public Use)

#### Using Heroku (Free tier available)

1. Create Heroku account at [heroku.com](https://www.heroku.com)
2. Install Heroku CLI
3. Create `Procfile` in project root:
   ```
   worker: python bot.py
   ```

4. Create `runtime.txt`:
   ```
   python-3.10.0
   ```

5. Deploy:
   ```bash
   heroku login
   heroku create your-bot-name
   heroku config:set TOKEN="your_token_here"
   git push heroku main
   heroku logs --tail
   ```

#### Using Railway (Simple, Reliable)

1. Sign up at [railway.app](https://railway.app)
2. Connect GitHub repository
3. Create environment variable: `TOKEN=your_token_here`
4. Deploy automatically on each push

#### Using PythonAnywhere (Beginner-friendly)

1. Create account at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload your code
3. Set up bot as Web app or Task
4. Run bot in terminal

#### Using AWS/Google Cloud (Advanced)

Deploy to cloud services like:
- AWS EC2
- Google Cloud Run
- Azure Functions

### Option 3: Keep-Alive Services

Use services that keep bot running 24/7:

- **UptimeRobot**: Free monitoring, doesn't run bot but can ping
- **Webhook**: Replace polling with webhooks for better efficiency

## Troubleshooting

### Bot doesn't respond

**Solution 1: Verify token**
```bash
# Temporarily add this to test
import requests
TOKEN = "YOUR_TOKEN"
url = f"https://api.telegram.org/bot{TOKEN}/getMe"
response = requests.get(url)
print(response.json())
```

If you get an error, the token is invalid.

**Solution 2: Check internet connection**
```bash
# Test connectivity
ping 8.8.8.8  # Google's DNS
```

**Solution 3: Restart bot**
```bash
# Stop with Ctrl+C, then restart
python bot.py
```

### Python/Module Errors

**"ModuleNotFoundError: No module named 'telegram'"**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**"SyntaxError" or code issues**
- Verify you're using Python 3.8+
- Check that you properly saved `bot.py`
- Look for typos in your token

### JSON File Errors

**"JSONDecodeError"**
- Delete corrupted JSON file (it will be recreated)
- Check file isn't being edited while bot runs

**Files not saving**
- Verify write permissions in directory
- Check available disk space
- Ensure JSON files have `.json` extension

### Bot Not Creating Teams

1. Add at least 2 players: `/addplayer Name`
2. Ensure players marked attendance
3. Set player weights: ⚖️ menu
4. Select players before making teams

### Webhook vs Polling

The bot uses **polling** (simpler but less efficient).

For production, consider switching to **webhooks** - requires more setup but is more efficient for cloud deployment.

## Advanced Configuration

### Custom Player List

Edit `players.json` with custom players and weights:
```json
{
    "Player One": 8,
    "Player Two": 6,
    "Player Three": 9
}
```

### Environment Variables (Secure)

Create `.env` file:
```
TOKEN=your_token_here
```

Modify `bot.py`:
```python
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")
```

Install python-dotenv:
```bash
pip install python-dotenv
```

### Team Names

The bot has preset professional team names. Customize in `bot.py` around line 29:
```python
TEAM_NAMES = [
    ["YourTeam1", "YourTeam2"],
    ["Team3", "Team4"]
]
```

## Next Steps

1. ✅ Installation complete
2. 🤖 Bot running locally
3. 🌐 Ready to deploy online
4. 📖 Read [FEATURES.md](FEATURES.md) for detailed feature documentation
5. 🚀 Deploy to production server

---

For more help, check the [README.md](README.md) or open an issue on GitHub!
