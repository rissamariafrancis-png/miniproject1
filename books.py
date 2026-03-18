import sqlite3


conn = sqlite3.connect('miniproject/Library Management/library.db')
cursor = conn.cursor()


def add_books():
    print("-------------Save a new Book-------------")
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor()  
    cat_id = int(input("Enter Category ID : "))
    admin_id = 1
    bname  = input("Enter Book Name : ")
    baname  = input("Enter Book Author Name : ")
    bdesc  = input("Enter Book Description in between 500 chars : ")
    bcopy = int(input("Enter Book number of copies : "))
    
    if bname:
        for i in bname:
            if i in '@#!$%^&*()_+/*':
                print(f'Book should not contain {i}')
                return
    if len(bdesc) > 500 :
        print('Book Description should not exceed more than 500 chars')
        return  
    if bcopy <= 0 :
        print('Book Copy numbers should be more than 1 ')
        return       
            
    cursor.execute('''
                   INSERT INTO Books(user_id,cat_id,name,author_name,book_desc,book_cppy)
                   VALUES (?,?,?,?,?,?)
                   ''',(admin_id,cat_id,bname,baname,bdesc,bcopy))
    
    conn.commit() 

def view_book():
    print("-------------View All Books-------------")
    conn = sqlite3.connect('miniproject/Library Management/library.db')
    cursor = conn.cursor()
    cursor.execute('''
                   SELECT * FROM Books
                   ''')
    datas = cursor.fetchall()
    
    if not datas:
        print("---- NO BOOK LISTED ----")
    else:
        print(f' {len(datas)} Books Listed ')
    for i in datas:
        print(f"Id :-> {i[0]} , Name :-> {i[3]}") 
        
        


def specific_book():
    conn = sqlite3.connect('miniproject/Library Management/library.db')   
    cursor = conn.cursor()
    
    bname = input("Enter book name :-> ")  
    cursor.execute('''
                   SELECT * FROM Books WHERE name LIKE ?
                   ''',(bname,)) 
    data = cursor.fetchone()
    
    if not data:
        print(" No Book Listed in this ID")
    else:
        print(" --------- Book Found ---------")     
        print(f' Id {data[0]} , book name {data[3]}, author {data[4]}')   


def specific_cat_book():
    conn = sqlite3.connect('miniproject/Library Management/library.db')   
    cursor = conn.cursor()
    
    cname = input("Enter Category name :-> ")  
    cursor.execute('''
                   SELECT * FROM Book_Category WHERE category LIKE ?
                   ''',(cname,)) 
    data = cursor.fetchone()
    
    
    cid = data[0]
    cursor.execute('''
                   SELECT * FROM Books WHERE cat_id=?
                   ''',(cid,)) 
    datas = cursor.fetchall()
    
    if not datas:
        print("---- NO BOOK LISTED ----")
    else:
        print(f' {len(datas)} Books Listed under ',cname)
        print("--------------------------------------------")
    for i in datas:
        print(f"{i[3]}")    

            

def update_book():
    conn = sqlite3.connect('miniproject/Library Management/library.db')   
    cursor = conn.cursor()
    bid = int(input("Enter Book id :-> "))
    cursor.execute('''
                   SELECT * FROM Books WHERE id=?
                   ''',(bid,)) 
    data = cursor.fetchone()
    
    if not data:
        print(" No Book Listed in this id ")
    else:
        print(" --------- Book Found ---------")     
        print(f' Id {data[0]} , Book name -> {data[3]}, author ->  {data[4]}, description ->  {data[5]}, copy ->  {data[6]}')  
        
    
    bname  = input("Enter Book Name : ")
    baname  = input("Enter Book Author Name : ")
    bdesc  = input("Enter Book Description in between 500 chars : ")
    bcopy = int(input("Enter Book number of copies : "))
    
    if bname:
        for i in bname:
            if i in '@#!$%^&*()_+/*':
                print(f'Book should not contain {i}')
                return
    if len(bdesc) > 500 :
        print('Book Description should not exceed more than 500 chars')
        return  
    if bcopy <= 0 :
        print('Book Copy numbers should be more than 1 ')
        return       
    
    cursor.execute('''
                   UPDATE Books SET name=?,author_name=?,book_desc=?,book_cppy=? WHERE id = ?
                   ''',(bname,baname,bdesc,bcopy,bid))
    print("---- Book details Updated -------- ")
    
    conn.commit() 



conn.close()



def menu1():
    while True:
        
        print('+++++++++ Book Category Menu +++++++++ ')
        ch = int(input('Enter your choice \n 1. Save Book \n 2. List Books \n 3. View Book \n 4. View Book in a Category \n 5. Update Book \n 6.  Exit \n'))
          
        if ch == 1:
            add_books()
        elif ch == 2:
            uid = view_book()
        elif ch == 3:
            uid = specific_book()  
        elif ch == 4:
            uid = specific_cat_book()  
        elif ch == 5:
            uid = update_book()     
        elif ch == 6:
            break        
        else:
            print('Not in choice ')
        print(' +++++++++++++++++++++++++++++++++++++++++++++ ')    


menu1()
