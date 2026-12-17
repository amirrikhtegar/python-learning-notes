
class DigitError(Exception):
    def __init__(self, s,  massage="Error"):
        self.massage = massage
        self.s = s
        super().__init__(self.massage)
    def __str__(self):
        return "DigitError"


def func(s):
    if not s.isdigit():
        raise DigitError("~this string does not contain only numbers!")
    number = []
    for i in s:
        number.append(int(i))
    print(number)


func("0930g")