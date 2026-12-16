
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
    print("ed")

# * and else


def div(x:int, y:int, n:int) -> None:
    try:
        s = x + y
        result = s / n
    
    except TypeError as tp:
        return type(tp).__name__

    except ZeroDivisionError as zde:
        return type(zde).__name__
    
    else:
        return result



print(div(4, 2, 0))

# * finally


def div_two(x:int, y:int, n:int) -> int:
    try:
        s = x + y
        result = s // n
    
    except TypeError as tp:
        print(type(tp).__name__)

    except ZeroDivisionError as zde:
        print(type(zde).__name__)
    
    else:
        print(result)

    finally:
        print("END")


print(div_two(4, 2, 0))

# * nested exception handling

def div_three(x:int, y:int, n:int) -> int:
    try:
        s = x + y
        result = s // n
    
    except TypeError as tp:
        print(type(tp).__name__)

    except ZeroDivisionError as zde:
        print(type(zde).__name__)
        try:
            print(z)
        except:
            print("-Not have z")
    else:
        print(result)

    finally:
        print("END")


#?print(div_three(4, 2, 0))



def func():
    try:
        a = int(input("a: "))
        b = int(input("b: "))
        c = int(input("c: "))
        div_three(a, b, c)
    except TypeError as te:
        print(type(te).__name__)
    except ValueError as ve:
        print(type(ve).__name__)


func()

# * raise

def cl(x, y, z):
    if z == 0:
        raise ZeroDivisionError("'z' equal zero")
    s = x + y
    d = s // z
    print(d)

cl(4, 0, 1)

def cl_two(x, y, z):
    try:
        s = x + y
        d = s // z
        print(d)
    except ZeroDivisionError:
        raise RuntimeError("oops!")

cl_two(4, 0, 0)
