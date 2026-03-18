import sqlite3
import datetime


from datetime import datetime

# for error handling
class Roleerror(Exception):
    pass

class Loginerror(Exception):
    pass

class Bookerror(Exception):
    pass

conn = sqlite3.connect('miniproject/Library Management/library.db')
cursor = conn.cursor()  
     

def registeruser():
    print("-------------Register a new user-------------")
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor()  
    name  = input("Enter Your Name : ") 
    uname = input("Enter Your User Name : ") 
    upwd  = input("Enter Your Password : ")
    join_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status  = 'Active'    
    role = int(input('If Admin pls enter 1 or if a member pls enter 2 : '))
    
    
    if len(uname) > 20 :
        print('Username should not exceed more than 20 chars')
        return
    if upwd:
        for i in upwd:
            if i in '@#!$%^&*()':
                print(f'Password should not contain {i}')
                return
    if role>2 or role<1:
        print("Enter a valid choice ")    
    
    
    cursor.execute('''
                   INSERT INTO Users(name,username,password,joining_date,status,role)
                   VALUES (?,?,?,?,?,?)
                   ''',(name,uname,upwd,join_datetime,status,role))  
    
    conn.commit() 
    
    
def loginuser():
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- Login User -----------------')
    uname = input('Enter UserName : ').strip()
    upwd  = input('Enter Password : ').strip()
    
    cursor.execute('''
                   SELECT id,role FROM Users WHERE username=? AND password=?
                   ''',(uname,upwd))
    user = cursor.fetchone()
    
    if user:
        print('******* Login Sucessful *******')    
        return user[0],user[1]  
    
    else:
        raise(Loginerror('### Invalid Credentials ###'))
        


def list_books():
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- List Books -----------------')
    
    cursor.execute('''
                   SELECT * FROM Books
                   ''')
    datas = cursor.fetchall()
    
    if not datas:
        print("---- NO BOOK LISTED ----")
    else:
        print(f' {len(datas)} Books Listed ')
    for i in datas:
        print(f"\n {i[3]} , number of cpoies {i[6]} ") 
    print('----------------------------')
    

