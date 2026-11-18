import tkinter as tk
from tkinter import ttk
import sqlite3
conn=sqlite3.connect("shoes_store.db")
cursor=conn.cursor()
root=tk.Tk()
root.title('Shoes App Management')
root.geometry('900x600')
notebook=ttk.Notebook(root)
notebook.pack(fill='both',expand=True)
# create table if missing for sales
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    date TEXT,
    quantity INTEGER              
)
""")
conn.commit()
# create table if missing for products
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    category TEXT,
    price INTEGER,
    active INTEGER
)
""")
conn.commit()
#Insert Initial products if empty
initial_products=[
    ("Pegasus Nike","running", 145,1),
    ("Jordan Nike","basketball",180,1),
    ("Adizero","running",150,0),
    ("New Balance 574","casual",100,1),
    ("New Balance Ellipse","running",150,0),
    ("Air Force 1 Nike","casual",115,0),
    ("Adidas Samba","casual",100,1),
    ("Reebok Club 85","casual",85,0),
    ("Adidas Anthony Edwards","Basketball",130,0),
    ("Reebokk Float Zig Double","running",140,1)]
cursor.execute("SELECT COUNT(*) FROM products")
count = cursor.fetchone()[0]
if count == 0:
    cursor.executemany("""INSERT INTO  products (name, category, price,active) VALUES (?, ?, ?,?)""",initial_products)
    conn.commit()
#Insert Intital Sales if empty
Initial_sales=[
    (1,"04-18-2026",2),
    (2,"04-20-2026",3),
    (3,"04-21-2026",0),
    (4,"04-22-2026",4),
    (5,"04-29-2026",0),
    (6,"04-25-2026",0),
    (7,"04-18-2026",2),
    (8,"04-20-2026",0),
    (9,"04-21-2026",0),
    (10,"04-20-2026",4)
]
cursor.execute("SELECT COUNT(*) FROM sales")
count = cursor.fetchone()[0]
if count == 0:
    cursor.executemany("""INSERT INTO  sales (product_id, date, quantity) VALUES (?, ?,?)""",Initial_sales)
    conn.commit()
#Shoes tab
products_tab=ttk.Frame(notebook)
notebook.add(products_tab,text='PRODUCTS')
# Shoes Type left side
form=tk.Frame(products_tab)
form.pack(padx=20,pady=20,side='left')
table=tk.Frame(products_tab)
table.pack(padx=20,pady=20,side='right',fill='both',expand=True)
form_label=tk.Label(form,text='Shoes Type',font=('Arial',15))
form_label.grid(row=0,column=0,columnspan=2,sticky='n')
name_label=tk.Label(form,text='Name',font=('Arial',12))
name_label.grid(row=1,column=0,sticky='w')
name_entry=tk.Entry(form,width=15)
name_entry.grid(row=1,column=1)
category_label=tk.Label(form,text='Category',font=('Arial',12)).grid(row=2,column=0,sticky='w')
category_entry=tk.Entry(form,width=15)
category_entry.grid(row=2,column=1)
price_label=tk.Label(form,text='Price',font=('Arial',12)).grid(row=3,column=0,sticky='w')
price_entry=tk.Entry(form,width=15)
price_entry.grid(row=3,column=1)
search_label=tk.Label(form,text='Search',font=('Arial',12)).grid(row=4,column=0,sticky='w')
search_entry=tk.Entry(form,width=15)
search_entry.grid(row=4,column=1)
status_label=tk.Label(form,text='',font=('Arial',10),fg='red')
status_label.grid(row=5,column=0,sticky='w')
#button
btn_frame = tk.Frame(form)
btn_frame.grid(row=6, column=0, columnspan=2, pady=10)
add_btn=tk.Button(btn_frame,text='ADD',width=10)
add_btn.grid(row=0, column=0, padx=5)
update_btn=tk.Button(btn_frame,text='UPDATE',width=10)
update_btn.grid(row=0,column=1,padx=5)
delete_btn=tk.Button(btn_frame,text='DELETE',width=10)
delete_btn.grid(row=1,column=0,padx=5)
clear_btn=tk.Button(btn_frame,text='CLEAR',width=10)
clear_btn.grid(row=1,column=1,padx=5)
search_btn=tk.Button(btn_frame,text='SEARCH',width=20)
search_btn.grid(row=2,columnspan=2,padx=5)
copy_btn=tk.Button(btn_frame,text='COPY',width=20)
copy_btn.grid(row=3,columnspan=2,padx=5)
#BUTTON FUNCTION
def add_product():
    name = name_entry.get().strip()
    category = category_entry.get().strip()
    price = price_entry.get().strip()
    if not name or not category or not price:
        status_label.config(text='Please fill in the field',fg='red')
        return
    try:
        price=float(price)
    except ValueError:
        status_label.config(text='Price must be a number!',fg='red')
        return
    cursor.execute("INSERT INTO products (name, category, price,active) VALUES (?,?,?,?)",
                    (name, category, price,1))
    conn.commit()
    copy_product()
    clear_form()
    status_label.config(text=f'Added     :{name}, {category}, {price}')
def update_product():
    selected = tree_shoes.selection()
    if not selected:
        status_label.config(text='Pick an item to update!', fg='red')
        return
    product_id = tree_shoes.item(selected[0])['values'][0]
    name = name_entry.get().strip()
    category = category_entry.get().strip()
    price = price_entry.get().strip()
    if not name or not category or not price:
        status_label.config(text='Fill all fields', fg='red')
        return
    try:
        price = float(price)
    except ValueError:
        status_label.config(text='Price must be a number', fg='red')
        return
    cursor.execute("UPDATE products SET name=?, category=?, price=? WHERE id=?",
                   (name, category, price, product_id))
    conn.commit()
    copy_product()  
    status_label.config(text=f'Updated product ID {product_id}', fg='green')
