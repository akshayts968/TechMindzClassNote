import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(20),
    password TEXT
    )
''')


cursor.execute('''
    CREATE TABLE IF NOT EXISTS Tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(20),
    des TEXT,
    user_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES users(id) 
    )

''')

def registration():
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    username = input("Enter User Name: ")
    password = input("Enter Password: ")
    cursor.execute('''
    INSERT INTO users (username,password)
    VALUES (?,?)
    ''',(username,password))
    conn.commit()
    cursor.close()

def Login():
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    username = input("Enter User Name: ")
    password = input("Enter Password: ")
    cursor.execute('''
    SELECT * FROM users WHERE username = ? AND password = ?
    ''',(username,password))

    user_data = cursor.fetchone()
    if user_data:
        return user_data[0]
    else:
        print("No Such User")
    conn.commit()
    cursor.close()






def tasks(user_id):
    conn = sqlite3.connect("test.db")

    cursor = conn.cursor()
    tname = input("Enter taskname: ")
    tdas = input("Enter des: ")
    cursor.execute('''
    INSERT INTO Tasks(name,des,user_id)
    VALUES(?,?,?)
    ''',(tname,tdas,user_id))




    conn.commit()

    print("Task added")
    
    conn.close()



def views(user_id):
    conn = sqlite3.connect("test.db")

    cursor = conn.cursor()
    cursor.execute('''
    SELECT * FROM Tasks WHERE user_id = ?
    ''',(user_id,))


    data = cursor.fetchall()
    if data:
        print("Tasks Found")

        for i in data:
            print(f"{i[0]}     Name: {i[1]}    Des: {i[2]}")
    else:
        print("No tasks")
    conn.commit()

    print("Task Printed")
    
    conn.close()




def searchtask(user_id):
    conn = sqlite3.connect("test.db")

    cursor = conn.cursor()
    t_id = int(input("Enter task id: "))
    cursor.execute('''
    SELECT * FROM Tasks WHERE id = ? AND user_id = ?
    ''',(t_id,user_id))


    task = cursor.fetchone()
    if task:
        print("Tasks Found")

        print(f"{task[0]}     Name: {task[1]}    Des: {task[2]}")
    else:
        print("No such tasks")
    conn.commit()

    print("Task Search Finished")
    
    conn.close()



def edittasks(user_id):
    conn = sqlite3.connect("test.db")

    cursor = conn.cursor()
    t_id = int(input("Enter task id: "))
    tname = input("Enter new task name: ")
    tdes = input("Enter new task des: ")

    cursor.execute('''
    UPDATE Tasks SET name = ?,des=? WHERE id = ? AND user_id = ?
    ''',(tname,tdes,t_id,user_id))  #(tname,tdes,(t_id)) it works   #(tname,tdes,(t_id,))  this not

    # cursor.execute('''
    # UPDATE Tasks SET name = ? WHERE id = ?
    # ''',(tname,t_id))
    # cursor.execute('''
    # UPDATE Tasks SET des=? WHERE id = ?
    # ''',(tdes,t_id))
    
    conn.commit()

    print("Task Updated")
    
    conn.close()

def deleteTask(user_id):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    t_id = int(input("Enter Id to delete: " ))
    ch = input(f"Are you sure you want to delete task {t_id}\ny/n\n")
    if ch == "y":
        result = cursor.execute('''
        DELETE FROM Tasks WHERE id = ? AND user_id = ?
        ''',(t_id,user_id))
        print(result)
        conn.commit()
        print("Task Deleted")

    elif ch == "n":
        print("Cancelled")



def Task(user_id):
    print("Welcome to task management")
    while True:
        ch = input("Enter your choice\n1.Task\n2.Views\n3.Search Task\n4.Edit Task\n5.Delete task\n6.Exit\n")
        if ch == "1":
            tasks(user_id)
        elif ch == "2":
            views(user_id)
        elif ch == "3":
            searchtask(user_id)
        elif ch == "4":
            edittasks(user_id)
        elif ch == "5":
            deleteTask(user_id)
        elif ch == "6":
            break
        else:
            continue


def main():
    print("USER CHOICE")
    ch = input("1.Registration\n2.Login\n3.Exit\n")
    if ch == "1":
        registration()
    elif ch == "2":
        user_id = Login()
        if user_id:
            print(user_id)
            Task(user_id)
        else:
            print("NO USER FOUND")














main()