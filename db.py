import sqlite3 
from collections import defaultdict, deque

# コネクション：データベースとの接続・切断・変更の確定（commit）
# カーソル：ローカルでSQL文実行
conn=sqlite3.connect('learning.db')

def create_tables(conn):
    cur=conn.cursor()
    cur.execute('''
      CREATE TABLE IF NOT EXISTS topics(
      id INTEGER PRIMARY KEY,
      name TEXT)
    ''')
    
def add_topics(conn,topic):
    cur=conn.cursor()
    cur.execute("INSERT INTO topics(name) VALUES(?)",(topic,))
    conn.commit()

def show_topics(conn,keyword):
    # SELECTで注文、fetchallで受け取り
    cur=conn.cursor()
    cur.execute("SELECT * FROM topics WHERE name LIKE ?",('%'+keyword+'%',))
    rows =cur.fetchall()
    print(rows)





create_tables(conn)



conn.close()




