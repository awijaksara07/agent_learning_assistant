from database.db import get_connection


def save_chat(user_id, role, message):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chat_history (user_id, role, message)
        VALUES (%s, %s, %s)
    """, (user_id, role, message))

    conn.commit()
    cursor.close()
    conn.close()


def get_chat_history(user_id, limit=10):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, message
        FROM chat_history
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT %s
    """, (user_id, limit))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows[::-1]


def save_topic(user_id, topic):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE learning_progress
        SET status = 'inactive'
        WHERE user_id = %s
    """, (user_id,))

    cursor.execute("""
        INSERT INTO learning_progress
        (user_id, topic, mode, step, status, mastery, is_completed)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (user_id, topic, "teach", 1, "active", 0, False))

    conn.commit()
    cursor.close()
    conn.close()


def get_topics(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT topic
        FROM learning_progress
        WHERE user_id = %s
    """, (user_id,))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [r[0] for r in rows]


def get_active_topic(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic
        FROM learning_progress
        WHERE user_id = %s AND status = 'active'
        ORDER BY updated_at DESC
        LIMIT 1
    """, (user_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return row[0] if row else None


def update_progress(user_id, topic, step=None, mastery=None, status=None):
    conn = get_connection()
    cursor = conn.cursor()

    updates = []
    params = []

    if step is not None:
        updates.append("step = %s")
        params.append(step)

    if mastery is not None:
        updates.append("mastery = %s")
        params.append(mastery)

    if status is not None:
        updates.append("status = %s")
        params.append(status)

    if not updates:
        return

    query = "UPDATE learning_progress SET " + ", ".join(updates)
    query += " WHERE user_id = %s AND topic = %s"

    params.extend([user_id, topic])

    cursor.execute(query, params)
    conn.commit()

    cursor.close()
    conn.close()