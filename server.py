#!/usr/bin/env python3
"""
Steam MCP Server - Comprehensive Steam Web API access for Claude Code / MCP clients

Provides 15 tools covering game library, achievements, Workshop search,
friend list, wishlist, game news, and more.

Requirements: pip install mcp
Configuration: Set STEAM_API_KEY and STEAM_ID as environment variables.
"""

import os
import json
import asyncio
import urllib.request
import urllib.parse
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# Steam API configuration - set via environment variables
STEAM_API_KEY = os.environ.get("STEAM_API_KEY", "")
STEAM_ID = os.environ.get("STEAM_ID", "")
BASE_URL = "https://api.steampowered.com"

app = Server("steam-mcp")


def _api_get(path: str, params: dict = None) -> dict:
    """Make a GET request to the Steam Web API."""
    if params is None:
        params = {}
    params["key"] = STEAM_API_KEY
    query = urllib.parse.urlencode(params, doseq=True)
    url = f"{BASE_URL}/{path}?{query}"
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


def _api_post(path: str, data: dict = None) -> dict:
    """Make a POST request to the Steam Web API."""
    if data is None:
        data = {}
    url = f"{BASE_URL}/{path}"
    encoded = urllib.parse.urlencode(data, doseq=True).encode()
    req = urllib.request.Request(url, data=encoded, method="POST")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


# ==================== Tool Definitions ====================

@app.list_tools()
async def list_tools() -> list[Tool]:
    """Return all available Steam tools."""
    return [
        Tool(
            name="get_owned_games",
            description="Get the list of games owned by a Steam user, including playtime. Returns game names sorted by playtime.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID (17-digit number). Defaults to configured STEAM_ID if not provided."},
                    "include_free": {"type": "boolean", "description": "Include free-to-play games. Default true.", "default": True},
                },
            },
        ),
        Tool(
            name="get_recently_played",
            description="Get games recently played by a Steam user in the last 2 weeks.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                    "count": {"type": "integer", "description": "Max number of games to return. Default 10.", "default": 10},
                },
            },
        ),
        Tool(
            name="get_player_profile",
            description="Get detailed profile information for a Steam user, including avatar, status, last online time, etc.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
            },
        ),
        Tool(
            name="get_steam_level",
            description="Get the Steam level of a user.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
            },
        ),
        Tool(
            name="get_friend_list",
            description="Get the friend list of a Steam user with online status.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
            },
        ),
        Tool(
            name="get_achievements",
            description="Get achievement progress for a specific game. Shows which achievements are unlocked.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID of the game (e.g. 294100 for RimWorld)."},
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="get_game_stats",
            description="Get detailed gameplay statistics for a specific game (kills, deaths, time played, etc.).",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID of the game."},
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="get_current_players",
            description="Get the current number of online players for a specific game.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID of the game."},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="get_game_news",
            description="Get the latest news and updates for a specific game.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID of the game."},
                    "count": {"type": "integer", "description": "Number of news items to return. Default 5.", "default": 5},
                    "max_length": {"type": "integer", "description": "Max length of each news content. Default 500.", "default": 500},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="search_workshop",
            description="Search the Steam Workshop for mods/items. Can filter by game, tags, and sort by popularity/rating/recent.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID (e.g. 294100 for RimWorld, 255710 for Cities Skylines)."},
                    "search_text": {"type": "string", "description": "Search keywords.", "default": ""},
                    "tags": {"type": "array", "items": {"type": "string"}, "description": "Filter by tags (e.g. ['Mod', '1.6']). Optional."},
                    "sort": {"type": "string", "enum": ["trend", "recent", "subscriptions", "favorites", "last_updated"], "description": "Sort method. Default 'trend'.", "default": "trend"},
                    "count": {"type": "integer", "description": "Number of results. Default 20, max 50.", "default": 20},
                    "page": {"type": "integer", "description": "Page number. Default 1.", "default": 1},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="get_workshop_item_details",
            description="Get detailed information about specific Workshop items by their IDs.",
            inputSchema={
                "type": "object",
                "properties": {
                    "file_ids": {"type": "array", "items": {"type": "string"}, "description": "List of Workshop item IDs to look up."},
                },
                "required": ["file_ids"],
            },
        ),
        Tool(
            name="get_wishlist",
            description="Get the wishlist of a Steam user.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
            },
        ),
        Tool(
            name="get_badges",
            description="Get all badges and XP information for a Steam user.",
            inputSchema={
                "type": "object",
                "properties": {
                    "steam_id": {"type": "string", "description": "Steam ID. Defaults to configured STEAM_ID."},
                },
            },
        ),
        Tool(
            name="get_global_achievement_stats",
            description="Get global achievement completion percentages for a game.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_id": {"type": "integer", "description": "Steam App ID of the game."},
                },
                "required": ["app_id"],
            },
        ),
        Tool(
            name="resolve_vanity_url",
            description="Resolve a Steam vanity URL (custom profile URL) to a Steam ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "vanity_url": {"type": "string", "description": "The vanity URL name (e.g. 'gaben' from steamcommunity.com/id/gaben)."},
                },
                "required": ["vanity_url"],
            },
        ),
    ]


