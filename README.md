# ⚽ Toss Bot - Telegram Football Team Management Bot

A powerful Telegram bot for managing football/soccer attendance, creating balanced teams, and performing team coin tosses. Perfect for organizing sports events with player selection, weight-based team balancing, and automated team broadcasting.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8+-blue)

## 🌟 Features

### Core Functionality
- **✅ Attendance Management**: Players mark their presence with a single tap
- **👥 Team Selection**: Admins select players for team creation
- **⚖️ Smart Team Balancing**: Creates balanced teams based on player skill weights
- **🪙 Coin Toss**: Randomly determine which team goes first
- **📢 Broadcasting**: Automatically notify all players of teams and toss results

### User Roles
- **👑 Admins**: Full control over bot features
- **👮 Moderators**: Create teams and manage attendance (limited admin rights)
- **👤 Regular Users**: Mark attendance and view team information

### Player Management
- **➕ Add/Remove Players**: Dynamically manage the player pool
- **⚖️ Skill Weights**: Assign strength levels (1-10) for balanced teams
- **💾 Persistent Data**: All data saved to JSON files

### Administrative Features
- **🔐 Admin Management**: Add/remove admin users
- **👮 Moderator Management**: Control moderator access
- **👥 User Management**: Track and manage registered users
- **🗑️ Attendance Clearing**: Reset attendance for new events
- **🔄 User Sync**: Synchronize users from attendance records

## 📋 Requirements

- Python 3.8 or higher
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- `python-telegram-bot` library
- Internet connection

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/toss-bot.git
cd toss-bot
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Bot Token
Open `bot.py` and replace the TOKEN with your Telegram bot token:

```python
TOKEN = "YOUR_BOT_TOKEN_HERE"
```

To get a bot token:
1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/start` and follow instructions to create a new bot
3. Copy the token provided

### 5. Run the Bot
```bash
python bot.py
```

You should see:
```
✅ Bot is starting...
✅ Bot is running!
⚠️  To set up the first admin, send /addadmin YOUR_USER_ID
    To find your user ID, send any message to the bot and check logs
```

## 🎮 Quick Start Guide

### Finding Your User ID
1. Start the bot with `/start`
2. Check your terminal logs for your user ID
3. This will be displayed when no admins exist

### Setting Up First Admin
```
/addadmin YOUR_USER_ID
```

### Basic Commands

| Command | Description | Who Can Use |
|---------|-------------|------------|
| `/start` | Show main menu | Everyone |
| `/addadmin USER_ID` | Make user an admin | Anyone (first time), Admins |
| `/addmoderator USER_ID` | Make user a moderator | Admins |
| `/removeadmin USER_ID` | Remove admin | Admins |
| `/removemoderator USER_ID` | Remove moderator | Admins |
| `/addplayer NAME` | Add new player | Admins/Moderators |
| `/removeuser NAME` | Remove user from database | Admins |
| `/syncusers` | Sync users from attendance | Admins |
| `/toss TEAM1 TEAM2` | Flip a coin between two teams | Everyone |
| `/divide NAME1 NAME2 ...` | Divide players into two equal teams | Everyone |

## 📱 User Interface

### Main Menu (Regular User)
- ✋ Mark My Attendance
- 👥 View Attendance
- ➕ Add New Player (if sent as text)

### Admin Menu
All regular user features plus:
- ⚽ Select Players & Make Teams
- 🪙 Toss Between Teams
- ⚖️ Set Player Weights
- 🔐 Manage Admins
- 👮 Manage Moderators
- 👤 Manage Users

## 💾 Data Files

The bot uses JSON files to store data:

- **players.json**: Contains all players and their skill weights (1-10)
- **attendance.json**: Current attendance records
- **users.json**: Registered users and their Telegram user IDs
- **admins.json**: User IDs of admin users
- **moderators.json**: User IDs of moderator users

**Note**: These files are auto-created if they don't exist. Never delete `players.json` manually.

## ⚖️ Team Balancing Algorithm

The bot creates balanced teams by:
1. Sorting players by their skill weight (descending)
2. Distributing players to minimize total strength difference
3. Marking highest weight player as captain

Example:
```
Players: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
Team A: [10, 8, 6, 4, 2] (strength: 30)
Team B: [9, 7, 5, 3, 1] (strength: 25)
```

## 🔒 Security & Permissions

- Only admins can manage system settings
- Users can only mark their own attendance
- Admins cannot be removed if they're the last one
- Users persist in `users.json` even after attendance is cleared
- All data changes are immediately saved to files

## 🐛 Troubleshooting

### Bot doesn't respond
- Verify your bot token is correct
- Check if bot has internet connection
- Ensure bot is still running (check terminal)

### Players not appearing
- Make sure `players.json` exists
- Add players using `/addplayer` or by sending player names as text messages

### Teams not balanced
- Check player weights in the weight menu
- Ensure weights are set to appropriate values (1-10)

### Attendance not persisting
- Verify write permissions in the bot directory
- Check if `attendance.json` is being created

## 📚 Project Structure

```
toss-bot/
├── bot.py                 # Main bot application
├── players.json          # Player data & weights
├── attendance.json       # Current attendance
├── users.json           # Registered users
├── admins.json          # Admin user IDs
├── moderators.json      # Moderator user IDs
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore rules
├── README.md           # This file
├── SETUP.md            # Detailed setup guide
├── FEATURES.md         # Detailed features documentation
└── LICENSE             # MIT License
```

## 🎯 Use Cases

- 🏃 Organize regular football/soccer matches
- 👥 Manage attendance for sports events
- 🏆 Create fair and balanced teams
- 📊 Track player participation
- 🔔 Notify players of match details
- ⚽ Automate team selection process

## 🚀 Future Enhancements

Potential features for future versions:
- Match history and statistics
- Leaderboards
- Performance tracking
- Team formation recommendations
- Automatic scheduling
- Multi-language support
- Detailed analytics dashboard

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions
- Include bot logs and error messages when reporting bugs

## 👨‍💻 Author

Created and maintained by Rakib Mac

## 🙏 Acknowledgments

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) library
- Telegram Bot API
- All contributors and users

---

**Made with ❤️ for football enthusiasts**

Last Updated: February 2026
