CREATE TABLE IF NOT EXISTS bot_users (
  user_id TEXT PRIMARY KEY NOT NULL,
  username TEXT,
  first_name TEXT,
  last_name TEXT,
  first_seen INTEGER NOT NULL,
  last_seen INTEGER NOT NULL,
  message_count INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_bot_users_last_seen ON bot_users(last_seen DESC);
