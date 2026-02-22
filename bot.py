import random
import logging
import json
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

# 1. PASTE YOUR TOKEN HERE
TOKEN = "YOUR_BOT_TOKEN_HERE"

# Setup basic logging to see errors in your terminal
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# JSON file paths
PLAYERS_FILE = "players.json"
ADMINS_FILE = "admins.json"
MODERATORS_FILE = "moderators.json"
USERS_FILE = "users.json"
ATTENDANCE_FILE = "attendance.json"

# Professional team names
TEAM_NAMES = [
    ["Thunder", "Lightning"],
    ["Eagles", "Hawks"],
    ["Warriors", "Gladiators"],
    ["Titans", "Spartans"],
    ["Phoenix", "Dragons"],
    ["Lions", "Tigers"],
    ["Knights", "Vikings"],
    ["Strikers", "Attackers"],
    ["Champions", "Legends"],
    ["Blasters", "Crushers"]
]

# Load/Save functions
def load_json_file(filename, default_value):
    """Load data from JSON file"""
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                return json.load(f)
        except:
            return default_value
    else:
        save_json_file(filename, default_value)
        return default_value

def save_json_file(filename, data):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

# Load players from JSON file
def load_players():
    """Load players from JSON file"""
    players = load_json_file(PLAYERS_FILE, get_default_players())
    return players

def get_default_players():
    """Return default player list"""
    return {
        "Rakib": 9,
        "Ali Noman": 9,
        "Aushraful Alam": 5,
        "Hasibul": 9,
        "Bablu Arif": 10,
        "Biplob Nag": 6,
        "Ovijit": 8,
        "Anik": 7,
        "Naim": 7,
        "Shajib": 6,
        "Mahadi": 5,
        "Baki": 7,
        "Jahidul": 8,
        "Jahid": 10,
        "Protik": 6,
        "Fahad Qadri": 6,
        "Ayon": 8,
        "Tuhin": 9,
        "Rasel": 7,
        "Shafilullah": 8,
        "Nazim": 6,
        "Showmikh": 9
    }

def save_players(players):
    """Save players to JSON file"""
    save_json_file(PLAYERS_FILE, players)

def load_admins():
    """Load admin user IDs from JSON file"""
    return load_json_file(ADMINS_FILE, [])

def save_admins(admins):
    """Save admin user IDs to JSON file"""
    save_json_file(ADMINS_FILE, admins)

def load_moderators():
    """Load moderator user IDs from JSON file"""
    return load_json_file(MODERATORS_FILE, [])

def save_moderators(moderators):
    """Save moderator user IDs to JSON file"""
    save_json_file(MODERATORS_FILE, moderators)

def load_users():
    """Load user IDs from JSON file"""
    return load_json_file(USERS_FILE, {})

def save_users(users):
    """Save user IDs to JSON file"""
    save_json_file(USERS_FILE, users)

def sync_users_from_attendance():
    """Sync users.json with user IDs from attendance.json - add only, never remove"""
    global USERS
    # Add new users from attendance to USERS, but never remove existing ones
    for player_name, user_id in ATTENDANCE.items():
        if player_name not in USERS:
            USERS[player_name] = user_id
    save_users(USERS)

def is_admin(user_id):
    """Check if user is an admin"""
    return user_id in ADMINS

def is_moderator(user_id):
    """Check if user is a moderator"""
    return user_id in MODERATORS

def is_admin_or_moderator(user_id):
    """Check if user is an admin or moderator"""
    return user_id in ADMINS or user_id in MODERATORS

def load_attendance():
    """Load attendance data from JSON file"""
    return load_json_file(ATTENDANCE_FILE, {})

def save_attendance(attendance):
    """Save attendance data to JSON file"""
    save_json_file(ATTENDANCE_FILE, attendance)

def get_player_list():
    """Get list of all players who marked attendance"""
    return list(ATTENDANCE.keys())

def get_user_id_for_player(player_name):
    """Get user ID for a specific player"""
    return ATTENDANCE.get(player_name, None)

def add_player_to_attendance(player_name, user_id):
    """Add player to attendance with their user ID"""
    ATTENDANCE[player_name] = user_id
    # Sync users.json whenever attendance changes
    sync_users_from_attendance()

def remove_player_from_attendance(player_name):
    """Remove player from attendance"""
    if player_name in ATTENDANCE:
        del ATTENDANCE[player_name]
    # DO NOT sync users.json when attendance is removed
    # Users persist in users.json even after clearing attendance

# Load data at startup
PLAYERS = load_players()
ADMINS = load_admins()
MODERATORS = load_moderators()
USERS = load_users()
ATTENDANCE = load_attendance()

# Sync users on startup
sync_users_from_attendance()

# Store selected players per chat
selected_players = {}

