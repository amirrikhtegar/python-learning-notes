
# * try and except
def A():
    while True:
        try:
            x = int(input("enter x: "))
            print(x)
            print(10 // x)
            break
        except ValueError:
            print("ERROR VALUE")    
        except ZeroDivisionError:
            print("ERROR ZeroDivision")


try:
    x = int(input("enter x: "))
    print(10 // x)
except (ValueError, TypeError) as E:
    print("ERROR VALUE")
    print(E)
    print(type(E).__name__)
except ZeroDivisionError:
    print("ERROR ZeroDivision")
except Exception as X:
    print(type(X).__name__)
    print("if I'm not what is this error")
finally:
    print("ed", x)


