"""Exact fixture unit conversion, no generator or study state."""
from fractions import Fraction as F
from study_plan import need

def rad_decimal(mrad):
    """Exact finite decimal radians; refuse nonterminating input."""
    value=F(mrad)/1000
    d=value.denominator
    for factor in (2,5):
        while d%factor==0:
            d//=factor
    need(d==1,"nonterminating rational")
    # Convert exactly with integer long division, no Decimal context rounding.
    sign="-" if value<0 else ""
    n,d=abs(value.numerator),value.denominator
    integer,remainder=divmod(n,d)
    digits=[]
    while remainder:
        digit,remainder=divmod(remainder*10,d)
        digits.append(str(digit))
        need(len(digits)<=12,"native decimal precision bound")
    return sign+str(integer)+("."+ "".join(digits) if digits else "")