def request_book(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- Request Book -----------------')
    logid   = uid[0]
    logrole = uid[1]  
    if logrole == 2:
        bname = input("Enter Book Name :-> ")
    
        cursor.execute('''
                        SELECT id FROM Books WHERE name LIKE ?
                        ''',(bname,))
            
        udata = cursor.fetchone()
        bid = udata[0]
        
        requested_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status  = 'Requested'
            
        cursor.execute('''
                        
                        INSERT INTO Books_Requested(m_id,book_id,requested_date,status)
                        VALUES(?,?,?,?)
                        
                        ''',(logid,bid,requested_date,status))
        
            
        print(f" --------- {bname} Book requested ---------")     
            
        conn.commit()
    else:
        raise(Roleerror(' Access for members only')) 
    
    
def requested_book_list(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- Requested Book List -----------------',uid)
    logid   = uid[0]
    logrole = uid[1]  
    if logrole == 1:
        
        cursor.execute('''
                        SELECT * FROM Books_Requested
                        ''')
            
        rdata = cursor.fetchall()        
        
        if not rdata:
            print("---- NO BOOK REQUESTED ----")        
        else:
            print(f' {len(rdata)} Books Listed ')
        for i in rdata:
              cursor.execute('''
                        SELECT name FROM Books WHERE id= ?
                        ''',(i[2],))
            
              udata = cursor.fetchone()
              bname = udata[0]
              
              cursor.execute('''
                        SELECT name FROM Users WHERE id= ?
                        ''',(i[1],))
            
              mdata = cursor.fetchone()
              mname = mdata[0]
              
              print(f" --------- {bname}, requested by {mname} ---------")    
      
          
    else:
        raise(Roleerror(' Access for admin only'))     
        
        
def issue_book(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- Book Issue -----------------')
    logid   = uid[0]
    logrole = uid[1]
    
    if logrole == 1:
        memuser = input("Enter Member Name :-> ")
    
        cursor.execute('''
                        SELECT id FROM Users WHERE name LIKE ?
                        ''',(memuser,))
            
        udata = cursor.fetchone()
        mid = udata[0]
            
        bname   = input("Enter Book Name :-> ")
        cursor.execute('''
                        SELECT id,book_cppy FROM Books WHERE name LIKE ?
                        ''',(bname,))
            
        bdata = cursor.fetchone()
        bid  = bdata[0]
        bcopy = bdata[1]
        newcopy = bcopy - 1
            
        issued_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status  = 'Issued'
            
        cursor.execute('''
                        
                        INSERT INTO Books_Issued(m_id,book_id,issued_date,status)
                        VALUES(?,?,?,?)
                        
                        ''',(mid,bid,issued_date,status))
            
        cursor.execute('''
                        
                        UPDATE Books SET book_cppy=? WHERE id = ?                 
                        ''',(newcopy,bid))
            
        print(" --------- Book Issued, Please return after 3 days else will be fined of 10 rupees ---------")     
            
        conn.commit()
    else:
        raise(Roleerror(' Access for admin only')) 
            
   
def book_return(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor() 
    print('----------- Return Book -----------------') 
    logid   = uid[0]
    logrole = uid[1]
    if logrole == 2:
                       
        memuser = input("Enter Member Name :-> ")      
        cursor.execute('''
                    SELECT id FROM Users WHERE name LIKE ?
                    ''',(memuser,))
        
        udata = cursor.fetchone()
        mid = udata[0]
        
        bname   = input("Enter Book Name :-> ")
        cursor.execute('''
                    SELECT id,book_cppy FROM Books WHERE name LIKE ?
                    ''',(bname,))
        
        bdata = cursor.fetchone()
        bid  = bdata[0]
        bcopy = bdata[1]
        newcopy = bcopy + 1
        
        cursor.execute('''
                       SELECT * FROM Books_Issued WHERE m_id=? and book_id=? and status=?
                       ''',(mid,bid,'Issued',))
        
        bis = cursor.fetchone()
        
        iid = bis[0]
        
        if len(bis) > 0:
            
            return_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status  = 'Returned'
            
            
            cursor.execute('''
                        
                        UPDATE Books_Issued SET return_date=?,status=? WHERE id=?
                        ''',(return_date,status,bis[0],))
            
            cursor.execute('''
                        
                        UPDATE Books SET book_cppy=? WHERE id = ?                 
                        ''',(newcopy,bid))
            
            print(" --------- Book Returned ---------")     
            
            conn.commit()
        
        else:
            raise(Bookerror(' No such book requested by this member '))         
    else:
        raise(Roleerror(' Access for Members only'))    
    
      

def my_books(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db') 
    cursor = conn.cursor()     
    logid   = uid[0]
    logrole = uid[1]
    
    if logrole == 2:
        
        cursor.execute('''
                        SELECT name FROM Users WHERE id= ?
                        ''',(logid,))
            
        mdata = cursor.fetchone()
        mname = mdata[0]
        print(f'-----------  Books List of {mname}  -----------------') 
        cursor.execute('''
                       SELECT * FROM Books_Issued WHERE m_id=?
                       ''',(logid,))
        
        bis = cursor.fetchall()
        
        if len(bis) > 0:
            if not bis:
                print("---- NO BOOK LISTED ----")
            else:
                print(f' {len(bis)} Books Listed ')
            for i in bis:
                cursor.execute('''
                        SELECT name FROM Books WHERE id= ?
                        ''',(i[2],))
            
                udata = cursor.fetchone()
                bname = udata[0]
              
                cursor.execute('''
                        SELECT name FROM Users WHERE id= ?
                        ''',(i[1],))
            
                mdata = cursor.fetchone()
                mname = mdata[0]
              
                print(f" --------- {bname} ---------")   
        

def fine_books(uid):
    conn = sqlite3.connect('miniproject/Library Management/library.db')  
    cursor = conn.cursor()     
    logid   = uid[0]
    logrole = uid[1]
    print(f'----------- Issued book list -----------------') 
    if logrole == 1:
        cr_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        newfine  = 0
        bookfien = cursor.execute('''
                       SELECT * FROM Books_Issued WHERE status=?
                       ''',('Issued',))
        
        bookfien_dt = bookfien.fetchall()
        
        if not bookfien_dt:
            raise(Bookerror(" No Book Issued "))
        else:
            print(f" {len(bookfien_dt)} books issued ")
        for i in  bookfien_dt:            
            if cr_datetime > i[4]:
                fine = i[3]
                newfine = int(fine) + 10            
                cursor.execute('''                        
                           UPDATE Books_Issued SET fine=?  WHERE status=?                     
                        ''',(newfine,'Issued',))
                conn.commit()
                print(f'----------- Fine added  -----------------') 
            else:
                raise(Bookerror(" No Fine "))
                    
   



def main():
    while True:
        print('Welcome to User Login')
        print('+++++++++ User Menu +++++++++ ')
        ch = int(input('Enter your choice \n 1. User Registration \n 2. User Login \n 3. Exit \n'))
          
        if ch == 1:
            registeruser()
        elif ch == 2:
            uid = loginuser()
            main1(uid)               
        elif ch == 3:
            break        
        else:
            print('Not in choice ')
        print(' +++++++++++++++++++++++++++ ')    
            
def main1(uid):
    while True:
        print('Welcome to Library Management')
        z = int(input('Enter what do yo want \n 1. List Books \n 2. Request Book \n 3. Requested Book List \n 4. My Books \n  5. Issue Book \n  6. Return Book \n 7. Fine On Books \n 8. Exit \n'))
        if z == 1:
            list_books()
        elif z == 2 and uid[1]==2:
            request_book(uid) 
        elif z == 3 and uid[1]==1:
            requested_book_list(uid) 
        elif z == 4 and uid[1]==2:
            my_books(uid)    
        elif z == 5 and uid[1]==1:
            issue_book(uid)
        elif z == 6 and uid[1]==2:
            book_return(uid)   
        elif z == 7 and uid[1]==1:
            fine_books(uid)   
        elif z == 8:
            break 
        else:
            print('Not in choice ')
            
main()            