async def broadcast_to_players(context, chat_id, message, reply_markup=None):
    """Send message to all users who marked attendance"""
    # Get all user IDs from attendance
    all_user_ids = set(ATTENDANCE.values())
    
    if all_user_ids:
        for user_id in all_user_ids:
            try:
                await context.bot.send_message(
                    chat_id=user_id,
                    text=message,
                    reply_markup=reply_markup,
                    parse_mode="Markdown"
                )
            except Exception as e:
                print(f"Failed to send message to user {user_id}: {e}")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Main menu with buttons"""
    user_id = update.effective_user.id
    user_name = update.effective_user.first_name
    chat_id = str(update.effective_chat.id)
    
    # Check if user is admin
    if is_admin(user_id):
        attended_list = get_player_list()
        attended_count = len(attended_list)
        
        keyboard = [
            [InlineKeyboardButton("✋ Mark My Attendance", callback_data='admin_mark_attendance')],
            [InlineKeyboardButton("👥 View Attendance", callback_data='view_attendance')],
            [InlineKeyboardButton("⚽ Select Players & Make Teams", callback_data='select_players')],
            [InlineKeyboardButton("🪙 Toss Between Teams", callback_data='toss_menu')],
            [InlineKeyboardButton("➕ Add New Player", callback_data='add_player_prompt')],
            [InlineKeyboardButton("⚖️ Set Player Weights", callback_data='weight_menu')],
            [InlineKeyboardButton("🔐 Manage Admins", callback_data='manage_admins')],
            [InlineKeyboardButton("👮 Manage Moderators", callback_data='manage_moderators')],
            [InlineKeyboardButton("👤 Manage Users", callback_data='manage_users')]
        ]
        msg = f"👋 **Welcome Admin {user_name}!**\n\nChoose an option below:"
    elif is_moderator(user_id):
        # Moderator menu (same as admin but without admin/moderator management)
        attended_list = get_player_list()
        attended_count = len(attended_list)
        
        keyboard = [
            [InlineKeyboardButton("✋ Mark My Attendance", callback_data='admin_mark_attendance')],
            [InlineKeyboardButton("👥 View Attendance", callback_data='view_attendance')],
            [InlineKeyboardButton("⚽ Select Players & Make Teams", callback_data='select_players')],
            [InlineKeyboardButton("🪙 Toss Between Teams", callback_data='toss_menu')],
            [InlineKeyboardButton("➕ Add New Player", callback_data='add_player_prompt')],
            [InlineKeyboardButton("⚖️ Set Player Weights", callback_data='weight_menu')]
        ]
        msg = f"👋 **Welcome Moderator {user_name}!**\n\nChoose an option below:"
    else:
        # Show player buttons for regular users
        keyboard = []
        attended_list = get_player_list()
        
        # Check if user exists in users.json - find their player name
        user_player_name = None
        for player_name, player_user_id in USERS.items():
            if player_user_id == user_id:
                user_player_name = player_name
                break
        
        if user_player_name:
            # User exists in users.json - show only their own name
            check = "✅" if user_player_name in attended_list else "⭕"
            keyboard.append([InlineKeyboardButton(f"{check} {user_player_name}", callback_data=f'player_attend_{user_player_name}')])
            msg = f"👋 **Welcome {user_name}!**\n\nMark your attendance:"
        else:
            # New user - show all players
            player_names = list(PLAYERS.keys())
            
            # Create 2-column layout for player buttons
            for i in range(0, len(player_names), 2):
                row = []
                for j in range(2):
                    if i + j < len(player_names):
                        player = player_names[i + j]
                        check = "✅" if player in attended_list else "⭕"
                        row.append(InlineKeyboardButton(f"{check} {player}", callback_data=f'player_attend_{player}'))
                keyboard.append(row)
            
            # Show user ID only if no admins exist yet
            if len(ADMINS) == 0:
                msg = f"👋 **Welcome {user_name}!**\n\n🔐 **No admins yet!**\nYour User ID: `{user_id}`\nTo become admin, send: `/addadmin {user_id}`\n\nSelect your name to mark attendance:"
            else:
                msg = f"👋 **Welcome {user_name}!**\n\nSelect your name to mark attendance:"
        
        keyboard.append([InlineKeyboardButton("👥 View Attendance", callback_data='view_attendance')])
        
        attended_count = len(attended_list)
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Check if this is from a callback query or a direct message
    if update.callback_query:
        await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        sent_message = await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
        # Pin the menu message
        try:
            await context.bot.pin_chat_message(chat_id=update.effective_chat.id, message_id=sent_message.message_id, disable_notification=True)
        except Exception as e:
            logging.warning(f"Could not pin message: {e}")

async def toss(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Randomly picks between two teams"""
    if len(context.args) < 2:
        await update.message.reply_text("❌ Usage: `/toss Team1 Team2`")
        return

    winner = random.choice([context.args[0], context.args[1]])
    await update.message.reply_text(f"🪙 Flipping... \n\n🎉 Winner: **{winner}**!", parse_mode="Markdown")

async def divide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Splits players into two equal teams"""
    players = context.args
    if len(players) < 2:
        await update.message.reply_text("❌ Please provide at least 2 names.")
        return

    random.shuffle(players)
    mid = len(players) // 2
    team1 = players[:mid]
    team2 = players[mid:]

    msg = (
        "⚖️ **Teams Generated!**\n\n"
        f"🔴 **Team A:** {', '.join(team1)}\n"
        f"🔵 **Team B:** {', '.join(team2)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def select_players(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show player selection menu - Admin/Moderator only"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can create teams!", show_alert=True)
        return
    
    chat_id = update.effective_chat.id
    
    # Get ALL players who marked attendance
    all_attended = get_player_list()
    
    if chat_id not in selected_players:
        # By default, select all players who marked attendance
        selected_players[chat_id] = all_attended.copy()
    
    keyboard = []
    # Show ALL players, not just those who attended
    player_names = list(PLAYERS.keys())
    # Create 2-column layout for players
    for i in range(0, len(player_names), 2):
        row = []
        for j in range(2):
            if i + j < len(player_names):
                player = player_names[i + j]
                # Show attendance status
                in_attendance = player in all_attended
                check = "✅" if player in selected_players[chat_id] else "⭕"
                attendance_mark = " ✋" if in_attendance else ""
                row.append(InlineKeyboardButton(f"{check} {player}{attendance_mark}", callback_data=f'toggle_{player}'))
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("✔️ Make Teams", callback_data='make_teams')])
    keyboard.append([InlineKeyboardButton("🔄 Select All", callback_data='select_all_attended')])
    keyboard.append([InlineKeyboardButton("❌ Deselect All", callback_data='clear_selection')])
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    selected_count = len(selected_players[chat_id])
    attended_count = len(all_attended)
    total_players = len(PLAYERS)
    selected_names = ", ".join(selected_players[chat_id]) if selected_players[chat_id] else "None"
    msg = (
        f"👥 **Select Players for Teams**\n\n"
        f"**Total Players:** {total_players}\n"
        f"**Attended (All Chats):** {attended_count} players\n"
        f"**Selected:** {selected_count} players\n\n"
        f"**Selected:** {selected_names}\n\n"
        f"✋ = Marked Attendance\n"
        f"Tap to select/deselect players:"
    )
    
    if update.message:
        await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def mark_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Allow player to mark attendance"""
    chat_id = str(update.effective_chat.id)
    user_name = update.effective_user.first_name
    
    # Show player list for attendance
    keyboard = []
    player_names = list(PLAYERS.keys())
    
    attended_list = get_player_list(chat_id)
    
    # Create 2-column layout for player buttons
    for i in range(0, len(player_names), 2):
        row = []
        for j in range(2):
            if i + j < len(player_names):
                player = player_names[i + j]
                check = "✅" if player in attended_list else "⭕"
                row.append(InlineKeyboardButton(f"{check}{player}", callback_data=f'attend_{player}'))
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    attended_count = len(attended_list)
    attended_names = ", ".join(attended_list) if attended_list else "None"
    
    msg = f"✋ **Mark Your Attendance** ({attended_count} attending)\n\n**Attending:** {attended_names}\n\nSelect your name:"
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def toggle_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str):
    """Toggle player attendance - users can only mark their own attendance or unclaimed players"""
    chat_id = str(update.effective_chat.id)
    user_id = update.effective_user.id
    
    # Check if user exists in users.json and get their player name
    user_player_name = None
    for player_name, player_user_id in USERS.items():
        if player_user_id == user_id:
            user_player_name = player_name
            break
    
    # If user exists in users.json, they can ONLY mark their own player
    if user_player_name and player != user_player_name:
        await update.callback_query.answer(f"❌ You can only mark attendance for {user_player_name}!", show_alert=True)
        return
    
    # If user is NOT in users.json, they cannot mark attendance for players who ARE in users.json
    if not user_player_name and player in USERS:
        await update.callback_query.answer(f"❌ {player} is already registered to another user!", show_alert=True)
        return
    
    attended_list = get_player_list(chat_id)
    
    if player in attended_list:
        remove_player_from_attendance(chat_id, player, user_id)
        await update.callback_query.answer(f"❌ {player} removed from attendance")
    else:
        add_player_to_attendance(chat_id, player, user_id)
        await update.callback_query.answer(f"✅ {player} marked present!")
    
    save_attendance(ATTENDANCE)
    await mark_attendance(update, context)

