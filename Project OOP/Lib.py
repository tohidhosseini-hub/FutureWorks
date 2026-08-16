from FM import FileManager
import os
# ----------------------------------------------------
class Books(FileManager):
    dictbooks = {}
    def __init__(self, address, mode):
        super().__init__(address, mode)

    #{"Python Prgramming":{"Author":"Ali", "Status":"ava"}}

    def __str__(self):
        for key, value in self.dictbooks.items():
            print("Title:", key, "Author:", value["Author"], "Status:", value["Status"])
        return "-"*50

    def bind(self):
        infoList = self.read(True)
        for item in infoList:
            tempList = item.split(",")
            self.dictbooks[tempList[0]] = {
                "Author": tempList[1],
                "Status": tempList[2].replace("\n", ""),
            }

    def Add(self):
        title = input("Please Enter Title:")
        auhtor = input("Please Enter Auhtor:")
        status = input("Please Enter Status:")
        self.dictbooks.update({title: {"Author": author, "Status": status}})

    def Write(self):
        self.write(self.dictbooks)

    def Available(self):
        Count = 0
        print("List Available:")
        for key, value in self.dictbooks.items():
            if value["Status"] == "Available":
                Count += 1
                print("Title:", key, ", Author:", value["Author"])
        if Count == 0:
            print("All books are reserved ... !")
        print(f"Number of Available Books:{Count}")
        print("-"*50)


# ----------------------------------------------------
def main():
    # Create obj
    os.system("cls")
    books = Books("info.txt", "r+")
    books.bind()
    books.Available()
    print(books)
    books.Add()
    print(books)
    books.Write()
    del books


# ----------------------------------------------------
main()
