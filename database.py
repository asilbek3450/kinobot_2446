import sqlite3
from config import DB_NAME

conn = sqlite3.Connection(DB_NAME)


def create_all_tables():
    komanda1 = """CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id INTEGER,
        username TEXT,
        full_name TEXT,
        phone_number VARCHAR(20)
    );"""
    conn.execute(komanda1)
    conn.commit()
    
    komanda2 = """CREATE TABLE IF NOT EXISTS channels(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        channel_id INTEGER,
        channel_url TEXT
    )"""
    conn.execute(komanda2)
    conn.commit()
    
    komanda3 = """CREATE TABLE IF NOT EXISTS kategoriya(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomi TEXT
    )"""
    conn.execute(komanda3)
    conn.commit()
    komanda4 = """CREATE TABLE IF NOT EXISTS kinolar(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nomi TEXT,
        kategoriya_id INTEGER,
        code VARCHAR(20),
        file_id TEXT,
        til TEXT,
        davlat TEXT,
        yil INTEGER,
        FOREIGN KEY(kategoriya_id) REFERENCES kategoriya(id)
    )"""
    conn.execute(komanda4)
    conn.commit()
    
    
def add_kanal(channel_id, channel_url):
    komanda = """INSERT INTO channels(channel_id, channel_url) VALUES(?, ?)"""
    conn.execute(komanda, (channel_id, channel_url))
    conn.commit()
    
def remove_kanal(channel_id):
    komanda = """DELETE FROM channels WHERE channel_id = ?"""
    conn.execute(komanda, (channel_id,))
    conn.commit()
    
def add_kategory(nomi):
    komanda = """INSERT INTO kategoriya(nomi) VALUES(?)"""
    conn.execute(komanda, (nomi,))
    conn.commit()
    
    
def add_kino(nomi, kategoriya_id, code, file_id, til, davlat, yil):
    komanda = """INSERT INTO kinolar(nomi, kategoriya_id, code, file_id, til, davlat, yil) VALUES(?, ?, ?, ?, ?, ?, ?)"""
    conn.execute(komanda, (nomi, kategoriya_id, code, file_id, til, davlat, yil))
    conn.commit()
    

def remove_kino(id):
    komanda = """DELETE FROM kinolar WHERE id = ?"""
    conn.execute(komanda, (id,))
    conn.commit()
    
    
def get_all_kategoriya():
    komanda = """SELECT * FROM kategoriya"""
    return conn.execute(komanda).fetchall()


def get_kinolar_by_kategoriya_id(kategoriya_id):
    komanda = """SELECT * FROM kinolar WHERE kategoriya_id = ?"""
    return conn.execute(komanda, (kategoriya_id,)).fetchall()


def get_kino_by_code(code):
    with sqlite3.connect("cinema_bot.db") as db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM kinolar WHERE code = ?", (code,))
        return cursor.fetchone()


def get_all_kinolar():
    komanda = """SELECT * FROM kinolar"""
    return conn.execute(komanda).fetchall()


def get_all_channels():
    komanda = """SELECT * FROM channels"""
    return conn.execute(komanda).fetchall()


