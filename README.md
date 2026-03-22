# Steam MCP Server

A comprehensive [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server for the Steam Web API. Provides **15 tools** for AI assistants to interact with Steam, covering game library, achievements, Workshop mod search, friend list, wishlist, game news, and more.

## Why This Exists

Existing Steam MCP packages only cover basic game library queries. This server provides full coverage of the Steam Web API's most useful endpoints, all accessible as MCP tools.

## Features

| Tool | Description |
|------|-------------|
| `get_owned_games` | View game library with playtime, sorted by hours played |
| `get_recently_played` | Games played in the last 2 weeks |
| `get_player_profile` | Profile info, online status, current game |
| `get_steam_level` | Steam level |
| `get_friend_list` | Friend list with online status and current games |
| `get_achievements` | Achievement progress for any game |
| `get_game_stats` | Detailed gameplay statistics (kills, deaths, etc.) |
| `get_current_players` | Current online player count for any game |
| `get_game_news` | Latest news and patch notes for any game |
| `search_workshop` | Search Steam Workshop mods with tag/keyword filters |
| `get_workshop_item_details` | Detailed info for specific Workshop items |
| `get_wishlist` | View wishlist |
| `get_badges` | Badges, XP, and level progress |
| `get_global_achievement_stats` | Global achievement completion percentages |
| `resolve_vanity_url` | Convert custom profile URL to Steam ID |

## Prerequisites

- Python 3.10+
- MCP SDK: `pip install mcp`
- Steam Web API Key (free): [steamcommunity.com/dev/apikey](https://steamcommunity.com/dev/apikey)
- Your Steam ID (17-digit number, find it at [steamid.io](https://steamid.io/))

## Installation

### Option 1: Claude Code

```bash
# Clone the repo
git clone https://github.com/chaosman42/steam-mcp.git
cd steam-mcp

# Install dependency
pip install mcp
```

Add to your Claude Code settings (`~/.claude/settings.json`):

```json
{
  "mcpServers": {
    "steam": {
      "command": "python3",
      "args": ["/path/to/steam-mcp/server.py"],
      "env": {
        "STEAM_API_KEY": "YOUR_STEAM_API_KEY",
        "STEAM_ID": "YOUR_STEAM_ID"
      }
    }
  }
}
```

### Option 2: Claude Desktop

Add to your Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json` on macOS):

```json
{
  "mcpServers": {
    "steam": {
      "command": "python3",
      "args": ["/path/to/steam-mcp/server.py"],
      "env": {
        "STEAM_API_KEY": "YOUR_STEAM_API_KEY",
        "STEAM_ID": "YOUR_STEAM_ID"
      }
    }
  }
}
```

### Option 3: Cursor / Windsurf / Other MCP Clients

Follow your client's MCP configuration docs and point to `server.py` with the environment variables above.

## Configuration

| Environment Variable | Required | Description |
|---------------------|----------|-------------|
| `STEAM_API_KEY` | Yes | Your Steam Web API key |
| `STEAM_ID` | No | Default Steam ID for queries (17-digit number). If not set, you must provide `steam_id` in each tool call. |

## Usage Examples

Once configured, you can ask your AI assistant:

- "Show me my Steam game library sorted by playtime"
- "What are my achievements in RimWorld?"
- "Search the RimWorld Workshop for AI mods that support version 1.6"
- "How many people are playing Battlefield right now?"
- "What's the latest news for Hearts of Iron IV?"
- "Show me my friend list and who's online"
- "What's on my Steam wishlist?"

## Workshop Search

The `search_workshop` tool is particularly powerful. You can:

- Search by keywords: `search_text: "AI mod"`
- Filter by tags: `tags: ["Mod", "1.6"]`
- Sort by: `trend`, `recent`, `subscriptions`, `favorites`, `last_updated`
- Paginate through results with `page` and `count`
- Works with any Steam game's Workshop (RimWorld, Cities Skylines, etc.)

### Common App IDs

| Game | App ID |
|------|--------|
| RimWorld | 294100 |
| Cities: Skylines | 255710 |
| Stellaris | 281990 |
| Hearts of Iron IV | 394360 |
| Crusader Kings III | 1158310 |
| Factorio | 427520 |
| Stardew Valley | 413150 |

## License

MIT License. See [LICENSE](LICENSE) for details.

## Contributing

Issues and pull requests are welcome.
