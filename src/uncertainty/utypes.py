from __future__ import annotations

from collections.abc import Iterable

from uncertainty.ubool import ubool
from uncertainty.sbool import sbool
from uncertainty.result import Result
from uncertainty.unumbers import uint
from uncertainty.unumbers import ufloat
from uncertainty.ustr import ustr
from uncertainty.uenum import uenum
    
# Operator Class
class infix:
    def __init__(self, function):
        self.function = function
    def __or__(self, other):
        return self.function(other)
    def __ror__(self, other):
        return infix(lambda x, self=self, other=other: self.function(other, x))
    def __call__(self, value1, value2):
        return self.function(value1, value2)
    
# Operator functions
AND = infix(lambda l, r: l.AND(r) if isinstance(l, (ubool, sbool)) else (r.AND(l) if isinstance(r, (ubool, sbool)) else ubool(l).AND(r)))
OR = infix(lambda l, r: l.OR(r) if isinstance(l, (ubool, sbool)) else (r.OR(l) if isinstance(r, (ubool, sbool)) else ubool(l).OR(r)))
XOR = infix(lambda l, r: l.XOR(r) if isinstance(l, (ubool, sbool)) else (r.XOR(l) if isinstance(r, (ubool, sbool)) else ubool(l).XOR(r)))
IMPLIES = infix(lambda l, r: l.IMPLIES(r) if isinstance(l, (ubool, sbool)) else (sbool(l).IMPLIES(r) if isinstance(r, sbool) else ubool(l).IMPLIES(r)))
EQUIVALENT = infix(lambda l, r: l.EQUIVALENT(r) if isinstance(l, (ubool, sbool)) else (r.EQUIVALENT(l) if isinstance(r, (ubool, sbool)) else ubool(l).EQUIVALENT(r)))
EQUALS = infix(lambda l, r: l.EQUALS(r) if isinstance(l, (ubool, sbool)) else (r.EQUALS(l) if isinstance(r, (ubool, sbool)) else ubool(l).EQUALS(ubool(r))))
DISTINCT = infix(lambda l, r: l.DISTINCT(r) if isinstance(l, (ubool, sbool)) else (r.DISTINCT(l) if isinstance(r, (ubool, sbool)) else ubool(l).DISTINCT(ubool(r))))
NOT = lambda x: x.NOT() if isinstance(x, (ubool, sbool)) else ubool(x).NOT()

add = infix(lambda l, r: l + r)
concat = infix(lambda l, r: l + r)
sub = infix(lambda l, r: l - r)
mul = infix(lambda l, r: l * r)
div = infix(lambda l, r: l / r)
floordiv = infix(lambda l, r: l // r)
neg = lambda l: -l
pow = infix(lambda l, r: l ** r)
mod = infix(lambda l, r: l % r)

lt = infix(lambda l, r: l < r)
le = infix(lambda l, r: l <= r)
gt = infix(lambda l, r: l > r)
ge = infix(lambda l, r: l >= r)
eq = infix(lambda l, r: l == r)
ne = infix(lambda l, r: l != r)

# Data Functions
def is_utype(obj) -> bool:
    return isinstance(obj, (uint, ufloat, ubool, sbool, ustr, uenum))

def is_ubool(obj) -> bool:
    return isinstance(obj, ubool)

def is_ufloat(obj) -> bool:
    return isinstance(obj, ufloat)

def is_uint(obj) -> bool:
    return isinstance(obj, uint)

def is_unumber(obj) -> bool:
    return isinstance(obj, (uint, ufloat))

def __call_func(obj: uint|ufloat, funcname: str):
    #attrname: str = '_' + str(type(obj).__name__) + '__' + funcname
    if hasattr(obj, funcname):
        func = getattr(obj, funcname)
        return func()
    
    raise NotImplementedError

def __check_obj(obj):
    if not is_unumber(obj):
        raise ValueError('Object is not a uint, ufloat or unat')
    
def __check_objs(objs: Iterable):
    for o in objs:
        __check_obj(o)

# abs
def abs(obj: uint|ufloat) -> uint|ufloat:
    if is_unumber(obj):
        return __call_func(obj, abs.__name__)
    else:
        return obj.__abs__()

# sqrt
def sqrt(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), sqrt.__name__)

# inverse
def inverse(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj, inverse.__name__)

def __search(rs: Iterable, eval):
    if len(rs) == 0:
        raise ValueError('expected at least 1 argument, got 0')
    if len(rs) == 1 and isinstance(rs[0], Iterable) and not isinstance(rs[0], (str, bytes, ustr, uenum)):
        rs = list(rs[0])
        if len(rs) == 0:
            raise ValueError('arg is an empty sequence')
    if len(rs) == 1:
        return rs[0].copy() if is_utype(rs[0]) else rs[0]
    
    u0 = rs[0] if is_utype(rs[0]) else ufloat(rs[0])
    u1 = rs[1] if is_utype(rs[1]) else ufloat(rs[1])
    ev = eval(u0, u1); rev = eval(u1, u0)
    best = rs[0] if ev.uncertainty > rev.uncertainty else rs[1]
    for i in range(2, len(rs)):
        r = rs[i]
        ub = best if is_utype(best) else ufloat(best)
        ur = r if is_utype(r) else ufloat(r)
        ev = eval(ub, ur); rev = eval(ur, ub)
        if ev.uncertainty < rev.uncertainty:
            best = r
    
    if is_utype(best):
        return best.copy()
    else:
        return best

# min
def min(*rs):
    return __search(rs, lambda r, min : r < min)

#max
def max(*rs):
    return __search(rs, lambda r, max : r > max)

# sin
def sin(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), sin.__name__)

# cos
def cos(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), cos.__name__)

# tan
def tan(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), tan.__name__)

# atan
def atan(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), atan.__name__)

# asin
def asin(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), asin.__name__)

# acos
def acos(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    return __call_func(obj.toufloat(), acos.__name__)

# floor
def floor(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    if isinstance(obj, uint):
        return obj
    return __call_func(obj, floor.__name__)

# round
def round(obj: uint|ufloat) -> uint|ufloat:
    __check_obj(obj)
    if isinstance(obj, uint):
        return obj
    return __call_func(obj, round.__name__)