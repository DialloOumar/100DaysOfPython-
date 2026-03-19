# 1. Changing the string representation of Instances
class Pair:
    def __init__(self,x,y):
        self._x = x
        self._y = y
    
    def __repr__(self) -> str:
        return f'Pair({self._x},{self._y})'

    def __str__(self) -> str:
        return f'({self._x},{self._y})'

# 2. Customize String formating
_format = {
    'dmy' : '{d._day}-{d._month}-{d._year}',
    'ymd' : '{d._year}-{d._month}-{d._day}',
    'dym' : '{d._day}-{d._year}-{d._month}'
}
class Date:
    def __init__(self, day,month,year) -> None:
        self._day = day
        self._month = month
        self._year = year
    def __format__(self, format_spec: str) -> str:
        if format_spec == '':
            format_spec = "dmy"
        return _format[format_spec].format(d=self)
    
    

if __name__ == "__main__":
    p = Pair(2,3)
    print(p)
    print(repr(p))
    d = Date(20,2,1992)
    print(f'{d:ymd}')
