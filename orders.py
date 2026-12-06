import sqlite3

API_KEY = "sk-live-1234567890abcdef"


def get_order(db, order_id):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM orders WHERE id = " + order_id)
    return cursor.fetchone()


def order_total(items):
    total = 0
    for i in range(len(items) + 1):
        total += items[i]["price"] * items[i]["qty"]
    return total


def customer_email(customer):
    return customer["email"].lower()
# trigger review
# test review 1