def delete_product():
    selected=tree_shoes.selection()
    if not selected:
        status_label.config(text='Pick an item to delete',fg='red')
        return
    product_id=tree_shoes.item(selected[0])['values'][0]
    cursor.execute("DELETE FROM products WHERE id=?",(product_id,))
    conn.commit()
    copy_product()
    status_label.config(text=f'Deleted the row ID:{product_id} !', fg='green')
def clear_form():
    name_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)
    status_label.config(text='', fg='red')
def search_product():
    search_item=search_entry.get().strip()
    pattern=f"%{search_item}%"
    tree_shoes.delete(*tree_shoes.get_children())
    if not search_item:
        copy_product()
        return
    cursor.execute("SELECT * FROM products WHERE name LIKE? OR category LIKE ?",(pattern,pattern))
    rows=cursor.fetchall()
    if not rows:
        status_label.config(text='No matching product found', fg='red')
        return
    for row in rows:
        tree_shoes.insert("","end",values=row)
    status_label.config(text=f'Search for {search_item}',fg='green')
def copy_product():
    tree_shoes.delete(*tree_shoes.get_children())
    for row in cursor.execute("SELECT * FROM products"):
        tree_shoes.insert("", "end",values=row)
    status_label.config(text='Product loaded into form', fg='green')

add_btn.config(command=add_product)
update_btn.config(command=update_product)
delete_btn.config(command=delete_product)
clear_btn.config(command=clear_form)
search_btn.config(command=search_product)
copy_btn.config(command=copy_product)
# Table Left Side
form_table=tk.Label(table,text='Shoes Table',font=('Arial',15)).pack()
tree_shoes = ttk.Treeview(table,
    columns=("ID", "Name", "Category", "Price","Active"),
    show="headings")
for column in ("ID", "Name", "Category", "Price", "Active"):
    tree_shoes.heading(column, text=column)
    tree_shoes.column(column, width=100)
tree_shoes.pack(fill='both',expand=True)
#SALES TAB
sales_tab = ttk.Frame(notebook)
notebook.add(sales_tab, text='SALES')
sales_form=tk.Frame(sales_tab)
sales_form.pack(padx=20,pady=20,side='left')
#SALE FORM LEFT SIDE 
sales_label=tk.Label(sales_form,text='SALES FORM',font=('Arial',15))
sales_label.grid(row=0,column=0,columnspan=2,sticky='n')
product_id_label=tk.Label(sales_form,text='Product ID',font=('Arial',12))
product_id_label.grid(row=1,column=0,sticky='w')
product_id_entry = tk.Entry(sales_form, width=20)
product_id_entry.grid(row=1, column=1)
date_label=tk.Label(sales_form,text='Date M-D-Y',font=('Arial',12)).grid(row=2,column=0,sticky='w')
date_entry=tk.Entry(sales_form,width=20)
date_entry.grid(row=2,column=1)
quantity_label=tk.Label(sales_form,text='Quantity',font=('Arial',12)).grid(row=3,column=0,sticky='w')
quantity_entry=tk.Entry(sales_form,width=20)
quantity_entry.grid(row=3,column=1)
sales_status_label=tk.Label(sales_form,text='',font=('Arial',10),fg='red')
sales_status_label.grid(row=5,column=0,sticky='w')
#SALES BUTTON 
sales_btn_frame = tk.Frame(sales_form)
sales_btn_frame.grid(row=6, column=0, columnspan=2, pady=10)
add_sales_btn=tk.Button(sales_btn_frame,text='ADD SALE',width=10)
add_sales_btn.grid(row=0, column=0, padx=5)
clear_sales_btn=tk.Button(sales_btn_frame,text='CLEAR SALE',width=10)
clear_sales_btn.grid(row=1, column=0, padx=5)
def add_sale():
    product_id= product_id_entry.get().strip()
    date = date_entry.get().strip()
    quantity = quantity_entry.get().strip()
    if not product_id or not date or not quantity:
        sales_status_label.config(text='Please fill in all fields', fg='red')
        return
    try:
        product_id = int(product_id)
        quantity = int(quantity)
    except ValueError:
        sales_status_label.config(text='Product ID and Quantity must be numbers', fg='red')
        return
    cursor.execute(
        "INSERT INTO sales (product_id, date, quantity) VALUES (?,?,?)",
        (product_id, date, quantity))
    conn.commit()
    copy_sales()
    clear_sales()
    sales_status_label.config(text=f"{product_id}, {date}, {quantity}, updated!",fg='green')
def copy_sales():
    tree_sales.delete(*tree_sales.get_children())
    for row in cursor.execute("SELECT * FROM sales"):
        tree_sales.insert("", "end",values=row)
def clear_sales():
    product_id_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    sales_status_label.config(text='', fg='red')
add_sales_btn.config(command=add_sale)
clear_sales_btn.config(command=clear_sales)
#SALES TABLE RIGHT SIDE 
sales_table=tk.Frame(sales_tab)
sales_table.pack(padx=20,pady=20,side='right',fill='both',expand=True)
sales_table_label=tk.Label(sales_table,text='Sales Table',font=('Arial',15)).pack()
tree_sales = ttk.Treeview(sales_table,
    columns=("ID", "Product ID", "Date", "Quantity"),
    show="headings")
for column in ("ID", "Product ID", "Date", "Quantity"):
    tree_sales.heading(column, text=column)
    tree_sales.column(column, width=100)
tree_sales.pack(fill='both',expand=True)
#REPORT TAB
copy_sales()
copy_product()
tk.mainloop()