async def player_toggle_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str):
    """Toggle player attendance - users can only mark their own attendance or unclaimed players"""
    chat_id = str(update.effective_chat.id)
    user_id = update.effective_user.id
    
    # Check if user exists in users.json and get their player name
    user_player_name = None
    for player_name, player_user_id in USERS.items():
        if player_user_id == user_id:
            user_player_name = player_name
            break
    
    # If user exists in users.json, they can ONLY mark their own player
    if user_player_name and player != user_player_name:
        await update.callback_query.answer(f"❌ You can only mark attendance for {user_player_name}!", show_alert=True)
        return
    
    # If user is NOT in users.json, they cannot mark attendance for players who ARE in users.json
    if not user_player_name and player in USERS:
        await update.callback_query.answer(f"❌ {player} is already registered to another user!", show_alert=True)
        return
    
    # Get current player list
    player_list = get_player_list()
    
    if player in player_list:
        # Remove from attendance
        remove_player_from_attendance(player)
        await update.callback_query.answer(f"❌ {player} removed from attendance")
    else:
        # Add to attendance
        add_player_to_attendance(player, user_id)
        await update.callback_query.answer(f"✅ {player} marked present!")
    
    save_attendance(ATTENDANCE)
    # Refresh the main menu
    await start(update, context)

async def admin_mark_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Allow admin/moderator to mark their attendance"""
    chat_id = str(update.effective_chat.id)
    user_id = update.effective_user.id
    user_name = update.effective_user.first_name
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Access denied!", show_alert=True)
        return
    
    # Show player list for attendance
    keyboard = []
    player_names = list(PLAYERS.keys())
    
    attended_list = get_player_list()
    
    # Create 2-column layout for player buttons
    for i in range(0, len(player_names), 2):
        row = []
        for j in range(2):
            if i + j < len(player_names):
                player = player_names[i + j]
                check = "✅" if player in attended_list else "⭕"
                row.append(InlineKeyboardButton(f"{check} {player}", callback_data=f'admin_attend_{player}'))
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    attended_count = len(attended_list)
    attended_names = ", ".join(attended_list) if attended_list else "None"
    
    msg = f"✋ **Mark Your Attendance** ({attended_count} attending)\n\n**Attending:** {attended_names}\n\nSelect your name:"
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def admin_toggle_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str):
    """Toggle attendance - users can only mark their own attendance or unclaimed players"""
    chat_id = str(update.effective_chat.id)
    user_id = update.effective_user.id
    
    # Check if user exists in users.json and get their player name
    user_player_name = None
    for player_name, player_user_id in USERS.items():
        if player_user_id == user_id:
            user_player_name = player_name
            break
    
    # If user exists in users.json, they can ONLY mark their own player
    if user_player_name and player != user_player_name:
        await update.callback_query.answer(f"❌ You can only mark attendance for {user_player_name}!", show_alert=True)
        return
    
    # If user is NOT in users.json, they cannot mark attendance for players who ARE in users.json
    if not user_player_name and player in USERS:
        await update.callback_query.answer(f"❌ {player} is already registered to another user!", show_alert=True)
        return
    
    # Get current player list
    player_list = get_player_list()
    
    if player in player_list:
        # Remove from attendance
        remove_player_from_attendance(player)
        await update.callback_query.answer(f"❌ {player} removed from attendance")
    else:
        # Add to attendance
        add_player_to_attendance(player, user_id)
        await update.callback_query.answer(f"✅ {player} marked present!")
    
    save_attendance(ATTENDANCE)
    # Refresh the attendance menu
    await admin_mark_attendance(update, context)

async def view_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """View attendance list"""
    global ATTENDANCE
    
    # Reload attendance data from file to get latest changes
    ATTENDANCE = load_attendance()
    
    user_id = update.effective_user.id
    
    # Get all players who marked attendance
    player_list = get_player_list()
    
    if not player_list:
        msg = "👥 **Attendance List**\n\n❌ No one has marked attendance yet."
    else:
        attended_list = "\n".join([f"{i+1}. {name}" for i, name in enumerate(sorted(player_list))])
        msg = f"👥 **Attendance List** ({len(player_list)} players)\n\n{attended_list}"
    
    # Show clear button only for admins/moderators
    if is_admin_or_moderator(user_id):
        keyboard = [[InlineKeyboardButton("🗑️ Clear All Attendance", callback_data='clear_attendance')],
                    [InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]]
    else:
        keyboard = [[InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def clear_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Clear attendance - Admin/Moderator only"""
    global ATTENDANCE
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can clear attendance!", show_alert=True)
        return
    
    # Clear all attendance from all chats
    ATTENDANCE = {}
    save_attendance(ATTENDANCE)
    # DO NOT clear users.json - users persist
    await update.callback_query.answer("✅ All attendance cleared! Users data preserved.")
    await view_attendance(update, context)

