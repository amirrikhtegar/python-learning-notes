# 1

def li_func(*args):
    x = 0
    for i in args:
        try:
            x += i
        except TypeError:
            continue
    return x



print(li_func(1, "2", 3, 3))

# 2

def file_reader(x, y="r", encode="UTF-8"):
    try:
        with open(x, y, encoding=encode) as f:
            print(f.readline(), end="")
    except FileNotFoundError as fnfe:
        print("file not find")
        print(type(fnfe).__name__)


file_reader("test.txt")

# 3

def di_write(dic, key):
    try:
        print(dic[key])
    except KeyError:
        print("key not found")

tdict = {
    "brand": "Ford",
    "electric": False,
    "year": 1964,
    "colors": ["red", "white", "blue"]
}

di_write(tdict, "brand")

# 4

def con_int(x):
    try:
        x = int(x)
        print(x)
    except ValueError as ve:
        x = None
        print(x)
        print(type(ve).__name__)


con_int("3r")
