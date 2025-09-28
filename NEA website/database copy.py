import sqlite3
from tkinter import *
from tkinter import messagebox

#Function to create a connection to the database
def connect_db():
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    
    #Create products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            quantity INTEGER
        )
    ''')

    #Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT
        )
    ''' )

    conn.commit()
    conn.close()

#Function to insert data into the database
def insert_product():
    name = entry_product_name.get()
    price = entry_product_price.get()
    quantity = entry_product_quantity.get()
    
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)', (name, price, quantity) )
    conn.commit()
    conn.close()
    
    entry_product_name.delete(0, END)
    entry_product_price.delete(0, END)
    entry_product_quantity.delete(0, END)
    
    messagebox.showinfo("Info", "Product added successfully")
    view_products()
    
#Function to view all products
def view_products():
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products')
    rows = cursor.fetchall()
    conn.close()
    
    listbox_products.delete(0, END)
    for row in rows:
        listbox_products.insert(END, row)
        
#Function to update product data
def update_product():
    id = entry_product_id.get()
    name = entry_product_name.get()
    price = entry_product_price.get()
    quantity = entry_product_quantity.get()
    
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE products SET name = ?, price = ?, quantity = ? WHERE id = ?', 
                   (name, price, quantity, id))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Info", "Product updated successfully")
    view_products()
    
#Function to delete a product
def delete_product():
    id = entry_product_id.get()
    if not id:
        messagebox.showwarning("Warning", "Please select a product to delete.")
        return
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM products WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Info", "Product deleted successfully")
    view_products()
    entry_product_id.delete(0, END)
    entry_product_name.delete(0, END)
    entry_product_price.delete(0, END)
    entry_product_quantity.delete(0, END)
    
#Function to handle listbox selection for products
def on_product_select(event):
    try:
        index = listbox_products.curselection()[0]
        selected_product = listbox_products.get(index)
        
        entry_product_id.delete(0, END)
        entry_product_name.delete(0, END)
        entry_product_price.delete(0, END)
        entry_product_quantity.delete(0, END)
        
        entry_product_id.insert(END, selected_product[0])
        entry_product_name.insert(END, selected_product[1])
        entry_product_price.insert(END, selected_product[2])
        entry_product_quantity.insert(END, selected_product[3])
    except IndexError:
        pass

#User Registration Function
def register_user():
    username = entry_username.get()
    password = entry_password.get()
    
    if username == "" or password == "":
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return
    
    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    
    try:
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()
        messagebox.showinfo("Info", "User registered successfully.")
    except sqlite3.IntegrityError:
        messagebox.showwarning("Warning", "Username alread taken.")
    finally:
        conn.close()
        
    entry_username.delete(0, END)
    entry_password.delete(0, END)
    
#User Login Function
def login_user():
    username = entry_login_username.get()
    password = entry_login_password.get()

    conn = sqlite3.connect('ProductManager.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        messagebox.showinfo("Info", f"Welcome {username}!")
        show_products_frame() #Show products frame on successful login
    else:
        messagebox.showwarning("Warning", "Invalid credentials. Please try again.")
    
#Function to show the products frame
def show_products_frame():
    login_frame.pack_forget() #Hide the login frame
    products_frame.pack(fill='both', expand=True) #Show the products frame
    
#Function to show the login frame (for logout)
def show_login_frame():
    products_frame.pack_forget() #Hide the products frame
    login_frame.pack(fill='both', expand=True) #Show the login frame

#Logout function
def logout_user():
    show_login_frame() #Show the login frame

#Create main window 
root=Tk()
root.title("Product Management")

#Create Frames
login_frame = Frame(root)
products_frame = Frame(root)

#Login Frame
Label(login_frame, text="Username").pack(pady=10)
entry_login_username = Entry(login_frame)
entry_login_username.pack(pady=5)

Label(login_frame, text="Password").pack(pady=20)
entry_login_password = Entry(login_frame, show = "*")
entry_login_password.pack(pady=5)

Button(login_frame, text="Login", command=login_user).pack(pady=10)

#Registration UI
Label(login_frame, text="Register", font=("Arial", 16)).pack(pady=10)
Label(login_frame, text="New Username").pack(pady=10)
entry_username = Entry(login_frame)
entry_username.pack(pady=5)

Label(login_frame, text="New Password").pack(pady=10)
entry_password = Entry(login_frame, show="*")
entry_password.pack(pady=5)

Button(login_frame, text="Register User", command=register_user).pack(pady=10)

#Products Frame UI
Label(products_frame, text="Product ID").grid(row=0, column=0)
Label(products_frame, text="Name").grid(row=1, column=0)
Label(products_frame, text="Price").grid(row=2, column=0)
Label(products_frame, text="Quantity").grid(row=3, column=0)

entry_product_id = Entry(products_frame)
entry_product_name = Entry(products_frame)
entry_product_price = Entry(products_frame)
entry_product_quantity = Entry(products_frame)

entry_product_id.grid(row=0, column=1)
entry_product_name.grid(row=1, column=1)
entry_product_price.grid(row=2, column=1)
entry_product_quantity.grid(row=3, column=1)

Button(products_frame, text="Add Product", command=insert_product).grid(row=4, column=0, columnspan=10)
Button(products_frame, text="View Product", command=view_products).grid(row=5, column=0, columnspan=10)
Button(products_frame, text="Update Product", command=update_product).grid(row=6, column=0, columnspan=10)
Button(products_frame, text="Delete Product", command=delete_product).grid(row=7, column=0, columnspan=10)

listbox_products = Listbox(products_frame, width=50)
listbox_products.grid(row=8, column=0, columnspan=10)

#Bind the listbox selection event to the function
listbox_products.bind('<<ListboxSelect>>', on_product_select)

#Logout Button
Button(products_frame, text="Logout", command=logout_user).grid(row=9, column=0, columnspan=2)

#Initialise the database
connect_db()

login_frame.pack(fill='both', expand=True)

root.mainloop()