async def manage_admins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manage admin users - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.callback_query.answer("❌ Only admins can manage admins!", show_alert=True)
        return
    
    # Show current admins
    admin_list = "\n".join([f"• User ID: {admin_id}" for admin_id in ADMINS]) if ADMINS else "No admins yet"
    
    # Create buttons from users.json
    keyboard = []
    
    if USERS:
        # Create user buttons in 2-column layout
        user_items = list(USERS.items())
        for i in range(0, len(user_items), 2):
            row = []
            for j in range(2):
                if i + j < len(user_items):
                    name, uid = user_items[i + j]
                    is_current_admin = uid in ADMINS
                    is_moderator = uid in MODERATORS
                    
                    # Determine icon and status
                    if is_current_admin:
                        icon = "🔐"
                        status = " (You)" if uid == user_id else ""
                    elif is_moderator:
                        icon = "👮"
                        status = " (Mod)"
                    else:
                        icon = "👤"
                        status = ""
                    
                    row.append(InlineKeyboardButton(
                        f"{icon} {name}{status}", 
                        callback_data=f'toggle_admin_{uid}_{name}'
                    ))
            keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = (
        "🔐 **Admin Management**\n\n"
        f"**Current Admins:**\n{admin_list}\n\n"
        f"**Your User ID:** {user_id}\n\n"
        "🔐 = Admin | 👮 = Moderator | 👤 = Regular User\n\n"
        "Click on a user below to add/remove admin role:"
    )
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def add_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add a new admin"""
    user_id = update.effective_user.id
    
    # Allow first admin to be added by anyone if no admins exist
    if len(ADMINS) > 0 and not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can add new admins!")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/addadmin USER_ID`", parse_mode="Markdown")
        return
    
    try:
        new_admin_id = int(context.args[0])
        if new_admin_id in ADMINS:
            await update.message.reply_text(f"❌ User ID {new_admin_id} is already an admin!")
            return
        
        ADMINS.append(new_admin_id)
        save_admins(ADMINS)
        
        if len(ADMINS) == 1:
            await update.message.reply_text(f"✅ User ID {new_admin_id} has been added as the first admin! 🎉")
        else:
            await update.message.reply_text(f"✅ User ID {new_admin_id} has been added as admin!")
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID! Please provide a numeric user ID.")

async def remove_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove an admin"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can remove admins!")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/removeadmin USER_ID`", parse_mode="Markdown")
        return
    
    try:
        admin_id = int(context.args[0])
        if admin_id not in ADMINS:
            await update.message.reply_text(f"❌ User ID {admin_id} is not an admin!")
            return
        
        ADMINS.remove(admin_id)
        save_admins(ADMINS)
        await update.message.reply_text(f"✅ User ID {admin_id} has been removed from admins!")
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID! Please provide a numeric user ID.")

async def add_player(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add a new player to the list"""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/addplayer PlayerName`", parse_mode="Markdown")
        return
    
    new_player = " ".join(context.args)
    if new_player in PLAYERS:
        await update.message.reply_text(f"❌ **{new_player}** is already in the player list!", parse_mode="Markdown")
        return
    
    PLAYERS.append(new_player)
    await update.message.reply_text(f"✅ **{new_player}** has been added to the player list!", parse_mode="Markdown")

async def make_teams_from_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Create teams from selected players"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can create teams!", show_alert=True)
        return
    
    chat_id = update.effective_chat.id
    
    if chat_id not in selected_players or len(selected_players[chat_id]) < 2:
        msg = "❌ Please select at least 2 players first."
        if update.message:
            await update.message.reply_text(msg, parse_mode="Markdown")
        else:
            await update.callback_query.message.reply_text(msg, parse_mode="Markdown")
        return
    
    players = selected_players[chat_id].copy()
    
    # Balance teams by weight
    team1, team2 = balance_teams_by_weight(players)
    
    # Calculate team strengths
    team1_strength = sum(PLAYERS[p] for p in team1)
    team2_strength = sum(PLAYERS[p] for p in team2)
    
    # Find captains (highest weight in each team)
    team1_captain = max(team1, key=lambda p: PLAYERS[p])
    team2_captain = max(team2, key=lambda p: PLAYERS[p])
    
    # Generate professional team names
    team_name_pair = random.choice(TEAM_NAMES)
    team1_name = team_name_pair[0]
    team2_name = team_name_pair[1]
    
    # Store teams for toss
    if chat_id not in context.bot_data:
        context.bot_data[chat_id] = {}
    context.bot_data[chat_id]['team1'] = team1
    context.bot_data[chat_id]['team2'] = team2
    context.bot_data[chat_id]['team1_captain'] = team1_captain
    context.bot_data[chat_id]['team2_captain'] = team2_captain
    context.bot_data[chat_id]['team1_name'] = team1_name
    context.bot_data[chat_id]['team2_name'] = team2_name
    
    # Format team lists with captain marked
    team1_list = "\n".join([f"• {p} {'👑' if p == team1_captain else ''}" for p in team1])
    team2_list = "\n".join([f"• {p} {'👑' if p == team2_captain else ''}" for p in team2])
    
    msg = (
        "⚖️ **Teams Generated!**\n\n"
        f"🔴 **{team1_name} ({len(team1)} players | Strength: {team1_strength}):**\n"
        f"{team1_list}\n\n"
        f"🔵 **{team2_name} ({len(team2)} players | Strength: {team2_strength}):**\n"
        f"{team2_list}"
    )
    
    keyboard = [
        [InlineKeyboardButton("🪙 Toss Between Current Teams", callback_data='toss_teams')],
        [InlineKeyboardButton("🔄 Reshuffle Teams", callback_data='make_teams')],
        [InlineKeyboardButton("👥 Select Players Again", callback_data='select_players')],
        [InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.message:
        await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.callback_query.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    
    # Broadcast team results to all players who marked attendance
    broadcast_msg = (
        "⚽ **Teams Have Been Created!**\n\n"
        f"🔴 **{team1_name}:**\n{team1_list}\n\n"
        f"🔵 **{team2_name}:**\n{team2_list}\n\n"
        "Good luck! 🏆"
    )
    await broadcast_to_players(context, chat_id, broadcast_msg)

def balance_teams_by_weight(players):
    """Balance teams by distributing players to minimize strength difference"""
    # Sort players by weight (descending)
    sorted_players = sorted(players, key=lambda p: PLAYERS[p], reverse=True)
    
    team1 = []
    team2 = []
    team1_strength = 0
    team2_strength = 0
    
    # Distribute players to balance strength
    for player in sorted_players:
        player_weight = PLAYERS[player]
        if team1_strength <= team2_strength:
            team1.append(player)
            team1_strength += player_weight
        else:
            team2.append(player)
            team2_strength += player_weight
    
    return team1, team2

async def toss_teams(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Toss between Team A and Team B"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can perform toss!", show_alert=True)
        return
    
    chat_id = update.effective_chat.id
    
    if chat_id not in context.bot_data or 'team1' not in context.bot_data[chat_id]:
        msg = "❌ Please create teams first!"
        await update.callback_query.message.reply_text(msg, parse_mode="Markdown")
        return
    
    team1 = context.bot_data[chat_id]['team1']
    team2 = context.bot_data[chat_id]['team2']
    team1_captain = context.bot_data[chat_id].get('team1_captain', team1[0])
    team2_captain = context.bot_data[chat_id].get('team2_captain', team2[0])
    team1_name = context.bot_data[chat_id].get('team1_name', 'Team A')
    team2_name = context.bot_data[chat_id].get('team2_name', 'Team B')
    
    winner = random.choice([team1_name, team2_name])
    winner_team = team1 if winner == team1_name else team2
    winner_captain = team1_captain if winner == team1_name else team2_captain
    
    msg = (
        "🪙 **Flipping the coin...**\n\n"
        f"🎉 **{winner} Wins the Toss!**\n\n"
        f"👑 **Captain:** {winner_captain}\n"
        f"**{winner} Players:** {', '.join(winner_team)}"
    )
    
    keyboard = [
        [InlineKeyboardButton("🔄 Toss Again", callback_data='toss_teams')],
        [InlineKeyboardButton("🔀 Reshuffle Teams", callback_data='make_teams')],
        [InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    
    # Broadcast toss result to all players who marked attendance
    team1_list = "\n".join([f"• {p} {'👑' if p == team1_captain else ''}" for p in team1])
    team2_list = "\n".join([f"• {p} {'👑' if p == team2_captain else ''}" for p in team2])
    
    broadcast_msg = (
        "🪙 **Toss Result!**\n\n"
        f"🎉 **{winner} Wins the Toss!**\n"
        f"👑 **Captain:** {winner_captain}\n\n"
        f"🔴 **{team1_name}:**\n{team1_list}\n\n"
        f"🔵 **{team2_name}:**\n{team2_list}\n\n"
        "Get ready to play! ⚽"
    )
    await broadcast_to_players(context, chat_id, broadcast_msg)

async def toss_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show toss options"""
    chat_id = update.effective_chat.id
    
    keyboard = []
    
    # Check if teams exist
    if chat_id in context.bot_data and 'team1' in context.bot_data[chat_id]:
        keyboard.append([InlineKeyboardButton("🪙 Toss Between Current Teams", callback_data='toss_teams')])
    
    keyboard.append([InlineKeyboardButton("👥 Select Players & Make Teams First", callback_data='select_players')])
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = "🪙 **Toss Options**\n\nChoose an option:"
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def add_player_prompt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Prompt to add a new player"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can add players!", show_alert=True)
        return
    
    player_list = "\n".join([f"{i+1}. {name} ({weight})" for i, (name, weight) in enumerate(PLAYERS.items())])
    msg = (
        "➕ **Add New Player**\n\n"
        "Please send the player name in the chat.\n"
        "For example: `John Smith`\n\n"
        "**Current Players:**\n" + player_list
    )
    
    keyboard = [[InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def remove_player_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show menu to remove players"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can remove players!", show_alert=True)
        return
    
    if len(PLAYERS) == 0:
        msg = "❌ No players in the list!"
        keyboard = [[InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
        return
    
    keyboard = []
    player_names = list(PLAYERS.keys())
    # Create 2-column layout for players with delete buttons
    for i in range(0, len(player_names), 2):
        row = []
        for j in range(2):
            if i + j < len(player_names):
                player = player_names[i + j]
                row.append(InlineKeyboardButton(f"🗑️ {player}", callback_data=f'remove_{player}'))
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = (
        "🗑️ **Remove Player**\n\n"
        f"**Total Players:** {len(PLAYERS)}\n\n"
        "Tap on a player to remove them from the list:"
    )
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def remove_player(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str):
    """Remove a player from the list"""
    if player in PLAYERS:
        del PLAYERS[player]
        save_players(PLAYERS)  # Save to JSON file
        
        # Also remove from any selected players
        for chat_id in selected_players:
            if player in selected_players[chat_id]:
                selected_players[chat_id].remove(player)
        
        await update.callback_query.answer(f"✅ {player} removed!")
        # Refresh the remove player menu
        await remove_player_menu(update, context)
    else:
        await update.callback_query.answer("❌ Player not found!")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages as new player additions"""
    new_player = update.message.text.strip()
    
    # Ignore commands
    if new_player.startswith('/'):
        return
    
    if new_player in PLAYERS:
        await update.message.reply_text(f"❌ **{new_player}** is already in the player list!", parse_mode="Markdown")
        return
    
    PLAYERS[new_player] = 5  # Default weight
    save_players(PLAYERS)  # Save to JSON file
    player_list = "\n".join([f"{i+1}. {name} ({weight})" for i, (name, weight) in enumerate(PLAYERS.items())])
    msg = f"✅ **{new_player}** has been added with default strength 5!\n\n**Updated Player List:**\n{player_list}"
    
    keyboard = [
        [InlineKeyboardButton("👥 Select Players", callback_data='select_players')],
        [InlineKeyboardButton("⚖️ Set Weight", callback_data='weight_menu')],
        [InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def weight_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show weight management menu"""
    user_id = update.effective_user.id
    
    if not is_admin_or_moderator(user_id):
        await update.callback_query.answer("❌ Only admins/moderators can manage player weights!", show_alert=True)
        return
    
    keyboard = []
    
    player_names = list(PLAYERS.keys())
    # Show players with their current weights
    for i in range(0, len(player_names), 2):
        row = []
        for j in range(2):
            if i + j < len(player_names):
                player = player_names[i + j]
                weight = PLAYERS[player]
                row.append(InlineKeyboardButton(f"{player} ({weight})", callback_data=f'weight_{player}'))
        keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = (
        "⚖️ **Set Player Weights**\n\n"
        "Current player strengths (1-10):\n"
        "Tap a player to change their weight.\n\n"
        "**Weight Guide:**\n"
        "• 1-3: Beginner\n"
        "• 4-6: Average\n"
        "• 7-9: Strong\n"
        "• 10: Expert"
    )
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def set_weight(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str):
    """Show weight selection for a player"""
    keyboard = []
    
    # Create weight selection buttons (1-10)
    row = []
    for i in range(1, 11):
        row.append(InlineKeyboardButton(str(i), callback_data=f'setw_{player}_{i}'))
        if i % 5 == 0:
            keyboard.append(row)
            row = []
    
    keyboard.append([InlineKeyboardButton("🔙 Back to Weight Menu", callback_data='weight_menu')])
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    current_weight = PLAYERS.get(player, 5)
    msg = (
        f"⚖️ **Set Weight for {player}**\n\n"
        f"Current strength: **{current_weight}**\n\n"
        "Select new strength (1-10):"
    )
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def update_weight(update: Update, context: ContextTypes.DEFAULT_TYPE, player: str, weight: int):
    """Update player weight"""
    PLAYERS[player] = weight
    save_players(PLAYERS)  # Save to JSON file
    await update.callback_query.answer(f"✅ {player} strength set to {weight}!")
    await weight_menu(update, context)

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles button clicks"""
    query = update.callback_query
    await query.answer()
    chat_id = update.effective_chat.id
    
    if query.data == 'back_to_menu':
        await start(update, context)
    elif query.data == 'admin_mark_attendance':
        await admin_mark_attendance(update, context)
    elif query.data.startswith('admin_attend_'):
        player = query.data.replace('admin_attend_', '')
        await admin_toggle_attendance(update, context, player)
    elif query.data == 'mark_attendance':
        await mark_attendance(update, context)
    elif query.data == 'view_attendance':
        await view_attendance(update, context)
    elif query.data == 'manage_admins':
        await manage_admins(update, context)
    elif query.data == 'manage_moderators':
        await manage_moderators(update, context)
    elif query.data == 'manage_users':
        await manage_users(update, context)
    elif query.data.startswith('remove_user_'):
        # Format: remove_user_PLAYER_NAME
        player_name = query.data.replace('remove_user_', '')
        await remove_user_by_click(update, context, player_name)
    elif query.data == 'sync_users_btn':
        await sync_users_btn_handler(update, context)
    elif query.data.startswith('toggle_admin_'):
        # Format: toggle_admin_USER_ID_NAME
        parts = query.data.replace('toggle_admin_', '').split('_', 1)
        user_id_str = parts[0]
        user_name = parts[1] if len(parts) > 1 else "User"
        await toggle_admin_role(update, context, user_id_str, user_name)
    elif query.data.startswith('toggle_mod_'):
        # Format: toggle_mod_USER_ID_NAME
        parts = query.data.replace('toggle_mod_', '').split('_', 1)
        user_id_str = parts[0]
        user_name = parts[1] if len(parts) > 1 else "User"
        await toggle_moderator_role(update, context, user_id_str, user_name)
    elif query.data == 'ignore':
        # Ignore clicks on header or disabled buttons
        await query.answer()
        return
    elif query.data == 'clear_attendance':
        await clear_attendance(update, context)
    elif query.data.startswith('player_attend_'):
        player = query.data.replace('player_attend_', '')
        await player_toggle_attendance(update, context, player)
    elif query.data.startswith('attend_'):
        player = query.data.replace('attend_', '')
        await toggle_attendance(update, context, player)
    elif query.data == 'toss_msg':
        await query.message.reply_text("Type `/toss Team1 Team2` to flip a coin!")
    elif query.data == 'div_msg':
        await query.message.reply_text("Type `/divide Name1 Name2 Name3...` to split teams!")
    elif query.data == 'select_players':
        await select_players(update, context)
    elif query.data == 'toss_menu':
        await toss_menu(update, context)
    elif query.data == 'toss_teams':
        await toss_teams(update, context)
    elif query.data == 'add_player_prompt':
        await add_player_prompt(update, context)
    elif query.data == 'weight_menu':
        await weight_menu(update, context)
    elif query.data.startswith('weight_'):
        player = query.data.replace('weight_', '')
        await set_weight(update, context, player)
    elif query.data.startswith('setw_'):
        parts = query.data.replace('setw_', '').rsplit('_', 1)
        player = parts[0]
        weight = int(parts[1])
        await update_weight(update, context, player, weight)
    elif query.data.startswith('toggle_'):
        player = query.data.replace('toggle_', '')
        if chat_id not in selected_players:
            selected_players[chat_id] = []
        
        if player in selected_players[chat_id]:
            selected_players[chat_id].remove(player)
        else:
            selected_players[chat_id].append(player)
        
        await select_players(update, context)
    elif query.data == 'make_teams':
        await make_teams_from_selected(update, context)
    elif query.data == 'select_all_attended':
        # Select all players who marked attendance
        selected_players[chat_id] = get_player_list()
        await select_players(update, context)
    elif query.data == 'clear_selection':
        selected_players[chat_id] = []
        await select_players(update, context)

async def manage_moderators(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manage moderator users - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.callback_query.answer("❌ Only admins can manage moderators!", show_alert=True)
        return
    
    # Show current moderators
    moderator_list = "\n".join([f"• User ID: {mod_id}" for mod_id in MODERATORS]) if MODERATORS else "No moderators yet"
    
    # Create buttons from users.json
    keyboard = []
    
    if USERS:
        # Create user buttons in 2-column layout
        user_items = list(USERS.items())
        for i in range(0, len(user_items), 2):
            row = []
            for j in range(2):
                if i + j < len(user_items):
                    name, uid = user_items[i + j]
                    # Skip if user is admin
                    if uid in ADMINS:
                        icon = "🔐"
                        row.append(InlineKeyboardButton(
                            f"{icon} {name} (Admin)", 
                            callback_data='ignore'
                        ))
                    else:
                        is_mod = uid in MODERATORS
                        icon = "👮" if is_mod else "👤"
                        row.append(InlineKeyboardButton(
                            f"{icon} {name}", 
                            callback_data=f'toggle_mod_{uid}_{name}'
                        ))
            keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = (
        "👮 **Moderator Management**\n\n"
        f"**Current Moderators:**\n{moderator_list}\n\n"
        f"**Your User ID:** {user_id}\n\n"
        "👮 = Moderator | 👤 = Regular User | 🔐 = Admin\n\n"
        "Click on a user below to add/remove moderator role:\n"
        "⚠️ Admins cannot be moderators"
    )
    
    await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def add_moderator(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add a new moderator - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can add moderators!")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/addmoderator USER_ID`", parse_mode="Markdown")
        return
    
    try:
        new_mod_id = int(context.args[0])
        
        # Check if already a moderator
        if new_mod_id in MODERATORS:
            await update.message.reply_text(f"❌ User ID {new_mod_id} is already a moderator!")
            return
        
        # Check if they're an admin
        if new_mod_id in ADMINS:
            await update.message.reply_text(f"❌ User ID {new_mod_id} is an admin! Admins don't need moderator role.")
            return
        
        # Check if user exists in users.json
        if new_mod_id not in USERS:
            await update.message.reply_text(f"⚠️ User ID {new_mod_id} hasn't marked attendance yet, but adding anyway...")
        
        MODERATORS.append(new_mod_id)
        save_moderators(MODERATORS)
        
        await update.message.reply_text(f"✅ User ID {new_mod_id} has been added as moderator! 👮")
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID! Please provide a numeric user ID.")

