
# * warning

from warnings import warn

def func(x:int, y:int) -> int:
    assert isinstance(x, int) and isinstance(y, int), "it is not a intejer"
    print(x + y)


func(4, 3)
func("r", "d")

print("OK")