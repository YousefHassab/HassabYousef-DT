import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseWrapper:
    def __init__(self):
        # Parametri di connessione (Assicurati di avere il file .env o sostituisci qui)
        self.host = os.getenv("DB_HOST", "tuo-host-aiven")
        self.user = os.getenv("DB_USER", "avnadmin")
        self.password = os.getenv("DB_PASSWORD", "tua-password")
        self.database = os.getenv("DB_NAME", "defaultdb")
        self.port = int(os.getenv("DB_PORT", 12345))

    def get_connection(self):
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            port=self.port,
            cursorclass=pymysql.cursors.DictCursor
        )

    def init_db(self):
        """Crea la tabella deliveries (Commit 02)"""
        sql = """
        CREATE TABLE IF NOT EXISTS deliveries (
            id INT AUTO_INCREMENT PRIMARY KEY,
            tracking_code VARCHAR(50) UNIQUE NOT NULL,
            recipient VARCHAR(100) NOT NULL,
            address VARCHAR(255) NOT NULL,
            timeslot VARCHAR(50) NOT NULL,
            status ENUM('READY', 'OUT_FOR_DELIVERY', 'DELIVERED', 'FAILED') DEFAULT 'READY',
            priority ENUM('LOW', 'MEDIUM', 'HIGH') DEFAULT 'LOW'
        )
        """
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(sql)
            conn.commit()
        finally:
            conn.close()

    def get_all_deliveries(self):
        """Query SQL per la lista (Commit 03)"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM deliveries")
                return cur.fetchall()
        finally:
            conn.close()

    def add_delivery(self, data):
        """Query SQL per inserimento (Commit 03)"""
        sql = """
        INSERT INTO deliveries (tracking_code, recipient, address, timeslot, priority)
        VALUES (%s, %s, %s, %s, %s)
        """
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(sql, (
                    data['tracking_code'], 
                    data['recipient'], 
                    data['address'], 
                    data['timeslot'], 
                    data.get('priority', 'LOW')
                ))
            conn.commit()
            return True
        except Exception as e:
            print(f"Errore SQL: {e}")
            return False
        finally:
            conn.close()

    def update_status(self, d_id, new_status):
        """Query SQL per aggiornamento stato (Commit 06)"""
        sql = "UPDATE deliveries SET status = %s WHERE id = %s"
        conn = self.get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(sql, (new_status, d_id))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()
