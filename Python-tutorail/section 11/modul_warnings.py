
# * warning

from warnings import warn

def func(x:int, y:int) -> int:
    if not isinstance(x, int) and not isinstance(y, int):
        warn("you can not use string in this function", UserWarning)
    print(x + y)


func(4, 3)
func("r", "d")

print("OK")