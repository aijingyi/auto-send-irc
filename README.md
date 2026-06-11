# Auto Send IRC

Automatically sends scrum meeting status updates to an IRC channel. The bot connects to the IRC server, listens for your nick being mentioned, and replies with your pre-written status message.

## How It Works

1. The bot joins the `#kernel` IRC channel on `ala-irc2.wrs.com:6666`
2. When someone mentions your nick, the bot sends the content of `latest.txt` to the channel

## Setup

1. Update your nick in `myirc.py`:
   ```python
   my_nick = "kliang"
   ```

2. Write your status in `latest.txt`:
   ```
   Working:
           1. Task one
           2. Task two
   Blocker:
           None
   Over
   ```

3. Add crontab tasks to auto start/stop before and after the meeting:
   ```bash
   crontab -e
   30 9 * * 2 sh ~/scrum/runirc start
   20 10 * * 2 sh ~/scrum/runirc stop
   ```

## Usage

```bash
# Start the bot
./runirc start

# Stop the bot
./runirc stop

# Check status
./runirc status
```

## Files

| File | Description |
|------|-------------|
| `myirc.py` | IRC bot script |
| `runirc` | Start/stop wrapper script |
| `latest.txt` | Symlink to current status message file |
