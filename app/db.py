import os
from sqlalchemy import create_engine, text

DB_URL = (
    f"postgresql://{os.getenv('POSTGRES_USER')}:"
    f"{os.getenv('POSTGRES_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:5432/"
    f"{os.getenv('POSTGRES_DB')}"
)

engine = create_engine(DB_URL)


def process_event(event):

    with engine.begin() as conn:

        existing = conn.execute(
            text("""
            SELECT event_id
            FROM processed_events
            WHERE event_id=:event_id
            """),
            {"event_id": event["event_id"]}
        ).fetchone()

        if existing:
            print(f"Duplicate event ignored: {event['event_id']}")
            return

        conn.execute(
            text("""
            INSERT INTO processed_events(event_id)
            VALUES(:event_id)
            """),
            {"event_id": event["event_id"]}
        )

        profile = conn.execute(
            text("""
            SELECT *
            FROM user_profiles
            WHERE user_id=:user_id
            """),
            {"user_id": event["user_id"]}
        ).fetchone()

        if profile is None:

            conn.execute(
                text("""
                INSERT INTO user_profiles(
                    user_id,
                    last_activity_at,
                    total_events,
                    last_event_type,
                    event_counts
                )
                VALUES(
                    :user_id,
                    :timestamp,
                    1,
                    :event_type,
                    CAST(:counts AS JSONB)
                )
                """),
                {
                    "user_id": event["user_id"],
                    "timestamp": event["timestamp"],
                    "event_type": event["event_type"],
                    "counts": f'{{"{event["event_type"]}":1}}'
                }
            )

        else:

            counts = dict(profile.event_counts or {})

            counts[event["event_type"]] = (
                counts.get(event["event_type"], 0) + 1
            )

            conn.execute(
                text("""
                UPDATE user_profiles
                SET
                    last_activity_at=:timestamp,
                    total_events=total_events+1,
                    last_event_type=:event_type,
                    event_counts=CAST(:counts AS JSONB)
                WHERE user_id=:user_id
                """),
                {
                    "timestamp": event["timestamp"],
                    "event_type": event["event_type"],
                    "counts": str(counts).replace("'", '"'),
                    "user_id": event["user_id"]
                }
            )