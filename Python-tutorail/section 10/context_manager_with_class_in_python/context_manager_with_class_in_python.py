
class C:
    def __enter__(self):
        print("start")
        return self
    def __exit__(self, exc_type, exc, tb):
        print(exc_type)
        print(exc)
        print(tb)
        print("end")


with C() as c:
    print(1+2)
    print(c)
    print(c.__class__)
    print("amir")



# مثال کامل 

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("open file!")
        self.file = open(
            self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc, tb):
        print("file closed!")
        self.file.close()


with FileManager("text.txt", "w") as f:
    f.write("hi babe!!")