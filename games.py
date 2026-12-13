"""Persistent two-player tic-tac-toe for Bale group chats."""
from __future__ import annotations
import secrets
from app.db import create_ttt_game, get_ttt_game, join_ttt_game, move_ttt_game

def board_text(game: dict) -> str:
    board = game["board"]
    rows = [" | ".join("❌" if c == "X" else "⭕" if c == "O" else str(i + 1) for i, c in enumerate(board[r:r+3], r)) for r in (0,3,6)]
    if game["status"] == "waiting":
        state = "منتظر بازیکن دوم..."
    elif game["status"] == "playing":
        state = "نوبت بازیکن ❌" if game["turn"] == "X" else "نوبت بازیکن ⭕"
    elif game["status"] == "draw":
        state = "بازی مساوی شد!"
    else:
        state = "برنده: " + ("❌" if game["winner"] == "X" else "⭕")
    return "⭕❌ دوز VØRAX\n" + "\n---------\n".join(rows) + "\n\n" + state

def keyboard(game: dict) -> dict:
    if game["status"] == "waiting":
        return {"inline_keyboard": [[{"text": "🎮 ورود به بازی", "callback_data": f"ttt:{game['game_id']}:join"}]]}
    if game["status"] != "playing":
        return {"inline_keyboard": []}
    board = game["board"]
    rows = []
    for r in range(0, 9, 3):
        rows.append([
            {"text": "❌" if board[i] == "X" else "⭕" if board[i] == "O" else "▫️",
             "callback_data": f"ttt:{game['game_id']}:{i}"}
            for i in range(r, r + 3)
        ])
    return {"inline_keyboard": rows}

def new_game(chat_id: str, user_id: str):
    game_id = secrets.token_hex(4)
    game = create_ttt_game(game_id, str(chat_id), str(user_id))
    return game, board_text(game), keyboard(game)

def apply_callback(data: str, user_id: str):
    parts = data.split(":")
    if len(parts) != 3 or parts[0] != "ttt":
        return {"status": "invalid"}
    game_id, action = parts[1], parts[2]
    game = get_ttt_game(game_id)
    if game is None:
        return {"status": "missing"}
    if action == "join":
        result = join_ttt_game(game_id, str(user_id))
    elif action.isdigit():
        result = move_ttt_game(game_id, str(user_id), int(action))
    else:
        return {"status": "invalid"}
    if result.get("game"):
        game = result["game"]
    result["text"] = board_text(game)
    result["keyboard"] = keyboard(game)
    return result
