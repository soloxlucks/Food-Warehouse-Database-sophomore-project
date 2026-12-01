import sqlite3
class Datastorage:
    def sql(WAGH): # Create sql file

        WAGH.conn = sqlite3.connect("Warehouse.db")
        WAGH.cursor = WAGH.conn.cursor()

        WAGH.cursor.execute("""
        CREATE TABLE IF NOT EXISTS warehouse
            (   
            id INTEGER PRIMARY KEY,
            product TEXT NOT NULL,
            stock INTEGER NOT NULL
            )
            """)

        WAGH.conn.commit()

    def save(WAGH, item_id, product, stock): # Saves a file from inheriting data from create() from ordermain, it also make sure theres no duplicate id
        WAGH.cursor.execute("SELECT * FROM warehouse WHERE id=?",(item_id,))
        if WAGH.cursor.fetchone(): # checks if duplicate id
            return False
        WAGH.cursor.execute("INSERT INTO warehouse VALUES(?,?,?)",(item_id, product, stock))
        WAGH.conn.commit()
        return True

    def read(WAGH): # Reads and returns the sql file 
        WAGH.cursor.execute("SELECT * FROM warehouse")
        return WAGH.cursor.fetchall()

    def update(WAGH, item_id, product, stock): # Changes the values using the item_id as a reference

        WAGH.cursor.execute("""
        UPDATE warehouse
        SET product=?, stock=?
        WHERE id=?
        """, (product, stock, item_id))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0

    def deletion(WAGH, item_id): # deletes a row using a item_id as a reference
        WAGH.cursor.execute("DELETE FROM warehouse WHERE id=?",(item_id,))
        WAGH.conn.commit()
        return WAGH.cursor.rowcount > 0

    def total(WAGH): # adds all stock into one value
        WAGH.cursor.execute("SELECT SUM(stock) FROM warehouse")
        result = WAGH.cursor.fetchone()[0]
        return result if result else 0
