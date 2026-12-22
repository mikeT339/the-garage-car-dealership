import mysql.connector
from datetime import datetime

def signup():# Registering a new user
    crsobj.execute("Select user_id from users ORDER BY CAST(SUBSTRING_INDEX(user_id, '_', -1) AS UNSIGNED) DESC")# Allows sorting of records by numerical suffix of user id 
    x=crsobj.fetchone()[0]
    user_id='U_'+str(int(x[2:])+1)
    user_type='User'
    name=input("Enter name : ").strip()
    ph=input("Enter phone no. : ").strip()
    while True:# Ensuring that the phone number entered is not duplicate
        crsobj.execute("Select phone from users")
        data=crsobj.fetchall()
        for i in data:
            if i[0]==ph:
                print("User with this phone no. already exists")
                ph=input("Enter phone no. : ").strip()
                break
        else:
            break       
    em=input("Enter email id : ").strip().lower()
    while True:# Ensuring that the email entered is not duplicate
        crsobj.execute("Select email from users")
        data=crsobj.fetchall()
        for i in data:
            if i[0]==em:
                print("User with this email already exists")
                em=input("Enter email : ").strip().lower()
                break     
        else:
            break
    pl=input("Enter place : ").strip()
    print("Password should contain at least one lowercase character, one uppercase character,one special character and one number, no spaces, and should be between 8 and 15 characters")
    pw=input("Enter password : ").strip()
    while True:# Ensuring that the password meets the given requirements
        c1=c2=c3=c4=c5=0
        for i in pw:
            if i.isdigit():
                c1+=1
            elif i.isupper():
                c2+=1
            elif i.islower():
                c3+=1
            elif i.isspace():
                c4+=1
            else:
                c5+=1
        if c1<1:
            print("Password should contain at least one digit")
        if c2<1:
            print("Password should contain at least one uppercase character")
        if c3<1:
            print("Password should contain at least one lowercase character")
        if c4>0:
            print("Password should contain no spaces")
        if c5<1:
            print("Password should contain at least one special character")
        if len(pw)<8 or len(pw)>15:
            print('Password should be between 8 and 15 characters')
        if c1<1 or c2<1 or c3<1 or c4>0 or c5<1 or len(pw)<8 or len(pw)>15:
            pw=input("Enter new password : ")
        else:
            break
    crsobj.execute("Insert into users values(%s,%s,%s,%s,%s,%s,%s)",(user_id,user_type,name,ph,em,pl,pw))
    cobj.commit()
    print("Sign Up complete")
    
def search():# Searching for a car in the cars table
    brand=input('Enter name of brand: ').strip()
    model=input('Enter name of model: ').strip()
    crsobj.execute("Select * from cars where brand = %s and model = %s",(brand,model))
    x=crsobj.fetchone()
    if x==None:
        print('Car not found')
    else:
        print(x)
        
def brand():# Filtering cars in the cars table based on user inputted car brand
    brand=input('Enter name of brand: ').strip()
    crsobj.execute("Select * from cars where brand = %s ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC",(brand,))
    x=crsobj.fetchall()
    if x==[]:
        print('Brand not found')
    else:
        for i in x:
            print(i)
            
