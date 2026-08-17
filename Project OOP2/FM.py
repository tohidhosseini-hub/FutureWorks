class FileManager:
    def __init__(self, address, mode):
        try:
            self.__file = open(address, mode)
        except:
            print("Fail...")
            self.close = True
        else:
            print("File Opened ...")
            self.close = False

    def read(self, type): 
        self.__file.seek(0, 0)
        if type:
            return self.__file.readlines()
        return self.__file.read()
        
    def write(self, contacts):
        self.__file.seek(0, 0)
        List = []
        for key,value in contacts.items():
            name = key.split(" ", 1)
            List.append(str(name[0] + "," +
            name[1] + ","+ value["Phone"]+","+value["City"]+","+value["Type"]+","+value["Note"]+str(value["Search"])+"\n"))

        self.__file.writelines(List)
        self.__file.truncate()

    def __del__(self):
        self.__file.close()
        print("File Closed ....")
