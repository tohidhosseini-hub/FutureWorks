dict = {}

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

    def read(self, type): # type == True return List
        self.__file.seek(0, 0)
        if type:
            return self.__file.readlines()
        return self.__file.read()
        
    def write(self, dictbooks):
        self.__file.seek(0, 0)
        List = []
        for key,value in dictbooks.items():
            List.append(str(key+","+ value["Author"]+","+value["Status"]+"\n"))

        self.__file.writelines(List)
        
    def __del__(self):
        self.__file.close()
        print("File Closed ....")
