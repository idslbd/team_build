# 🎯 Complete Features Documentation - Toss Bot

Comprehensive guide to all features and functionalities of the Toss Bot.

## Table of Contents
1. [User Features](#user-features)
2. [Admin Features](#admin-features)
3. [Moderator Features](#moderator-features)
4. [Data Management](#data-management)
5. [Team Balancing Algorithm](#team-balancing-algorithm)
6. [Broadcasting System](#broadcasting-system)

---

## User Features

### Mark Attendance ✅

**Who can use:** Everyone

**What it does:**
- Players can quickly mark their presence for the match
- Single-tap interface for ease of use
- Shows current attendance count in real-time

**How to use:**
1. Send `/start` command
2. Select your name or player to mark attendance
3. Tap again to unmark attendance

**Display:**
- ✅ = Player is attending
- ⭕ = Player is not attending
- ✋ = Marked attendance indicator

**Example:**
```
✋ Mark Your Attendance (5 attending)

Attending: Rakib, Ali Noman, Aushraful Alam, Hasibul, Bablu Arif

Select your name:
```

### View Attendance 👥

**Who can use:** Everyone

**What it does:**
- See complete list of all players who marked attendance
- Count of total attending players
- Sorted by name

**Display Format:**
```
👥 Attendance List (8 players)

1. Ali Noman
2. Aushraful Alam
3. Bablu Arif
4. Hasibul
5. Jahid
6. Mahadi
7. Rakib
8. Tuhin
```

### View Main Menu 🏠

**What it shows:**
For regular users:
- ✋ Mark My Attendance
- 👥 View Attendance

For first-time users (if no admins):
```
No admins yet!
Your User ID: 123456789
To become admin, send: /addadmin 123456789
```

---

## Admin Features

### Create Teams ⚽

**Who can use:** Admins, Moderators

**Steps:**
1. Send `/start` → Click "⚽ Select Players & Make Teams"
2. Select players to include in teams
3. Click "✔️ Make Teams"
4. Bot automatically creates balanced teams

**Features:**
- Select all attended players automatically
- Select/deselect individual players
- See player attendance status (✋ indicator)
- Shows count of selected players

**Example Output:**
```
⚖️ Teams Generated!

🔴 Thunder (5 players | Strength: 39):
• Rakib (9) 👑
• Hasibul (9)
• Aushraful Alam (5)
• Mahadi (5)
• Baki (7)

🔵 Lightning (5 players | Strength: 38):
• Ali Noman (9) 👑
• Anik (7)
• Naim (7)
• Jahidul (8)
• Biplob Nag (6)
```

### Coin Toss 🪙

**Who can use:** Admins, Moderators

**What it does:**
- Randomly selects between Team A and Team B
- Determines which team gets first choice
- Shows winning team and captain

**Display:**
```
🪙 Flipping the coin...

🎉 Thunder Wins the Toss!

👑 Captain: Rakib
Thunder Players: Rakib, Hasibul, Aushraful Alam, ...
```

**Broadcasting:**
All players marked attendance receive toss result via DM.

### Manage Player Weights ⚖️

**Who can use:** Admins, Moderators

**Purpose:**
Set player skill levels for balanced team creation

**Strength Scale:**
- 1-3: Beginner
- 4-6: Average
- 7-9: Strong
- 10: Expert

**How to use:**
1. Click "⚖️ Set Player Weights"
2. Select a player
3. Choose new weight (1-10)
4. Weight saves immediately

**Default weight:** 5 (Average)

**Importance:**
Higher weights = better player
Bot balances teams to minimize strength difference

### Add New Player ➕

**Who can use:** Admins, Moderators, or Anyone (via text)

**Method 1 - Through UI:**
1. Click "➕ Add New Player"
2. Type player name in chat
3. Player added with default weight (5)

**Method 2 - Direct Text:**
Simply type the player's name in chat (not a command)

**Example:**
```
User: John Smith
Bot: ✅ John Smith has been added with default strength 5!
```

**Validation:**
- Prevents duplicate names
- Auto-sets weight to 5
- Saves to JSON file immediately

### Manage Admins 🔐

**Who can use:** Admins only

**What you can do:**
- View all current admins
- Add new admins from registered users
- Remove admins (except yourself and last admin)

**Restrictions:**
- Cannot remove yourself
- Cannot remove the last admin
- Requires user to be registered first

**Display Icons:**
- 🔐 = Admin
- 👮 = Moderator
- 👤 = Regular User

**Current admins shown with:**
```
🔐 Admin Management

Current Admins:
• User ID: 123456789
• User ID: 987654321

Click on a user to add/remove admin role:
🔐 = Admin | 👮 = Moderator | 👤 = Regular User
```

### Manage Moderators 👮

**Who can use:** Admins only

**What you can do:**
- View all moderators
- Add moderators from registered users
- Remove moderators

**Moderator Capabilities:**
- ✅ Create teams
- ✅ Mark attendance
- ✅ View attendance
- ✅ Set player weights
- ❌ Manage admins/moderators
- ❌ Manage users

**UI:**
Similar to admin management, shows all users with role indicators

### Manage Users 👥

**Who can use:** Admins only

**What you can do:**
- View all registered users with their roles
- Remove users from database
- Sync users from attendance records

**User Status Icons:**
- 🔐 (Admin)
- 👮 (Moderator)
- 👤 (Regular User)

**Remove User Function:**
Removes user from:
- users.json
- attendance.json
- admins.json (if admin)
- moderators.json (if moderator)
- players.json (if in list)

**Sync Users Button:**
Adds new users from attendance.json to users.json
- Only adds, never removes existing users
- Shows count of newly synced users

### Clear Attendance 🗑️

**Who can use:** Admins, Moderators

**What it does:**
- Clears all attendance records
- Useful for resetting between matches
- Users data in users.json is preserved

**Warning:**
```
This action clears all attendance!
Users data will be preserved.
```

---

## Moderator Features

Moderators have limited admin capabilities:

### ✅ Can Do:
- Mark attendance
- View attendance
- Create teams and select players
- Perform coin toss
- Add new players
- Set player weights

### ❌ Cannot Do:
- Manage admins
- Manage moderators
- Manage user database
- Clear attendance

**Use Case:** Trusted assistants who help organize matches without full admin power

---

## Data Management

### JSON Files Structure

#### players.json
```json
{
    "Rakib": 9,
    "Ali Noman": 9,
    "Aushraful Alam": 5,
    "Hasibul": 9,
    "Bablu Arif": 10
}
```
- Key: Player name
- Value: Weight (1-10)

#### attendance.json
```json
{
    "Rakib": 123456789,
    "Ali Noman": 987654321,
    "Hasibul": 555666777
}
```
- Key: Player name
- Value: User's Telegram ID

#### users.json
```json
{
    "Rakib": 123456789,
    "Ali Noman": 987654321
}
```
- Maps player names to Telegram user IDs
- Never cleared (persists across matches)

#### admins.json
```json
[123456789, 987654321]
```
- Array of Telegram user IDs with admin role

#### moderators.json
```json
[555666777, 444333222]
```
- Array of Telegram user IDs with moderator role

### Data Flow

```
User Marks Attendance
        ↓
Attendance Added to ATTENDANCE dict
        ↓
ATTENDANCE dict synced to users.json
        ↓
attendance.json file updated
        ↓
users.json file updated
```

### Data Persistence

- ✅ All changes saved to JSON immediately
- ✅ Data survives bot restarts
- ✅ Multiple instances can read the same data
- ❌ Multiple instances writing simultaneously may cause issues

**Best Practice:** Run only one bot instance per token

---

## Team Balancing Algorithm

### How Teams Are Created

The bot uses a **greedy balancing algorithm**:

1. **Sort players** by weight (descending)
2. **Alternate distribution**: Add highest remaining player to weaker team
3. **Result**: Nearly equal team strength

### Example

Players sorted by weight: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

```
Initial: Team A = [], Team B = []

1. Add 10 to A: A=[10] (10), B=[] (0)
2. Add 9 to B: A=[10] (10), B=[9] (9)
3. Add 8 to A: A=[10,8] (18), B=[9] (9)
4. Add 7 to B: A=[10,8] (18), B=[9,7] (16)
5. Add 6 to A: A=[10,8,6] (24), B=[9,7] (16)
6. Add 5 to B: A=[10,8,6] (24), B=[9,7,5] (21)
7. Add 4 to A: A=[10,8,6,4] (28), B=[9,7,5] (21)
8. Add 3 to B: A=[10,8,6,4] (28), B=[9,7,5,3] (24)
9. Add 2 to A: A=[10,8,6,4,2] (30), B=[9,7,5,3] (24)
10. Add 1 to B: A=[10,8,6,4,2] (30), B=[9,7,5,3,1] (25)
```

**Final Result:**
- Team A strength: 30
- Team B strength: 25
- Difference: 5 (minimal)

### Captain Selection

Highest weight player in each team becomes captain (👑):
- Team A Captain: Player with weight 10
- Team B Captain: Player with weight 9

### Team Names

Bot randomly selects professional team name pairs:
- Thunder & Lightning
- Eagles & Hawks
- Warriors & Gladiators
- Titans & Spartans
- Phoenix & Dragons
- Lions & Tigers
- Knights & Vikings
- Strikers & Attackers
- Champions & Legends
- Blasters & Crushers

---

## Broadcasting System

### What Gets Broadcast

**Events that trigger broadcasts:**

1. **Teams Created** ⚽
   - Sent when new teams generated
   - Includes full team rosters with captains
   - Goes to all attendance-marked players

2. **Coin Toss Results** 🪙
   - Sent immediately after toss
   - Shows winning team
   - Shows winning captain
   - Includes both full teams

3. **Attendance Updates** ✅
   - Optional feature for future versions

### Who Receives Broadcasts

- **All users in `attendance.json`**
- Sent as private Telegram messages
- No chat dependency

### Broadcast Message Format

**Team Creation:**
```
⚽ Teams Have Been Created!

🔴 Thunder:
• Rakib 👑
• Hasibul
• ...

🔵 Lightning:
• Ali Noman 👑
• Anik
• ...

Good luck! 🏆
```

**Coin Toss:**
```
🪙 Toss Result!

🎉 Thunder Wins the Toss!
👑 Captain: Rakib

🔴 Thunder:
[list...]

🔵 Lightning:
[list...]

Get ready to play! ⚽
```

### Error Handling

If a user blocks the bot:
- Broadcast logs the error
- Continues sending to other users
- No action needed from admin

---

## Command Reference

### Public Commands

| Command | Usage | Description |
|---------|-------|-------------|
| `/start` | `/start` | Open main menu |
| `/toss` | `/toss Team1 Team2` | Flip coin between two names |
| `/divide` | `/divide Name1 Name2 ...` | Split names into two teams |

### Admin/Moderator Commands

| Command | Usage | Permission |
|---------|-------|-----------|
| `/addadmin` | `/addadmin USER_ID` | Anyone (first time), Admins |
| `/removeadmin` | `/removeadmin USER_ID` | Admins |
| `/addmoderator` | `/addmoderator USER_ID` | Admins |
| `/removemoderator` | `/removemoderator USER_ID` | Admins |
| `/addplayer` | `/addplayer Name` | Admins, Moderators |
| `/removeuser` | `/removeuser Name` | Admins |
| `/syncusers` | `/syncusers` | Admins |
| `/manageusers` | `/manageusers` | Admins |

### Button-Based Features (No Commands)

Access through `/start` menu:
- Select Players & Make Teams
- Set Player Weights
- Manage Admins/Moderators
- Manage Users
- Clear Attendance

---

## Tips & Best Practices

### Before Each Match

1. ✅ Add any new players
2. ✅ Check/update player weights
3. ✅ Ask players to mark attendance
4. ✅ Create teams
5. ✅ Perform coin toss

### Managing Large Groups

- **Max recommended:** 30-50 players
- Use moderators to help manage
- Split very large groups into separate sessions

### Accuracy Tips

- Update player weights regularly
- Adjust weights based on recent form
- Use 1-10 scale effectively (don't cluster around 5-6)

### Troubleshooting Common Issues

**Teams are unbalanced:**
- Check player weights are set correctly
- Ensure higher-skilled players have higher weights

**Attendance not syncing:**
- Click "🔄 Sync from Attendance" button
- Or use `/syncusers` command

**Players can't mark their attendance:**
- Ensure player exists in players.json
- Check user is properly registered
- Manually add user if needed

---

## Advanced Usage

### Using with Multiple Chats

- Bot supports multiple simultaneous chat groups
- Each chat has independent team selection
- Attendance is global (shared across chats)

### API Integration

The bot uses the Telegram Bot API:
- HTTP-based
- Polling method (checks for updates every second)
- Can be switched to webhooks for production

### Extending the Bot

To add custom features:
1. Edit `bot.py`
2. Add new handler functions
3. Register handler in `main` section
4. Test thoroughly

Example adding a new command:
```python
async def my_custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Custom response!")

# In main:
app.add_handler(CommandHandler("mycommand", my_custom_command))
```

---

## FAQ

**Q: Can I use same bot in multiple groups?**
A: Yes! Attendance is global, but team selections are per-chat.

**Q: What happens if I clear attendance?**
A: Only attendance.json is cleared. users.json is preserved.

**Q: Can moderators add other moderators?**
A: No, only admins can manage user roles.

**Q: How many players can I add?**
A: Unlimited! But UI is optimized for ~30-50 players.

**Q: Can I restore deleted players?**
A: No. Backup your players.json file regularly.

**Q: Does bot work offline?**
A: No, requires internet connection to Telegram servers.

---

For questions or issues, please open an issue on GitHub!

**Happy match organizing! ⚽**
