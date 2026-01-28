import mysql.connector

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="contact_notes_db"
)   
cursor=db.cursor()

def add_contact(na):
    name=input("Enter contact name: ")
    phone=input("Enter contact phone: ")
    email=input("Enter contact email: ")

    if len(phone)!=10:
        print("Invalid phone number. It should be 10 digits.")
        return
    
    query="INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, phone, email))
    db.commit()
    print("Contact added successfully.")

def view_contacts():
    cursor.execute("SELECT * FROM contacts")
    recordss=cursor.fetchall()
    
    for row in recordss:
        print(row)

def serch_contact():
    key=input("Enter contact name to search: ")

    query="SELECT * FROM contacts WHERE name=%s"
    cursor.execute(query, (key,key))
    result=cursor.fetchall()

    if result:
        for row in result:
            print(row)
    else:
        print("Contact not found.")

def update_contact():
    
       phone=input("Enter contact phone to update: ")
       new_email=input("Enter new email: ")
       query="UPDATE contacts SET email=%s WHERE phone=%s"
       cursor.execute(query, (new_email, phone)) 
       db.commit()

       if cursor.rowcount>0:
              print("Contact updated successfully.")
       else:
                print("Contact not found.")
def delete_contact():
       phone=input("Enter contact phone to delete: ")
       query="DELETE FROM contacts WHERE phone=%s"
       cursor.execute(query, (phone,))
       db.commit()

       if cursor.rowcount:
              print("Contact deleted successfully.")
       else:
                print("Contact not found.")
while True:
    print("\nContact Management System")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice=input("Enter your choice (1-6): ")

    if choice=='1':
        add_contact()
    elif choice=='2':
        view_contacts()
    elif choice=='3':
        serch_contact()
    elif choice=='4':
        update_contact()
    elif choice=='5':
        delete_contact()
    elif choice=='6':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")                           

    