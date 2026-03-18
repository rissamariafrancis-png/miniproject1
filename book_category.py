import sqlite3

conn = sqlite3.connect('miniproject/Library Management/library.db')
cursor = conn.cursor()

# save book categoy begins

def add_books_category():
    print("-------------Save a new Category-------------")
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor()  
    cat_name = input("Enter category : ")
    admin_id = 1
    
    if cat_name:
        for i in cat_name:
            if i in '@#!$%^&*()_+/*-':
                print(f'Category should not contain {i}')
                return
            
    cursor.execute('''
                   INSERT INTO Book_Category(user_id,category)
                   VALUES (?,?)
                   ''',(admin_id,cat_name))
    
    conn.commit() 
    
# save book categoy ends



def view_book_category():
    print("-------------View All Categories-------------")
    conn = sqlite3.connect('miniproject/Library Management/library.db')
    cursor = conn.cursor()
    cursor.execute('''
                   SELECT * FROM Book_Category
                   ''')
    datas = cursor.fetchall()
    
    if not datas:
        print("---- NO CATEGORY LISTED ----")
    else:
        print(f' {len(datas)} Category Listed ')
    for i in datas:
        print(f"Id :-> {i[0]} , Name :-> {i[2]}") 
        
        


def specific_book_category():
    conn = sqlite3.connect('miniproject/Library Management/library.db')   
    cursor = conn.cursor()
    cname = input("Enter Catergory Name :-> ") 
    cursor.execute('''
                   SELECT * FROM Book_Category WHERE category LIKE ?
                   ''',(cname,)) 
    data = cursor.fetchone()
    
    if not data:
        print(" No Category Listed in this ID")
    else:
        print(" --------- Category Found ---------")     
        print(f' Id {data[0]} , category name {data[2]}')   

            

def update_book_category():
    conn = sqlite3.connect('miniproject/Library Management/library.db')   
    cursor = conn.cursor()
    cid = int(input("Enter Category id :-> "))
    cursor.execute('''
                   SELECT * FROM Book_Category WHERE id=?
                   ''',(cid,)) 
    data = cursor.fetchone()
    
    if not data:
        print(" No Category Listed in this ID")
    else:
        print(" --------- Category Found ---------")     
        print(f' Id {data[0]} , category name {data[2]}')  
        
    cat_name = input("Enter category Name :-> ")
    
    
    cursor.execute('''
                   UPDATE Book_Category SET category=? WHERE id = ?
                   ''',(cat_name,cid,))
    print("---- Category Updated -------- ")
    
    conn.commit() 


def del_book_category():
    conn = sqlite3.connect('miniproject/Library Management/library.db')
    cursor = conn.cursor()
    cid = int(input("Enter Category ID :-> "))
    
    choice = input('Are you sure to delete this Category y/n : ')
    
    if choice == 'y':
        
        cursor.execute('''
                       SELECT * FROM Books WHERE cat_id = ?
                       ''',(cid,))
        
        bookdata = cursor.fetchall()
        book_count = len(bookdata)
        
        if book_count==0:
            cursor.execute('''
                   DELETE FROM Book_Category WHERE id=?
                   ''',(cid,))
             
            print(f" Category  Deleted  ") 
        
        else: 
            print(f" Category cannot be deleted, it contains {book_count} books ")                    
          
        
    else:
        print(f" Category Not Deleted  ") 
    
    conn.commit()         
   


conn.close()



def menu():
    while True:
        
        print('+++++++++ Book Category Menu +++++++++ ')
        ch = int(input('Enter your choice \n 1. Save Category \n 2. List Category \n 3. View Category \n 4. Update Category \n 5. Delete Category \n 6. Exit \n'))
          
        if ch == 1:
            add_books_category()
        elif ch == 2:
            uid = view_book_category()
        elif ch == 3:
            uid = specific_book_category()  
        elif ch == 4:
            uid = update_book_category()     
        elif ch == 5:
            uid = del_book_category()        
        elif ch == 6:
            break        
        else:
            print('Not in choice ')
        print(' +++++++++++++++++++++++++++++++++++++++++++++ ')    


menu()
