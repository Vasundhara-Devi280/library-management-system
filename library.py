import mysql.connector
from mysql.connector import Error
try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root", 
        database="library_db",
        auth_plugin='mysql_native_password' 
    )
    if con.is_connected():
        cursor = con.cursor()
    def add_book():
        title = input("Enter title: ")
        author = input("Enter author: ")
        qty = int(input("Enter quantity: "))
        cursor.execute("INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)", (title, author, qty))
        con.commit()
        print("Book added successfully!")
    def view_books():
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()
        print("\nID | Title | Author | Qty")
        for row in rows:
            print(row)
    def issue_book():
        u_id = int(input("Enter User ID: "))
        b_id = int(input("Enter Book ID: "))
        cursor.execute("SELECT quantity FROM books WHERE book_id=%s", (b_id,))
        res = cursor.fetchone()
        if res and res[0] > 0:
            cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id=%s", (b_id,))
            cursor.execute("INSERT INTO transactions (user_id, book_id, issue_date, status) VALUES (%s, %s, CURDATE(), 'issued')", (u_id, b_id))
            con.commit()
            print("Book issued!")
        else:
            print("Book not available.")
    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Exit")
        choice = input("Enter choice: ")
        if choice == '1': add_book()
        elif choice == '2': view_books()
        elif choice == '3': issue_book()
        elif choice == '4': break
        else: print("Invalid choice!")
except Error as e:
    print(f"Error: {e}")
finally:
    if 'con' in locals() and con.is_connected():
        cursor.close()
        con.close()