def price_range():# Filtering cars in the cars table based on pre-defined or user-defined (choice 4) price range
    print('1. Affordable','2. Mid-range','3. Luxury','4. Custom',sep='\n')
    ch=int(input('Enter your choice (1/2/3/4): '))
    if ch==1:
        crsobj.execute("Select * from cars where price_range = 'Affordable' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==2:
        crsobj.execute("Select * from cars where price_range = 'Mid-range' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==3:
        crsobj.execute("Select * from cars where price_range = 'Luxury' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==4:
        min_price=int(input('Enter minimum price: '))
        max_price=int(input('Enter maximum price: '))
        crsobj.execute("Select * from cars where price>=%s and price<=%s ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC",(min_price,max_price))
        x=crsobj.fetchall()
        if x==[]:
            print('No cars found in this price range')
        else:
            for i in x:
                print(i)
    else:
        print('Invalid option')
        
def fuel_type():# Filtering cars in the cars table based on fuel type
    print('1. Petrol','2. Diesel','3. Electric',sep='\n')
    ch=int(input('Enter your choice (1/2/3): '))
    if ch==1:
        crsobj.execute("Select * from cars where fuel_type = 'Petrol' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==2:
        crsobj.execute("Select * from cars where fuel_type = 'Diesel' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==3:
        crsobj.execute("Select * from cars where fuel_type = 'Electric' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    else:
        print('Invalid option')
        
def transmission():# Filtering cars in the cars table based on transmission
    print('1. Manual','2. Automatic',sep='\n')
    ch=int(input('Enter your choice (1/2): '))
    if ch==1:
        crsobj.execute("Select * from cars where transmission='Manual' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==2:
        crsobj.execute("Select * from cars where transmission='Automatic' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    else:
        print('Invalid option')
        
def category():# Filtering cars in the cars table based on pre-defined category
    print('1. Hatchback','2. SUV','3. Sedan','4. Sports',sep='\n')
    ch=int(input('Enter your choice (1/2/3/4): '))
    if ch==1:
        crsobj.execute("Select * from cars where category = 'Hatchback' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==2:
        crsobj.execute("Select * from cars where category = 'SUV' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==3:
        crsobj.execute("Select * from cars where category = 'Sedan' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
            print(i)
    elif ch==4:
        crsobj.execute("Select * from cars where category = 'Sports' ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
        x=crsobj.fetchall()
        for i in x:
                print(i)
    else:
        print('Invalid option')
        
def stock_status():# Filtering cars in the cars table based on stock status
    crsobj.execute("Select brand,model,quantity,stock_status from cars ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
    x=crsobj.fetchall()
    for i in x:
        print(i)
        
def order_by_mileage():# Ordering petrol and diesel cars based on mileage (in km/L) in descending order
    crsobj.execute("Select * from cars where fuel_type in ('Petrol','Diesel') order by mileage_kmpl desc")
    x=crsobj.fetchall()
    for i in x:
         print(i)
         
def order_by_range():# Ordering electric cars based on range (in km) in descending order
    crsobj.execute("Select * from cars where fuel_type = 'Electric' order by range_km desc ")
    x=crsobj.fetchall()
    for i in x:
         print(i)
    
def payment_process(car, brand, model, car_id, type_of_transaction, price, d):# Carrying out the payment process for buying or renting a car
    crsobj.execute("SELECT txn_id FROM transactions ORDER BY CAST(SUBSTRING_INDEX(txn_id, '_', -1) AS UNSIGNED) DESC LIMIT 1;")
    a=crsobj.fetchone()[0]
    txn_id=a[:2]+str(int(a[2:])+1)
    txn_date=datetime.now().strftime("%Y-%m-%d")
    o=0
    while o==0:
        print('How do you want to pay?')
        print('1. UPI')
        print('2. Debit Card')
        print('3. Credit Card')
        print('4. Net Banking')
        print('5. Cash')
        print('6. Cancelling order')
        c=int(input('Enter your choice: '))
        if c==1:
            g_upi='thegarage@upi'
            u_upi=input('Enter your upi id: ').strip()
            z=input('Confirm order(Y/N)?: ')
            if z in 'nN':
                    continue
            else:
                    o=1
            payment_mode='UPI'
            payment_status='Paid'
        elif c==2:
              while True:
                  card_dig = input("Enter last 4 digits of your debit card: ").strip()
                  if len(card_dig) == 4 and card_dig.isdigit():
                        break
                  else:  
                      print("Invalid input. Enter exactly 4 numeric digits.")
              z=input('Confirm order(Y/N)?: ')
              if z in 'nN':
                        continue
              else:
                        o=1
              payment_mode='Debit Card'
              payment_status='Paid'
        elif c==3:
              while True:
                  card_dig = input("Enter last 4 digits of your credit card: ").strip()
                  if len(card_dig) == 4 and card_dig.isdigit():
                        break
                  else:  
                      print("Invalid input. Enter exactly 4 numeric digits.")
              z=input('Confirm order(Y/N)?: ')
              if z in 'nN':
                        continue
              else:
                        o=1
              payment_mode='Credit Card'
              payment_status='Paid'
        elif c==4:
            print('1. SBI', '2. HDFC', '3. ICICI', '4. Axis',sep='\n')
            q=0
            while q==0:
                ch=int(input('Enter your choice: '))
                if ch==1:
                    bank='SBI'
                    q=1
                if ch==2:
                    bank='HDFC'
                    q=1
                if ch==3:
                    bank='ICICI'
                    q=1
                if ch==4:
                    bank='Axis'
                    q=1
                else:
                    print('Invalid option')
            z=input('Confirm order(Y/N)?: ')
            if z in 'nN':
                    continue
            else:
                    o=1
            payment_mode='Net Banking'
            payment_status='Paid'
        elif c==5:
            print('Payment will be settled on pickup')
            z=input('Confirm order(Y/N)?: ')
            if z in 'nN':
                    continue
            else:
                    o=1
            payment_mode='Cash'
            payment_status='Pending'
        elif c==6:
            print('Cancelling order...')
            o=1
        else:
            print('Invalid option')
    if c!=6:
        if c!=5:
            crsobj.execute('select * from transactions where payment_ref is not null')
            x=crsobj.fetchall()
            payment_ref='REF'+str(len(x)+1)
        else:
           payment_ref=None
        # Printing transaction receipt
        print('\n')
        print('THE GARAGE')
        print('Transaction id: ',txn_id)
        print('Date: ',txn_date)
        crsobj.execute("Select name from users where email=%s",(em,))
        nm=crsobj.fetchone()[0]
        print('Name: ',nm)
        print('Model: ',model)
        print('Car: ',car)
        print('Transaction type: ',type_of_transaction)
        print('Price: ',price)
        print('Payment mode: ',payment_mode)
        if payment_mode=='Net Banking':
            print('Bank: ',bank)
        print('Payment status: ',payment_status)
        print('Payment reference: ',payment_ref)
        print('\n')
        crsobj.execute('Insert into transactions values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',(txn_id,car_id,user_id,type_of_transaction,txn_date,price,d,payment_mode,payment_status,payment_ref))
        cobj.commit()
        print('Purchase Successful')
        print('Thank you for buying from The Garage')
        crsobj.execute('UPDATE cars set quantity=quantity-1 where car_id=%s',(car_id,))
        cobj.commit()
        crsobj.execute('UPDATE cars set stock_status="Out of Stock" where quantity=0')
        cobj.commit()
        
def past_transactions():# Allows users to revisit their past transactions
    crsobj.execute("Select * from transactions where user_id=%s ORDER BY CAST(SUBSTRING_INDEX(txn_id, '_', -1) AS UNSIGNED) ASC",(user_id,))
    x=crsobj.fetchall()
    for i in x:
        print(i)
        
def buy():# Buying a car
    car=input('Enter name of car you want to buy: ').strip()
    brand=car.split()[0]
    model=' '.join(car.split()[1:])
    crsobj.execute("Select * from cars where brand = %s and model = %s",(brand,model))
    x=crsobj.fetchone()
    if x==None:
        print(car,' is not available')
    else:
        if x[-1]=='Out of Stock':
            print('Car is out of stock')
        else:
            d=None
            price=x[5]
            print('Price = ',price)
            car_id=x[0]
            type_of_transaction='Buy'
            payment_process(car, brand, model, car_id, type_of_transaction, price, d)
            
def rent():# Renting a car
    car=input('Enter name of car you want to rent: ').strip()
    brand=car.split()[0]
    model=' '.join(car.split()[1:])
    crsobj.execute("Select * from cars where brand = %s and model = %s",(brand,model))
    x=crsobj.fetchone()
    if x==None:
        print(car,' is not available')
    else:
        if x[-1]=='Out of Stock':
            print('Car is out of stock')
        else:
            d=int(input('Enter number of days you want to rent the car for: '))
            price=x[-3]*d
            print('Price = ',price)
            car_id=x[0]
            type_of_transaction='Rent'
            payment_process(car, brand, model, car_id, type_of_transaction, price, d)
            
def users_table():# Allows admin to view and update the users table
    while True:
        print("1. Display users table","2. Update details of a user","3. Exit",sep="\n")
        c = int(input("Enter choice(1/2/3): "))
        if c==1:
            crsobj.execute("Select * from users ORDER BY CAST(SUBSTRING_INDEX(user_id, '_', -1) AS UNSIGNED) ASC")
            y=crsobj.fetchall()
            for i in y:
                print(i)            
        elif c == 2:
            ID = input("Enter the id of user that is to be updated: ")
            crsobj.execute('SELECT user_id FROM USERS')
            data = crsobj.fetchall()
            for i in data:
                if i[0] == ID:
                   user_type = input("Enter user type: ")
                   name = input("Enter name: ")
                   phone = input("Enter phone number: ")
                   email = input("Enter email: ")
                   place = input("Enter place: ")
                   password = input("Enter password: ")
                   crsobj.execute("UPDATE USERS SET user_type = %s,name = %s, phone = %s,email = %s,place = %s, password = %s WHERE user_id=%s",(user_type,name,phone,email,place,password,ID))
                   cobj.commit()
                   print("Updation succesful!")
                   break
            else:
                print("User Id doesn't exist")
        elif c == 3:
            break
        else:
            print("invalid choice")
            
def cars_table():# Allows admin to view cars table, add and update records in it, or to change the quantity of a car
  while True:
    print("1. Display cars table","2. Add a record","3. Update a record","4. Change quantity of car","5. Exit",sep = '\n')
    c = int(input("Enter choice(1/2/3/4/5): "))
    if c == 1:
            crsobj.execute("Select * from cars ORDER BY CAST(SUBSTRING_INDEX(car_id, '_', -1) AS UNSIGNED) ASC")
            y=crsobj.fetchall()
            for i in y:
                print(i)
    elif c == 2:
        car_id = input("Enter car ID: ")
        brand = input("Enter brand: ")
        model = input("Enter model: ")
        category = input("Enter category: ")
        year = int(input("Enter year: "))
        price = int(input("Enter price: "))
        price_range = input("Enter price range: ")
        fuel_type  = input("Enter fuel type: ")
        if fuel_type == 'Electric':
            mileage_kmpl = None
            range_km = int(input("Enter range: "))
        else:
            mileage_kmpl = float(input("Enter mileage: "))
            range_km = None
        transmission = input("Enter transmission: ")
        quantity=int(input('Enter quantity: '))
        if quantity==0:
            stock_status = 'Out of Stock'
        else:
            stock_status = 'In Stock'
        rent_per_day = int(input(" Enter rent per day: "))
        crsobj.execute("INSERT INTO CARS VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(car_id,brand,model,category,year,price,price_range,fuel_type,mileage_kmpl,range_km,transmission,rent_per_day,quantity,stock_status))  
        cobj.commit()
    elif c == 3:
        car_id = input("Enter car ID of car to be updated: ")
        brand = input("Enter brand: ")
        model = input("Enter model: ")
        category = input("Enter category: ")
        year = int(input("Enter year: "))
        price = int(input("Enter price: "))
        price_range = input("Enter price range: ")
        fuel_type  = input("Enter fuel type: ")
        if fuel_type == 'Electric':
            mileage_kmpl = None
            range_km = int(input("Enter range: "))
        else:
            mileage_kmpl = float(input("Enter mileage: "))
            range_km = None
        transmission = input("Enter transmission: ")
        quantity=int(input('Enter quantity: '))
        if quantity==0:
            stock_status = 'Out of Stock'
        else:
            stock_status = 'In Stock'
        rent_per_day = int(input(" Enter rent per day: "))
        crsobj.execute("UPDATE CARS SET brand = %s, model = %s, category = %s , year = %s, price = %s , price_range=%s, fuel_type = %s, mileage_kmpl = %s, range_km= %s, transmission = %s, rent_per_day = %s, quantity=%s, stock_status = %s WHERE car_id = %s",(brand,model,category,year,price,price_range,fuel_type,mileage_kmpl,range_km,transmission,rent_per_day,quantity,stock_status,car_id))  
        cobj.commit()
    elif c == 4:
        car_id = input("Enter car ID of stock status to be updated: ")
        quantity=int(input('Enter quantity: '))
        if quantity==0:
            stock_status = 'Out of Stock'
        else:
            stock_status = 'In Stock'
        crsobj.execute("UPDATE CARS SET quantity= %s, stock_status= %s WHERE car_id = %s",(quantity, stock_status, car_id))
        cobj.commit()
    elif c == 5:
        break
    else:
        print("Invalid Choice")

def transactions_table():# Allows admim to view transaction table and change the status of pending payments to 'paid'
    while True:
        print("1. Display transactions table")
        print("2. Change transaction status of a cash transaction from pending to paid ")
        print("3. Exit")
        c = int(input("Enter choice(1/2/3): "))
        if c==1:
         crsobj.execute('Select * from transactions')
         y=crsobj.fetchone()
         while y!= None:
             l=[]
             for i in y:
                 if i==y[4]:
                     l.append(y[4].strftime("%Y/%m/%d"))
                 else:
                     l.append(i)
             print(l)
             y=crsobj.fetchone()
        elif c==2:
            crsobj.execute("Select * from transactions where payment_mode='Cash' ORDER BY CAST(SUBSTRING_INDEX(txn_id, '_', -1) AS UNSIGNED) ASC")
            y=crsobj.fetchone()
            while y!= None:
             l=[]
             for i in y:
                 if i==y[4]:
                     l.append(y[4].strftime("%Y/%m/%d"))
                 else:
                     l.append(i)
             print(l)
             y=crsobj.fetchone()
            txn_id=input('Enter transaction id of a transaction whose status is completed: ')
            crsobj.execute("UPDATE TRANSACTIONS SET payment_status='Paid' WHERE txn_id=%s",(txn_id,))
            cobj.commit()
        elif c == 3:
            break
        else:
            print("Invalid Choice")
            
def user():# User Interface
    while True:
        print('1. Display all cars','2. Search for a car','3. Filter cars based on brand','4. Filter cars based on price range','5. Filter cars based on category','6. Filter cars based on fuel type','7. Filter cars based on transmission','8. Filter cars based on stock status','9. Filter petrol and diesel cars based on mileage','10. Filter electric cars based on range','11. Buy a car','12. Rent a car','13. View your past transactions','14. Log out',sep='\n')
        c=int(input('Enter your choice(1/2/3/4/5/6/7/8/9/10/11/12/13/14): '))
        if c==1:
            crsobj.execute('Select * from cars')
            y=crsobj.fetchall()
            for i in y:
                print(i)            
        elif c==2:
            search()
        elif c==3:
            brand()
        elif c==4:
            price_range()
        elif c==5:
            category()
        elif c==6:
            fuel_type()
        elif c==7:
            transmission()
        elif c==8:
            stock_status()
        elif c==9:
            order_by_mileage()
        elif c==10:
            order_by_range()
        elif c==11:
            buy()
        elif c==12:
            rent()
        elif c==13:
            past_transactions()
        elif c==14:
            crsobj.execute("Select name from users where email=%s",(em,))
            nm=crsobj.fetchone()
            print('Thank you for visiting The Garage, ',nm[0])
            print('Logging out...')
            break
        else:
            print('Invalid option')
            
def admin():# Admin Interface
    while True:
        print('1. Use Users table','2. Use Cars table','3. Use Transactions table','4. Log out',sep='\n')
        c=int(input('Enter your choice(1/2/3/4): '))
        if c==1:
            users_table()
        elif c==2:
            cars_table()
        elif c==3:
            transactions_table()
        elif c==4:
            print('Logging out')
            break
        else:
            print('Invalid option')
            
def login():# Logging in a registered user and then opening the user or admin interface based on the type of logged in user
    global user_id
    global em
    em=input("Enter email : ").strip().lower()
    while True:
        crsobj.execute("Select * from users ")
        data=crsobj.fetchall()
        for i in data:
            if i[4]==em:
                break
        else:
            print("Email not found")
            em=input("Enter email : ").strip().lower()
            continue
        break
    pw=input("Enter password : ")
    crsobj.execute("Select password from users where email=%s",(em,))
    password=crsobj.fetchone()
    while password[0]!=pw:
                print("Incorrect password")
                pw=input("Enter password : ")
    crsobj.execute("Select name from users where email=%s",(em,))
    x=crsobj.fetchall()
    name=x[0][0]
    print('Welcome to The Garage,',name)
    crsobj.execute("Select user_id from users where email=%s",(em,))
    x=crsobj.fetchall()
    user_id=x[0][0]
    crsobj.execute("Select user_type from users where email=%s",(em,))
    user_type=crsobj.fetchall()
    if user_type[0][0]=='Admin':
        admin()
    else:
        user()
        
cobj=mysql.connector.connect(host='localhost',user='root',password='root123',database='the_garage')# To connect 'the_garage' database to the python program
if not cobj.is_connected():# Checks the status of the connecttion of 'the_garage' database to the python program
    print('Error in connection')
else:
    crsobj=cobj.cursor()
    print('**Opening The Garage** \n')
    while True:
        print('1. Sign up','2. Login','3. Exit', sep='\n')
        c=int(input('Enter your choice(1/2/3): '))
        if c==1:
            signup()
        elif c==2:
            login()
        elif c==3:
            z=input('Do you want to exit(Y/N): ')
            if z in'yY':
                print('\n**Closing The Garage**')
                crsobj.close()
                cobj.close()
                break
            else:
                continue
        else:
            print('Invalid choice')
