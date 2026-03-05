
import psycopg2
import random
import time

conn = psycopg2.connect(
    host="localhost",
    database="auth_db",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

cur.execute("SELECT id FROM users LIMIT 1")
user_id = cur.fetchone()[0]

ips = [
    "192.168.56.57",
    "192.168.10.11",
    "172.10.0.10",
    "192.168.1.10",
    "192.168.1.11",
    "10.0.0.5",
    "172.16.0.3"
]

agents = [
    "Mozilla",
    "Chrome",
    "Safari",
    "Edge"
]

while True:

    ip = random.choice(ips)
    agent = random.choice(agents)

    success = random.choice([True, False])

    cur.execute("""
        INSERT INTO login_attempts (user_id, ip_address, success, user_agent)
        VALUES (%s, %s, %s, %s)
    """, (user_id, ip, success, agent))

    conn.commit()

    print(f"log added {ip} success={success}")

    time.sleep(1)