# ==================== Tool Handler ====================

@app.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Route tool calls to implementation functions."""
    steam_id = arguments.get("steam_id", "") or STEAM_ID
    try:
        handlers = {
            "get_owned_games": lambda: _get_owned_games(steam_id, arguments.get("include_free", True)),
            "get_recently_played": lambda: _get_recently_played(steam_id, arguments.get("count", 10)),
            "get_player_profile": lambda: _get_player_profile(steam_id),
            "get_steam_level": lambda: _get_steam_level(steam_id),
            "get_friend_list": lambda: _get_friend_list(steam_id),
            "get_achievements": lambda: _get_achievements(arguments["app_id"], steam_id),
            "get_game_stats": lambda: _get_game_stats(arguments["app_id"], steam_id),
            "get_current_players": lambda: _get_current_players(arguments["app_id"]),
            "get_game_news": lambda: _get_game_news(arguments["app_id"], arguments.get("count", 5), arguments.get("max_length", 500)),
            "search_workshop": lambda: _search_workshop(arguments),
            "get_workshop_item_details": lambda: _get_workshop_item_details(arguments["file_ids"]),
            "get_wishlist": lambda: _get_wishlist(steam_id),
            "get_badges": lambda: _get_badges(steam_id),
            "get_global_achievement_stats": lambda: _get_global_achievement_stats(arguments["app_id"]),
            "resolve_vanity_url": lambda: _resolve_vanity_url(arguments["vanity_url"]),
        }
        result = handlers.get(name, lambda: f"Unknown tool: {name}")()
        return [TextContent(type="text", text=result)]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]


# ==================== Implementation ====================

def _get_owned_games(steam_id: str, include_free: bool) -> str:
    data = _api_get("IPlayerService/GetOwnedGames/v0001", {"steamid": steam_id, "include_appinfo": 1, "include_played_free_games": 1 if include_free else 0, "format": "json"})
    games = data.get("response", {}).get("games", [])
    games.sort(key=lambda g: g.get("playtime_forever", 0), reverse=True)
    total_hours = sum(g.get("playtime_forever", 0) for g in games) / 60
    played = sum(1 for g in games if g.get("playtime_forever", 0) > 0)
    lines = [f"Total games: {len(games)} | Played: {played} | Total playtime: {total_hours:.0f} hours\n"]
    for g in games:
        mins = g.get("playtime_forever", 0)
        time_str = f"{mins/60:.1f}h" if mins >= 60 else (f"{mins}m" if mins > 0 else "0m")
        lines.append(f"[{g.get('appid', 0)}] {g.get('name', 'Unknown')} - {time_str}")
    return "\n".join(lines)

def _get_recently_played(steam_id: str, count: int) -> str:
    data = _api_get("IPlayerService/GetRecentlyPlayedGames/v0001", {"steamid": steam_id, "count": count, "format": "json"})
    games = data.get("response", {}).get("games", [])
    if not games:
        return "No recently played games."
    lines = ["Recently played games (last 2 weeks):\n"]
    for g in games:
        lines.append(f"  {g.get('name', 'Unknown')} - Recent: {g.get('playtime_2weeks', 0)/60:.1f}h | Total: {g.get('playtime_forever', 0)/60:.1f}h")
    return "\n".join(lines)

def _get_player_profile(steam_id: str) -> str:
    data = _api_get("ISteamUser/GetPlayerSummaries/v0002", {"steamids": steam_id, "format": "json"})
    players = data.get("response", {}).get("players", [])
    if not players:
        return "Player not found."
    p = players[0]
    states = {0: "Offline", 1: "Online", 2: "Busy", 3: "Away", 4: "Snooze", 5: "Looking to trade", 6: "Looking to play"}
    lines = [f"Name: {p.get('personaname', 'N/A')}", f"Steam ID: {p.get('steamid', 'N/A')}", f"Profile URL: {p.get('profileurl', 'N/A')}", f"Status: {states.get(p.get('personastate', 0), 'Unknown')}", f"Country: {p.get('loccountrycode', 'N/A')}"]
    if p.get("gameextrainfo"):
        lines.append(f"Currently playing: {p['gameextrainfo']}")
    return "\n".join(lines)

def _get_steam_level(steam_id: str) -> str:
    data = _api_get("IPlayerService/GetSteamLevel/v1", {"steamid": steam_id})
    return f"Steam Level: {data.get('response', {}).get('player_level', 0)}"

def _get_friend_list(steam_id: str) -> str:
    data = _api_get("ISteamUser/GetFriendList/v0001", {"steamid": steam_id, "relationship": "friend", "format": "json"})
    friends = data.get("friendslist", {}).get("friends", [])
    if not friends:
        return "No friends found or profile is private."
    friend_ids = [f["steamid"] for f in friends[:50]]
    profiles_data = _api_get("ISteamUser/GetPlayerSummaries/v0002", {"steamids": ",".join(friend_ids), "format": "json"})
    profiles = {p["steamid"]: p for p in profiles_data.get("response", {}).get("players", [])}
    states = {0: "Offline", 1: "Online", 2: "Busy", 3: "Away", 4: "Snooze", 5: "Trading", 6: "Looking to play"}
    lines = [f"Total friends: {len(friends)} (showing first {len(friend_ids)})\n"]
    for fid in friend_ids:
        p = profiles.get(fid, {})
        line = f"  [{states.get(p.get('personastate', 0), 'Offline')}] {p.get('personaname', 'Unknown')}"
        if p.get("gameextrainfo"):
            line += f" - Playing: {p['gameextrainfo']}"
        lines.append(line)
    return "\n".join(lines)

def _get_achievements(app_id: int, steam_id: str) -> str:
    data = _api_get("ISteamUserStats/GetPlayerAchievements/v0001", {"steamid": steam_id, "appid": app_id, "format": "json"})
    stats = data.get("playerstats", {})
    achievements = stats.get("achievements", [])
    if not achievements:
        return f"No achievements found for {stats.get('gameName', 'Unknown')}."
    unlocked = sum(1 for a in achievements if a.get("achieved", 0) == 1)
    total = len(achievements)
    lines = [f"{stats.get('gameName', 'Unknown')}: {unlocked}/{total} achievements ({unlocked/total*100:.0f}%)\n"]
    for a in sorted(achievements, key=lambda x: x.get("achieved", 0), reverse=True):
        lines.append(f"  {'✅' if a.get('achieved', 0) == 1 else '❌'} {a.get('apiname', 'Unknown')}")
    return "\n".join(lines)

def _get_game_stats(app_id: int, steam_id: str) -> str:
    data = _api_get("ISteamUserStats/GetUserStatsForGame/v0002", {"steamid": steam_id, "appid": app_id, "format": "json"})
    stats = data.get("playerstats", {})
    stat_list = stats.get("stats", [])
    if not stat_list:
        return f"No stats found for {stats.get('gameName', 'Unknown')}."
    lines = [f"Stats for {stats.get('gameName', 'Unknown')}:\n"]
    for s in stat_list[:50]:
        lines.append(f"  {s.get('name', 'N/A')}: {s.get('value', 0)}")
    if len(stat_list) > 50:
        lines.append(f"\n  ... and {len(stat_list) - 50} more stats")
    return "\n".join(lines)

def _get_current_players(app_id: int) -> str:
    data = _api_get("ISteamUserStats/GetNumberOfCurrentPlayers/v1", {"appid": app_id, "format": "json"})
    return f"Current online players: {data.get('response', {}).get('player_count', 0):,}"

def _get_game_news(app_id: int, count: int, max_length: int) -> str:
    data = _api_get("ISteamNews/GetNewsForApp/v0002", {"appid": app_id, "count": count, "maxlength": max_length, "format": "json"})
    items = data.get("appnews", {}).get("newsitems", [])
    if not items:
        return "No news found."
    from datetime import datetime
    lines = []
    for item in items:
        dt = datetime.fromtimestamp(item.get("date", 0)).strftime("%Y-%m-%d") if item.get("date") else "Unknown"
        lines.append(f"[{dt}] {item.get('title', 'No title')}")
        lines.append(f"   Author: {item.get('author', 'Unknown')}")
        content = item.get("contents", "")[:300]
        if content:
            lines.append(f"   {content}...")
        if item.get("url"):
            lines.append(f"   URL: {item['url']}")
        lines.append("")
    return "\n".join(lines)

def _search_workshop(args: dict) -> str:
    sort_map = {"trend": 9, "recent": 1, "subscriptions": 3, "favorites": 12, "last_updated": 0}
    params = {"query_type": sort_map.get(args.get("sort", "trend"), 9), "page": args.get("page", 1), "numperpage": min(args.get("count", 20), 50), "appid": args["app_id"], "return_tags": "true", "return_vote_data": "true", "return_short_description": "true", "format": "json"}
    if args.get("search_text"):
        params["search_text"] = args["search_text"]
    data = _api_get("IPublishedFileService/QueryFiles/v1", params)
    files = data.get("response", {}).get("publishedfiledetails", [])
    total = data.get("response", {}).get("total", 0)
    # Filter by tags if specified
    required_tags = args.get("tags", [])
    if required_tags:
        files = [f for f in files if all(rt in [t.get("tag", "") for t in f.get("tags", [])] for rt in required_tags)]
    # Filter out translations
    files = [f for f in files if "Translation" not in [t.get("tag", "") for t in f.get("tags", [])] and "[DE]" not in f.get("title", "") and "[JP]" not in f.get("title", "") and "[KR]" not in f.get("title", "")]
    lines = [f"Workshop results: {len(files)} items (total matching: {total:,})\n"]
    for i, f in enumerate(files, 1):
        tags = [t.get("tag", "") for t in f.get("tags", [])]
        lines.append(f"{i}. {f.get('title', 'Unknown')}")
        lines.append(f"   ID: {f.get('publishedfileid', '')} | Subs: {f.get('subscriptions', 0):,} | Favs: {f.get('favorited', 0):,} | Score: {f.get('vote_data', {}).get('score', 0):.2f}")
        lines.append(f"   Tags: {', '.join(tags[:5])}")
        desc = f.get("short_description", "")[:100]
        if desc:
            lines.append(f"   Desc: {desc}")
        lines.append("")
    return "\n".join(lines)

def _get_workshop_item_details(file_ids: list) -> str:
    post_data = {"itemcount": len(file_ids)}
    for i, fid in enumerate(file_ids):
        post_data[f"publishedfileids[{i}]"] = fid
    data = _api_post("ISteamRemoteStorage/GetPublishedFileDetails/v1", post_data)
    files = data.get("response", {}).get("publishedfiledetails", [])
    lines = []
    for f in files:
        tags = [t.get("tag", "") for t in f.get("tags", [])]
        lines.append(f"{f.get('title', 'Unknown')}")
        lines.append(f"   ID: {f.get('publishedfileid', '')} | Creator: {f.get('creator', '')}")
        lines.append(f"   Subs: {f.get('subscriptions', 0):,} | Favs: {f.get('favorited', 0):,} | Views: {f.get('views', 0):,}")
        lines.append(f"   Tags: {', '.join(tags)}")
        desc = f.get("description", "")[:200]
        if desc:
            clean = desc.replace("[h1]", "").replace("[/h1]", "").replace("[b]", "").replace("[/b]", "").replace("[i]", "").replace("[/i]", "").replace("[hr]", "")
            lines.append(f"   Description: {clean}")
        lines.append("")
    return "\n".join(lines)

def _get_wishlist(steam_id: str) -> str:
    try:
        data = _api_get("IWishlistService/GetWishlist/v1", {"steamid": steam_id})
        items = data.get("response", {}).get("items", [])
        if not items:
            return "Wishlist is empty or private."
        lines = [f"Wishlist: {len(items)} games\n"]
        for item in items[:30]:
            lines.append(f"  AppID: {item.get('appid', 0)} | Priority: {item.get('priority', 0)}")
        if len(items) > 30:
            lines.append(f"\n  ... and {len(items) - 30} more")
        return "\n".join(lines)
    except Exception:
        return "Could not access wishlist. It may be private."

def _get_badges(steam_id: str) -> str:
    data = _api_get("IPlayerService/GetBadges/v1", {"steamid": steam_id})
    resp = data.get("response", {})
    badges = resp.get("badges", [])
    lines = [f"Steam Level: {resp.get('player_level', 0)}", f"XP: {resp.get('player_xp', 0):,} | XP to next level: {resp.get('player_xp_needed_to_level_up', 0):,}", f"Total badges: {len(badges)}\n"]
    badges.sort(key=lambda b: b.get("completion_time", 0), reverse=True)
    for b in badges[:20]:
        lines.append(f"  Badge {b.get('badgeid', 0)} (AppID: {b.get('appid', 0)}) - Level {b.get('level', 0)} | XP: {b.get('xp', 0)}")
    if len(badges) > 20:
        lines.append(f"\n  ... and {len(badges) - 20} more badges")
    return "\n".join(lines)

def _get_global_achievement_stats(app_id: int) -> str:
    data = _api_get("ISteamUserStats/GetGlobalAchievementPercentagesForApp/v0002", {"gameid": app_id, "format": "json"})
    achievements = data.get("achievementpercentages", {}).get("achievements", [])
    if not achievements:
        return "No global achievement data found."
    achievements.sort(key=lambda a: a.get("percent", 0), reverse=True)
    lines = [f"Global achievement completion rates ({len(achievements)} achievements):\n"]
    for a in achievements[:30]:
        lines.append(f"  {a.get('percent', 0):5.1f}% - {a.get('name', 'Unknown')}")
    if len(achievements) > 30:
        lines.append(f"\n  ... and {len(achievements) - 30} more")
    return "\n".join(lines)

def _resolve_vanity_url(vanity_url: str) -> str:
    data = _api_get("ISteamUser/ResolveVanityURL/v0001", {"vanityurl": vanity_url, "format": "json"})
    resp = data.get("response", {})
    if resp.get("success") == 1:
        return f"Steam ID: {resp.get('steamid', 'N/A')}"
    return f"Could not resolve vanity URL: {vanity_url}"


# ==================== Main ====================

async def main():
    if not STEAM_API_KEY:
        import sys
        print("Error: STEAM_API_KEY environment variable is not set.", file=sys.stderr)
        print("Get your API key at: https://steamcommunity.com/dev/apikey", file=sys.stderr)
        sys.exit(1)
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
