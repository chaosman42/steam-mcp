# Steam MCP Server

[English](#english) | [中文](#中文)

---

## English

A comprehensive [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server for the Steam Web API. Provides **15 tools** for AI assistants to interact with Steam, covering game library, achievements, Workshop mod search, friend list, wishlist, game news, and more.

### Why This Exists

Existing Steam MCP packages only cover basic game library queries. This server provides full coverage of the Steam Web API's most useful endpoints, all accessible as MCP tools.

### Features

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

### Prerequisites

- Python 3.10+
- MCP SDK: `pip install mcp`
- Steam Web API Key (free): [steamcommunity.com/dev/apikey](https://steamcommunity.com/dev/apikey)
- Your Steam ID (17-digit number, find it at [steamid.io](https://steamid.io/))

### Installation

#### Claude Code

```bash
git clone https://github.com/chaosman42/steam-mcp.git
pip install mcp
```

Add to `~/.claude/settings.json`:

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

#### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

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

#### Cursor / Windsurf / Other MCP Clients

Follow your client's MCP configuration docs and point to `server.py` with the environment variables above.

### Configuration

| Environment Variable | Required | Description |
|---------------------|----------|-------------|
| `STEAM_API_KEY` | Yes | Your Steam Web API key |
| `STEAM_ID` | No | Default Steam ID (17-digit). If not set, provide `steam_id` in each tool call. |

### Usage Examples

Once configured, you can ask your AI assistant:

- "Show me my Steam game library sorted by playtime"
- "What are my achievements in RimWorld?"
- "Search the RimWorld Workshop for AI mods that support version 1.6"
- "How many people are playing Battlefield right now?"
- "What's the latest news for Hearts of Iron IV?"
- "Show me my friend list and who's online"

### Workshop Search

The `search_workshop` tool supports:

- Search by keywords: `search_text: "AI mod"`
- Filter by tags: `tags: ["Mod", "1.6"]`
- Sort by: `trend`, `recent`, `subscriptions`, `favorites`, `last_updated`
- Pagination with `page` and `count`
- Works with any Steam game's Workshop

#### Common App IDs

| Game | App ID |
|------|--------|
| RimWorld | 294100 |
| Cities: Skylines | 255710 |
| Stellaris | 281990 |
| Hearts of Iron IV | 394360 |
| Crusader Kings III | 1158310 |
| Factorio | 427520 |
| Stardew Valley | 413150 |

---

## 中文

一个功能全面的 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) Steam Web API 服务器。为 AI 助手提供 **15 个工具**，覆盖游戏库、成就系统、创意工坊搜索、好友列表、愿望单、游戏新闻等功能。

### 为什么做这个

现有的 Steam MCP 工具只覆盖了基础的游戏库查询功能。这个服务器完整覆盖了 Steam Web API 中最实用的接口，全部封装为 MCP 工具，可以直接被 AI 助手调用。

### 功能列表

| 工具 | 功能说明 |
|------|---------|
| `get_owned_games` | 查看游戏库和游戏时长，按时长排序 |
| `get_recently_played` | 最近两周玩过的游戏 |
| `get_player_profile` | 个人资料、在线状态、正在玩的游戏 |
| `get_steam_level` | Steam 等级 |
| `get_friend_list` | 好友列表，含在线状态和正在玩的游戏 |
| `get_achievements` | 查看某款游戏的成就完成情况 |
| `get_game_stats` | 游戏详细统计数据（击杀数、死亡数等） |
| `get_current_players` | 查看某款游戏当前在线人数 |
| `get_game_news` | 获取某款游戏的最新公告和更新日志 |
| `search_workshop` | 搜索创意工坊 Mod，支持标签和关键词过滤 |
| `get_workshop_item_details` | 获取创意工坊物品的详细信息 |
| `get_wishlist` | 查看愿望单 |
| `get_badges` | 查看徽章、经验值和等级进度 |
| `get_global_achievement_stats` | 全球玩家成就完成率统计 |
| `resolve_vanity_url` | 通过自定义个人主页 URL 查找 Steam ID |

### 环境要求

- Python 3.10+
- MCP SDK：`pip install mcp`
- Steam Web API Key（免费申请）：[steamcommunity.com/dev/apikey](https://steamcommunity.com/dev/apikey)
- 你的 Steam ID（17位数字，可在 [steamid.io](https://steamid.io/) 查询）

### 安装方法

#### Claude Code

```bash
git clone https://github.com/chaosman42/steam-mcp.git
pip install mcp
```

在 `~/.claude/settings.json` 中添加：

```json
{
  "mcpServers": {
    "steam": {
      "command": "python3",
      "args": ["/你的路径/steam-mcp/server.py"],
      "env": {
        "STEAM_API_KEY": "你的Steam API Key",
        "STEAM_ID": "你的Steam ID"
      }
    }
  }
}
```

#### Claude Desktop

在 `~/Library/Application Support/Claude/claude_desktop_config.json`（macOS）或 `%APPDATA%\Claude\claude_desktop_config.json`（Windows）中添加同样的配置。

#### Cursor / Windsurf 等其他 MCP 客户端

参照对应客户端的 MCP 配置文档，指向 `server.py` 并设置上述环境变量即可。

### 配置说明

| 环境变量 | 是否必填 | 说明 |
|---------|---------|------|
| `STEAM_API_KEY` | 必填 | 你的 Steam Web API Key |
| `STEAM_ID` | 选填 | 默认的 Steam ID（17位数字）。不设置的话需要在每次调用时手动传入。 |

### 使用示例

配置完成后，你可以直接对 AI 助手说：

- "帮我看看 Steam 游戏库，按游戏时长排序"
- "查看我在 RimWorld 里的成就完成情况"
- "搜索 RimWorld 创意工坊里支持 1.6 版本的 AI Mod"
- "现在有多少人在玩战地？"
- "钢铁雄心4最近有什么更新？"
- "看看我的好友列表，谁在线"
- "我的 Steam 愿望单里有什么"

### 创意工坊搜索

`search_workshop` 工具功能强大，支持：

- 关键词搜索：`search_text: "AI mod"`
- 标签过滤：`tags: ["Mod", "1.6"]`
- 多种排序方式：`trend`（趋势）、`recent`（最新）、`subscriptions`（订阅量）、`favorites`（收藏量）、`last_updated`（最近更新）
- 分页浏览：通过 `page` 和 `count` 参数
- 支持任何 Steam 游戏的创意工坊

#### 常见游戏 App ID

| 游戏 | App ID |
|------|--------|
| RimWorld 环世界 | 294100 |
| Cities: Skylines 城市天际线 | 255710 |
| Stellaris 群星 | 281990 |
| Hearts of Iron IV 钢铁雄心4 | 394360 |
| Crusader Kings III 十字军之王3 | 1158310 |
| Factorio 异星工厂 | 427520 |
| Stardew Valley 星露谷物语 | 413150 |

---

## License

MIT License. See [LICENSE](LICENSE) for details.

## Contributing

Issues and pull requests are welcome.

欢迎提交 Issue 和 Pull Request。