async def remove_moderator(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove a moderator - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can remove moderators!")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/removemoderator USER_ID`", parse_mode="Markdown")
        return
    
    try:
        mod_id = int(context.args[0])
        if mod_id not in MODERATORS:
            await update.message.reply_text(f"❌ User ID {mod_id} is not a moderator!")
            return
        
        MODERATORS.remove(mod_id)
        save_moderators(MODERATORS)
        await update.message.reply_text(f"✅ User ID {mod_id} has been removed from moderators!")
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID! Please provide a numeric user ID.")

async def toggle_admin_role(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id_str: str, user_name: str):
    """Toggle admin role for a user"""
    admin_user_id = update.effective_user.id
    
    if not is_admin(admin_user_id):
        await update.callback_query.answer("❌ Only admins can manage admin roles!", show_alert=True)
        return
    
    try:
        target_user_id = int(user_id_str)
        
        if target_user_id in ADMINS:
            # Remove admin
            
            # Prevent self-removal
            if target_user_id == admin_user_id:
                await update.callback_query.answer("❌ You cannot remove yourself from admin!", show_alert=True)
                return
            
            if len(ADMINS) == 1:
                await update.callback_query.answer("❌ Cannot remove the last admin!", show_alert=True)
                return
            
            ADMINS.remove(target_user_id)
            save_admins(ADMINS)
            await update.callback_query.answer(f"✅ Removed admin role from {user_name}")
        else:
            # Add admin
            ADMINS.append(target_user_id)
            save_admins(ADMINS)
            
            # Remove from moderators if present
            if target_user_id in MODERATORS:
                MODERATORS.remove(target_user_id)
                save_moderators(MODERATORS)
            
            await update.callback_query.answer(f"✅ Added admin role to {user_name}")
        
        # Refresh the admin management page
        await manage_admins(update, context)
    except ValueError:
        await update.callback_query.answer("❌ Invalid user ID!", show_alert=True)

