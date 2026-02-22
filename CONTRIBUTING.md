# 🤝 Contributing to Toss Bot

Thank you for your interest in contributing to Toss Bot! We appreciate your help in making this project better.

## Code of Conduct

Please be respectful, inclusive, and professional in all interactions.

## Ways to Contribute

### 🐛 Report Bugs

Found a bug? Create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (Python version, OS, bot token version)
- Screenshots if applicable

**Example:**
```
Title: Teams not balancing correctly with 10 players

Description:
When creating teams with 10 players, the strength difference is 15+ 
instead of expected 2-3 points.

Steps to reproduce:
1. Add 10 players with weights 1-10
2. Click "Select Players & Make Teams"
3. Select all 10 players
4. Click "✔️ Make Teams"

Expected: Team strength within 5 points
Actual: Teams have 15+ point difference
```

### 💡 Suggest Features

Have an idea for improvement? Open an issue with:
- Clear feature description
- Use cases
- How it benefits users
- Any implementation ideas

**Example:**
```
Title: Add match history tracking

Description:
Track which players participated in past matches, 
create statistics like participation rate and win/loss records.

Use Case: Help organize regular matches and track team performance

Benefits: Better understanding of player reliability and consistency
```

### 📝 Improve Documentation

Help us improve README, guides, or code comments:
- Fix typos or unclear sections
- Add examples
- Improve formatting
- Clarify confusing parts

### 🔧 Submit Code Changes

Want to fix a bug or add a feature? Follow these steps:

#### 1. Fork the Repository
```bash
# Click "Fork" on GitHub
# This creates your own copy of the project
```

#### 2. Clone Your Fork
```bash
git clone https://github.com/yourusername/toss-bot.git
cd toss-bot
```

#### 3. Create a Feature Branch
```bash
# Create a new branch for your changes
git checkout -b feature/your-feature-name

# Examples:
# git checkout -b feature/match-history
# git checkout -b fix/team-balancing-issue
# git checkout -b docs/improve-readme
```

#### 4. Make Your Changes

Follow these guidelines:

**Code Style:**
- Follow [PEP 8](https://pep8.org) Python style guide
- Use meaningful variable names
- Write docstrings for functions
- Add comments for complex logic

**Example Function:**
```python
async def calculate_team_strength(team: list) -> int:
    """
    Calculate total strength of a team.
    
    Args:
        team (list): List of player names
        
    Returns:
        int: Total team strength
        
    Example:
        >>> calculate_team_strength(['Rakib', 'Ali'])
        18
    """
    return sum(PLAYERS.get(player, 0) for player in team)
```

**Testing:**
- Test your changes locally
- Verify bot still runs: `python bot.py`
- Test affected features manually
- Check error cases

#### 5. Commit Your Changes
```bash
# Stage files
git add .

# Commit with descriptive message
git commit -m "Add feature: match history tracking"

# Good commit messages:
# - Start with action verb (Add, Fix, Improve, etc.)
# - Be specific about what changed
# - Keep under 50 characters for first line
# - Add detailed explanation after blank line if needed
```

#### 6. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

#### 7. Create a Pull Request

1. Go to original repository on GitHub
2. Click "Pull requests" → "New Pull Request"
3. Select your branch
4. Fill in title and description:

**PR Description Template:**
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation improvement
- [ ] Code refactoring

## Related Issues
Closes #123

## Testing
How did you test this?

## Screenshots
If applicable, add screenshots

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tested locally
```

#### 8. Respond to Review Comments

Maintainers will review your PR and may request changes. 
Be open to feedback and make requested improvements.

## Development Setup

### Prerequisites
- Python 3.8+
- Git

### Local Development
```bash
# Clone repository
git clone https://github.com/yourusername/toss-bot.git
cd toss-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up your bot token
# Edit bot.py and add your test token

# Run the bot
python bot.py
```

## Code Guidelines

### Naming Conventions
```python
# ✅ Good
async def mark_attendance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    player_name = "Rakib"
    is_admin = True
    TEAM_NAMES = ["Thunder", "Lightning"]

# ❌ Bad
async def mark_att(u, c):
    p = "Rakib"
    a = True
    teams = ["Thunder", "Lightning"]
```

### Function Documentation
```python
# ✅ Good
async def add_player_to_attendance(player_name: str, user_id: int) -> None:
    """
    Add a player to attendance with their user ID.
    
    Args:
        player_name: Name of the player to add
        user_id: Telegram user ID of the player
        
    Raises:
        ValueError: If player_name is empty
    """
    if not player_name:
        raise ValueError("Player name cannot be empty")
    ATTENDANCE[player_name] = user_id
    save_attendance(ATTENDANCE)
```

### Error Handling
```python
# ✅ Good
try:
    user_id = int(context.args[0])
except (ValueError, IndexError):
    await update.message.reply_text("❌ Invalid user ID!")
    return

# ❌ Bad
user_id = int(context.args[0])  # Crashes on invalid input
```

## Common Contribution Types

### Bug Fix
```python
# Before (buggy code)
def balance_teams_by_weight(players):
    # Always returns empty teams
    return [], []

# After (fixed)
def balance_teams_by_weight(players):
    sorted_players = sorted(players, key=lambda p: PLAYERS[p], reverse=True)
    team1, team2 = [], []
    # ... proper balancing logic
    return team1, team2
```

### Feature Addition
New features should:
- Solve a real problem
- Fit with existing code
- Include error handling
- Be documented
- Have examples in docstring

### Documentation Improvement
- Fix typos and grammar
- Add missing examples
- Clarify confusing sections
- Add related links
- Keep consistent formatting

## Review Process

### What We Look For
✅ **Code Quality**
- Follows PEP 8 style
- Has meaningful names
- Includes docstrings
- Handles errors properly

✅ **Testing**
- Tested locally
- No breaking changes
- Verified edge cases

✅ **Documentation**
- README updated
- Code commented
- Changes documented

✅ **Communication**
- Clear commit messages
- Good PR description
- Responsive to feedback

### Timeline
- Simple fixes: 1-3 days
- New features: 3-7 days
- Major changes: 1-2 weeks

## Questions?

- Check existing issues
- Read documentation
- Ask in new issue (label: question)
- Check commit history for similar changes

## Recognition

Contributors will be:
- Thanked in release notes
- Mentioned in README.md
- Added to CONTRIBUTORS.md

---

## Development Tips

### Testing Changes

Test different scenarios:
```python
# Test happy path (normal use)
# Test edge cases (0 players, 1 player)
# Test error cases (invalid input)
```

### Debugging

```python
# Add temporary debug output
print(f"DEBUG: teams = {team1}, {team2}")

# Run with verbose logging
logging.basicConfig(level=logging.DEBUG)

# Check bot logs for errors
# Terminal output shows what the bot does
```

### Creating Pull Request

1. **Before submitting:**
   - Run code locally: `python bot.py`
   - Review your changes: `git diff`
   - Check no secrets are exposed
   - Update FEATURES.md if adding features

2. **PR Title Format:**
   - `Fix: Team balancing with odd player count`
   - `Add: Match history feature`
   - `Docs: Update setup instructions`

3. **Be Patient:**
   - Maintainers review in order
   - May ask for changes
   - That's normal and helpful!

## License

By contributing, you agree your changes are licensed under MIT License.

## Examples

### Example: Fix Team Balancing

```bash
# 1. Create branch
git checkout -b fix/team-balancing

# 2. Make changes to bot.py
# ... fix the bug ...

# 3. Test locally
python bot.py
# Verify teams are balanced

# 4. Commit
git add bot.py
git commit -m "Fix: Improve team balancing algorithm for odd player counts"

# 5. Push
git push origin fix/team-balancing

# 6. Create PR on GitHub
```

### Example: Add Documentation

```bash
# 1. Create branch
git checkout -b docs/add-examples

# 2. Update README.md
# ... add examples ...

# 3. Verify changes look good
# Check on GitHub preview

# 4. Commit
git add README.md
git commit -m "Docs: Add usage examples to README"

# 5. Push and create PR
git push origin docs/add-examples
```

---

## Frequently Asked Questions

**Q: Do I need to ask before contributing?**
A: No! Just fork and start. But for major features, open an issue first to discuss.

**Q: What if my PR is rejected?**
A: It's not personal! Feedback helps you learn. You can update and resubmit.

**Q: How long until my PR is merged?**
A: Simple fixes: 1-3 days. Larger changes: up to 2 weeks.

**Q: Can I contribute without coding?**
A: Yes! Documentation, bug reports, and ideas are valuable.

**Q: Will I get paid?**
A: This is a volunteer open-source project, but great for portfolio!

---

Thank you for contributing! Your efforts help make Toss Bot better for everyone! 🙌

---

*Last updated: February 2026*
