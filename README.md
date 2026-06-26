# Discord Bot

A simple Discord bot written in Python that listens for messages and responds with embeds.

## Features

- **Message Listener**: Responds to messages starting with "hello"
- **Ping Command**: Use `!ping` to check bot latency
- **Info Command**: Use `!info` to see server information
- **Discord Embeds**: Responses are formatted as nice-looking Discord embeds

## Setup

### 1. Prerequisites
- Python 3.8 or higher
- A Discord server where you can test the bot

### 2. Create a Discord Application

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" tab and click "Add Bot"
4. Under the "TOKEN" section, click "Copy" to copy your bot token
5. Paste the token in a `.env` file (see step 4)

### 3. Configure Bot Permissions

1. In the Developer Portal, go to OAuth2 → URL Generator
2. Select these scopes: `bot`
3. Select these permissions:
   - Read Messages/View Channels
   - Send Messages
   - Embed Links
   - Read Message History
4. Copy the generated URL and open it in your browser to invite the bot to your server

### 4. Environment Setup

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and replace `your_bot_token_here` with your actual bot token:
   ```
   DISCORD_TOKEN=your_actual_token_here
   ```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Bot

```bash
python main.py
```

You should see output like:
```
DiscordBot#1234 has connected to Discord!
------
```

## Docker Setup

### Option A: Using Docker Compose (Recommended)

**Prerequisites**: Docker and Docker Compose installed

1. Make sure your `.env` file is set up with your bot token
2. Run the bot in a container:
   ```bash
   docker-compose up -d
   ```

3. View logs:
   ```bash
   docker-compose logs -f discord-bot
   ```

4. Stop the bot:
   ```bash
   docker-compose down
   ```

### Option B: Using Docker Directly

1. Build the image:
   ```bash
   docker build -t discord-bot .
   ```

2. Run the container:
   ```bash
   docker run -d --name discord-bot --env-file .env discord-bot
   ```

3. View logs:
   ```bash
   docker logs -f discord-bot
   ```

4. Stop the container:
   ```bash
   docker stop discord-bot
   docker rm discord-bot
   ```

## Usage

In your Discord server:

- **Say "hello"**: The bot responds with an embed
- **`!ping`**: Check the bot's latency
- **`!info`**: Get information about your server
- **`!recentmatch <account_id>`**: Fetch the player's most recent match from OpenDota

## Bot Features Explained

### Embed Example
The bot sends Discord embeds with:
- Titles and descriptions
- Fields with values
- Color coding
- Footer text with user info
- Mentions and channel references

### Message Handling
- Only responds to messages from other users (not itself)
- Listens for the "hello" trigger
- Processes commands with the `!` prefix

## Troubleshooting

**"DISCORD_TOKEN not found"**: Make sure you've created a `.env` file with your token.

**Bot doesn't respond**: Verify the bot has permissions in the channel and that it's in the correct server.

**Import error**: Run `pip install -r requirements.txt` again.

## Next Steps

Try modifying the bot to:
- Add more commands
- Create different embed styles
- Add reaction handlers
- Connect to a database
- Add role management
