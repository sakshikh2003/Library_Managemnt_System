import json
import random
import string
from pathlib import Path
from datetime import datetime

class Library:
    
    database = "library.json"
    data = {"books" : [], "members":[]}

    if Path(database).exists():
        with open(database,"r") as f:
            content = f.read().strip()
            if content:
                data = json.loads(content)
    else:
        with open(database,"w") as f:
            json.dump(data,f,indent=4)


    def gen_id(Prefix = "B"):
        random_id = ""
        for i in range(5):
            random_id += random.choice(string.ascii_uppercase + string.digits)
        
        return Prefix + "-" + random_id
    
    @classmethod
    def save_data(cls):
        with open(cls.database,"w") as f:
            json.dump(cls.data,f,indent=4)


    def add_books(self):
        title = input("title of the book: ")
        author = input("author name of the book: ")
        copies = int(input("how many copies of the book: "))
    
    def list_books(self):
        if not  Library.data['books']:
            print("sorry no books are listed here")
            return
        for b in Library.data['books']:
            print(f"{b['book_id']:12}{b['title'][:24]:25}{b['author'][:19]:24}{b['total_copies']}/{b['available_copies']:>3}")

            print()

    def add_members(self):
        name = input("enter the name of the member: ")
        email = input("enter the email of the member: ")

        member = {
            "id" : Library.gen_id("M"),
            "name" : name,
            "email" : email,
            "borrowed" : []
        }

    def list_members(self):
        if not Library.data['members']:
            print("sorry no members registered")
            return
        for m in Library.data['members']:
            print(f"{m['id']:12}{m['name'][:24]:25}{m['email'][:29]:30}")
            print("this guy has borowed")
            print(f"{m['borrowed']}")

        Library.data['members'].append(member)
        Library.save_data()
        print("member addes successfully")

    def borrow(self):
        member_id = input("enter the member id: ").strip()
        member =  [m for m in Library.data['members'] if m['id'] == member_id]
        if not member:
            print("no such id exists")
            return
        member = member[0]

        book_id = input("enter the book id")
        book = [b for b in Library.data['books'] if b['book_id'] == book_id]
        if not book:
            print("no such id exists")
            return
        book = book[0]

        if book['available_copies'] <= 0:
            print("sorry no books are there rn")
            return
        
        borrow_entry = {
            "book_id" : book['book_id'],
            "book_name" : book['title'],
            "borrow_on" : datetime.now().strftime("%d-%m-%Y  %H:%M:%S")
        }

        member['borrowed'].append(borrow_entry)
        book['available_copies'] -=1
        Library.save_data()

    def return_book(self):
        member_id = input("enter the member id: ").strip()
        member =  [m for m in Library.data['members'] if m['id'] == member_id]
        if not member:
            print("no such id exists")
            return
        member = member[0]

        if not member['borrowed']:
            print("no books you have borrowed")
            return

        print("borrowed book")
        for i,b in enumerate  (member['borrowed'],start = 1):
                print(f"{i}. {b['book_name']} ({b['book_id']})")

        try:
            choice = int(input("enter the number to return: "))
            selected = member['borrowed'].pop(choice-1)
        except Exception as e:
            print("invalid value")
        
        books = [bk for bk in Library.data['books'] if bk['book_id'] == selected['book_id']]
        if books:
            books[0]['available_copies'] +=1
        
        Library.save_data()
            

        book = {
            "book_id" : Library.gen_id(),
            "title" : title,
            "author" : author,
            "total_copies" : copies,
            "available_copies" : copies,
            "added_on" : datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        }

        Library.data['books'].append(book)
        Library.save_data()

book = Library()

while True:
    print("="*50)
    print("Library Management System")
    print("="*50)
    print("1. Add Books")
    print("2. List Books")
    print("3. Add members")
    print("4. List members")
    print("5. Borrow Books")
    print("6. Return Books")
    print("0. Exit The Portal")
    print('-'*50)

    choice = input("What task you want to do: ")

    if choice == "1":
        book.add_books()
    if choice =="2":
        book.list_books()
    if choice == "3":
        book.add_members()
    if choice == "4":
        book.list_members()
    if choice == '5':
        book.borrow()
    if choice == '6':
        book.return_book()
    if choice == '0':
        exit(0)