async def toggle_moderator_role(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id_str: str, user_name: str):
    """Toggle moderator role for a user"""
    admin_user_id = update.effective_user.id
    
    if not is_admin(admin_user_id):
        await update.callback_query.answer("❌ Only admins can manage moderator roles!", show_alert=True)
        return
    
    try:
        target_user_id = int(user_id_str)
        
        # Don't allow admins to be moderators
        if target_user_id in ADMINS:
            await update.callback_query.answer("❌ Admins cannot be moderators!", show_alert=True)
            return
        
        if target_user_id in MODERATORS:
            # Remove moderator
            MODERATORS.remove(target_user_id)
            save_moderators(MODERATORS)
            await update.callback_query.answer(f"✅ Removed moderator role from {user_name}")
        else:
            # Add moderator
            MODERATORS.append(target_user_id)
            save_moderators(MODERATORS)
            await update.callback_query.answer(f"✅ Added moderator role to {user_name}")
        
        # Refresh the moderator management page
        await manage_moderators(update, context)
    except ValueError:
        await update.callback_query.answer("❌ Invalid user ID!", show_alert=True)

async def manage_users(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manage users.json - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.callback_query.answer("❌ Only admins can manage users!", show_alert=True)
        return
    
    # Create buttons from users.json
    keyboard = []
    
    if USERS:
        # Create user buttons in 2-column layout
        user_items = list(USERS.items())
        for i in range(0, len(user_items), 2):
            row = []
            for j in range(2):
                if i + j < len(user_items):
                    name, uid = user_items[i + j]
                    # Check if user is admin or moderator
                    if uid in ADMINS:
                        icon = "🔐"
                        status = " (Admin)"
                    elif uid in MODERATORS:
                        icon = "👮"
                        status = " (Mod)"
                    else:
                        icon = "👤"
                        status = ""
                    
                    row.append(InlineKeyboardButton(
                        f"{icon} {name}{status}", 
                        callback_data=f'remove_user_{name}'
                    ))
            keyboard.append(row)
    
    keyboard.append([InlineKeyboardButton("🔄 Sync from Attendance", callback_data='sync_users_btn')])
    keyboard.append([InlineKeyboardButton("🏠 Back to Menu", callback_data='back_to_menu')])
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    msg = (
        "👥 **User Management**\n\n"
        f"**Total Users:** {len(USERS)}\n\n"
        "🔐 = Admin | 👮 = Moderator | 👤 = Regular User\n\n"
        "Click on a user to remove them from database:\n"
        "⚠️ Users are auto-added when marking attendance"
    )
    
    if update.callback_query:
        await update.callback_query.message.edit_text(msg, reply_markup=reply_markup, parse_mode="Markdown")
    else:
        await update.message.reply_text(msg, reply_markup=reply_markup, parse_mode="Markdown")

async def remove_user_from_db(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove a user from everywhere (users.json, attendance.json, admins, moderators) - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can remove users!")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/removeuser PLAYER_NAME`\nExample: `/removeuser Rakib`", parse_mode="Markdown")
        return
    
    player_name = " ".join(context.args)
    
    if player_name not in USERS:
        await update.message.reply_text(f"❌ User '{player_name}' not found in users.json!")
        return
    
    # Get the user's ID before removing
    removed_user_id = USERS[player_name]
    
    # Prevent self-removal completely (admin cannot remove themselves)
    if removed_user_id == user_id:
        await update.message.reply_text("❌ You cannot remove yourself!")
        return
    
    # Remove from users.json
    del USERS[player_name]
    save_users(USERS)
    
    # Remove from attendance.json if present
    removed_from = ["users.json"]
    if player_name in ATTENDANCE:
        del ATTENDANCE[player_name]
        save_attendance(ATTENDANCE)
        removed_from.append("attendance.json")
    
    # Remove from admins if present
    if removed_user_id in ADMINS:
        ADMINS.remove(removed_user_id)
        save_admins(ADMINS)
        removed_from.append("admins list")
    
    # Remove from moderators if present
    if removed_user_id in MODERATORS:
        MODERATORS.remove(removed_user_id)
        save_moderators(MODERATORS)
        removed_from.append("moderators list")
    
    # Remove from players.json if present
    if player_name in PLAYERS:
        del PLAYERS[player_name]
        save_players(PLAYERS)
        removed_from.append("players list")
    
    removed_from_str = ", ".join(removed_from)
    await update.message.reply_text(f"✅ User '{player_name}' has been removed from: {removed_from_str}!")

async def sync_users_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manually sync users.json from attendance.json - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.message.reply_text("❌ Only admins can sync users!")
        return
    
    before_count = len(USERS)
    sync_users_from_attendance()
    after_count = len(USERS)
    new_users = after_count - before_count
    
    if new_users > 0:
        await update.message.reply_text(f"✅ Synced! Added {new_users} new user(s) from attendance.json.\nTotal users: {after_count}")
    else:
        await update.message.reply_text(f"✅ Already synced! No new users to add.\nTotal users: {after_count}")

async def remove_user_by_click(update: Update, context: ContextTypes.DEFAULT_TYPE, player_name: str):
    """Remove a user from everywhere (users.json, attendance.json, admins, moderators, players.json) - Admin only"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.callback_query.answer("❌ Only admins can remove users!", show_alert=True)
        return
    
    if player_name not in USERS:
        await update.callback_query.answer(f"❌ User '{player_name}' not found!", show_alert=True)
        return
    
    # Get the user's ID before removing
    removed_user_id = USERS[player_name]
    
    # Prevent self-removal completely (admin cannot remove themselves)
    if removed_user_id == user_id:
        await update.callback_query.answer("❌ You cannot remove yourself!", show_alert=True)
        return
    
    # Remove from users.json
    del USERS[player_name]
    save_users(USERS)
    
    # Remove from attendance.json if present
    if player_name in ATTENDANCE:
        del ATTENDANCE[player_name]
        save_attendance(ATTENDANCE)
    
    # Remove from admins if present
    if removed_user_id in ADMINS:
        ADMINS.remove(removed_user_id)
        save_admins(ADMINS)
    
    # Remove from moderators if present
    if removed_user_id in MODERATORS:
        MODERATORS.remove(removed_user_id)
        save_moderators(MODERATORS)
    
    # Remove from players.json if present
    if player_name in PLAYERS:
        del PLAYERS[player_name]
        save_players(PLAYERS)
    
    await update.callback_query.answer(f"✅ Removed '{player_name}' from everywhere!")
    
    # Refresh the user management page
    await manage_users(update, context)

async def sync_users_btn_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Sync users from attendance - button handler"""
    user_id = update.effective_user.id
    
    if not is_admin(user_id):
        await update.callback_query.answer("❌ Only admins can sync users!", show_alert=True)
        return
    
    before_count = len(USERS)
    sync_users_from_attendance()
    after_count = len(USERS)
    new_users = after_count - before_count
    
    if new_users > 0:
        await update.callback_query.answer(f"✅ Added {new_users} new user(s)! Total: {after_count}")
    else:
        await update.callback_query.answer(f"✅ Already synced! Total: {after_count}")
    
    # Refresh the user management page
    await manage_users(update, context)

if __name__ == "__main__":
    print("✅ Bot is starting...")
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("toss", toss))
    app.add_handler(CommandHandler("divide", divide))
    app.add_handler(CommandHandler("selectplayers", select_players))
    app.add_handler(CommandHandler("addplayer", add_player))
    app.add_handler(CommandHandler("maketeams", make_teams_from_selected))
    app.add_handler(CommandHandler("addadmin", add_admin))
    app.add_handler(CommandHandler("removeadmin", remove_admin))
    app.add_handler(CommandHandler("addmoderator", add_moderator))
    app.add_handler(CommandHandler("removemoderator", remove_moderator))
    app.add_handler(CommandHandler("manageusers", manage_users))
    app.add_handler(CommandHandler("removeuser", remove_user_from_db))
    app.add_handler(CommandHandler("syncusers", sync_users_command))
    app.add_handler(CallbackQueryHandler(button_click))
    # Handle any text message for adding players
    from telegram.ext import MessageHandler, filters
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    
    print("✅ Bot is running!")
    print("⚠️  To set up the first admin, send /addadmin YOUR_USER_ID")
    print("    To find your user ID, send any message to the bot and check logs")
    app.run_polling()