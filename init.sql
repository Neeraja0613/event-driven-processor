CREATE TABLE IF NOT EXISTS user_profiles (
    user_id UUID PRIMARY KEY,
    last_activity_at TIMESTAMP,
    total_events INTEGER DEFAULT 0,
    last_event_type TEXT,
    event_counts JSONB DEFAULT '{}'::jsonb
);

CREATE TABLE IF NOT EXISTS processed_events (
    event_id UUID PRIMARY KEY,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);