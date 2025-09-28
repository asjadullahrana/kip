class library:
    def __init__(self,list_of_books,name):
        self.booklist = list_of_books
        self.name = name
        self.lendDict = {}
    def dispalybooks(self):
        print(f"we have the following books in the library")
        for book in self.booklist:
            print(book)
    def lendbook(self,user,book):
        if book not in self.booklist:
            print("we do not have the book your looking for at the available moment")
        elif book in self.lendDict:
            print("the you need is currently being used by {self.lendDict[book]}")
        else:
            self.lendDict[book] = user
            print("here is the the book you are looking for....lender database has been updated")
    def addbook(self,book):
        self.booklist.append(book)
        print(f"{book} has been added to book list")
    def returnbook(self,name):
        if book in self.lendDict:
            del self.lendDict[book]
            print("book has been returned")
        else:
            print("the was not borrowed from us.")
            if __name__ == '__main__':
                books = library(['phyton' , 'rich dad poor dad', 'harry potter' , 'C++ Basics' , 'algorithms by CLRS'] , "let'supskill")
                while(True):
                    print(f"welcome to {books.name} library. ENter your choice to continue")
                    print("1.Display books")
                    print("2.lend book")
                    print("3.add book")
                    print("4.return book")
                    user_choice = input()
                    if user_choice not in ['1','2','3','4']:
                        print("please enter valid option")
                        continue
                    else:
                        user_choice = int(user_choice)
                    if user_choice==1:
                        books.dispalybooks()
                    elif user_choice==2:
                        book = input("please enter the book you want to lend")
                        user = input("enter your name")
                        books.lendbook(user,book)
                    elif user_choice==3:
                        book = input("enter the book you want to add")
                        books.addbook
                    elif user_choice==4:
                        book = input("enter the book you want to return")
                    else:
                        print("option not valid")
                    print("press Q to quit and C to continue")
                    user_choice2 = ""
                    while(user_choice2!="C" and user_choice2!="Q"):
                        user_choice2 = input()
                        if user_choice2 == "Q":
                            exit()
                        elif user_choice2 =="C":
                            continue




        