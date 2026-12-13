"""Compatibility exports for the existing SQLite layer."""
from db import connect, init_db, save_consent, read_consent, delete_consent, mark_update_processed, log_event, recent_events, unmark_update_processed, start_quiz, submit_quiz_answer, player_stats, leaderboard, start_riddle, submit_riddle_answer, create_ttt_game, get_ttt_game, join_ttt_game, move_ttt_game, get_group_settings, set_group_rules, set_group_welcome
__all__ = ["connect", "init_db", "save_consent", "read_consent", "delete_consent", "mark_update_processed", "log_event", "recent_events", "unmark_update_processed", "start_quiz", "submit_quiz_answer", "player_stats", "leaderboard", "start_riddle", "submit_riddle_answer", "create_ttt_game", "get_ttt_game", "join_ttt_game", "move_ttt_game", "get_group_settings", "set_group_rules", "set_group_welcome"]
from db import record_group_activity, get_group_daily_stats, save_bot_feedback, feedback_summary
__all__ += ["record_group_activity", "get_group_daily_stats", "save_bot_feedback", "feedback_summary"]

from db import remember_group_member, get_seen_group_members
__all__ += ["remember_group_member", "get_seen_group_members"]

from moderation import init_moderation_db, set_lock, get_locks, add_filter, remove_filter, get_filters, add_warning, warning_count, inspect_message
__all__ += ["init_moderation_db", "set_lock", "get_locks", "add_filter", "remove_filter", "get_filters", "add_warning", "warning_count", "inspect_message"]
