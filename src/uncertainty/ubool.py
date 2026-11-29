from __future__ import annotations

class ubool:

    CERTAINTY: float = 0.9

    # Instance attributes:
    # c: float 

    '''	Initializer '''	       
    def __init__(self, c: int|float|bool|str|ubool = 0.0) -> None:
        if isinstance(c, str):
            if 'True' == c.capitalize():
                c = True
            elif 'False' == c.capitalize():
                c = False

        if isinstance(c, bool):
            self._c = 1.0 if c else 0.0
        elif isinstance(c, (int, float, str)):
            c = float(c)
            if c < 0.0 or c > 1.0: 
                raise ValueError('Invalid parameter: c < 0.0 or c > 1.0. c=' + str(c))
            self._c = c
        elif isinstance(c, ubool):
            self._c = c._c
        else:
            raise ValueError('Invalid parameter c: not bool, ubool, str or number[0.0, 1.0]. C=' + str(c))
    
    @staticmethod
    def getCertainty() -> float:
        return ubool.CERTAINTY
    
    @staticmethod
    def setCertainty(certainty: float|int) -> None:
        if not isinstance(certainty, (int, float)) or isinstance(certainty, bool):
            raise ValueError('Invalid parameter: certainty is not an integer or float [0.0, 1.0].')
        if certainty < 0.0 or certainty > 1.0:
            raise ValueError('Invalid parameter: certainty is an integer and c < 0 or c > 1. C=' + str(certainty))
        
        ubool.CERTAINTY = float(certainty)

    @property
    def confidence(self) -> float:
        return self._c

    @property
    def uncertainty(self) -> float:
        return self._c

    @confidence.setter
    def confidence(self, c: int|float|str) -> None:
        if not isinstance(c, (int, float, str)) or isinstance(c, bool):
            raise ValueError('Invalid parameter c: not a number[0.0, 1.0]. c=' + str(c))
        c_val = float(c)
        if c_val < 0.0 or c_val > 1.0:
            raise ValueError('Invalid parameter: c < 0.0 or c > 1.0. c=' + str(c_val))
        self._c = c_val
    
    ''' Type Operations '''
    ''' Not (c) = (1-c)'''
    def NOT(self) -> ubool:
        return ubool(1 - self._c)
    
    def __invert__(self) -> ubool:
        return self.NOT()
           
    def AND(self, o: ubool) -> ubool:
        if (id(self) == id(o)):
            return ubool(self._c) # x and x
        
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).AND(o)
            else:
                o = ubool(o)

        return ubool(self._c * o._c)

    def __and__(self, other) -> ubool:
        return self.AND(other)
    
    def __rand__(self, left) -> ubool:
        return ubool(left).AND(self)

    def OR(self, o: ubool|bool|int|float) -> ubool:
        if (id(self) == id(o)):
            return ubool(self._c) # x or x
        
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).OR(o)
            else:
                o = ubool(o)

        return ubool(self._c + o._c - (self._c * o._c))

    def __or__(self, other) -> ubool:
        if callable(other):
            return NotImplemented
        return self.OR(other)

    def __ror__(self, left) -> ubool:
        return ubool(left).OR(self)
    
    def IMPLIES(self, o: ubool) -> ubool:
        if (id(self) == id(o)):
            return ubool(1.0) # x implies x is always True
        
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).IMPLIES(o)
            else:
                o = ubool(o)

        return ubool((1-self._c) + o._c - ((1 - self._c) * o._c))
    
    def __rshift__(self, other) -> ubool:
        return self.IMPLIES(other)

    def __rrshift__(self, left) -> ubool:
        return ubool(left).IMPLIES(self)

    def XOR(self, o: ubool) -> ubool:
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).XOR(o)
            else:
                o = ubool(o)

        return ubool(abs(self._c - o._c))

    def XOR2(self, o: ubool) -> ubool:
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).XOR(o)
            else:
                o = ubool(o)

        return self.EQUIVALENT2(o).NOT()

    def __xor__(self, other) -> ubool:
        return self.XOR(other)
    
    def __rxor__(self, left) -> ubool:
        return ubool(left).XOR(self)
    
    def EQUIVALENT(self, o: ubool) -> ubool:
        return self.XOR(o).NOT()
    
    def EQUIVALENT2(self, o: ubool) -> ubool:
        if not isinstance(o, ubool):
            from uncertainty.sbool import sbool
            if isinstance(o, sbool):
                return sbool(self).IMPLIES(o).AND(o.IMPLIES(sbool(self)))
            o = ubool(o)
        return self.IMPLIES(o).AND(o.IMPLIES(self))

    def EQUALS(self, o: ubool) -> bool:
        if id(self) == id(o):
            return True
        if o is None or self.__class__ != o.__class__:
            return False

        return abs(o.confidence - self.confidence) < 0.001
    
    def equals(self, o: ubool) -> bool:
        return self.EQUALS(o)

    def __eq__(self, other) -> bool:
        return self.EQUALS(other)

    __hash__ = None
    
    def DISTINCT(self, o: ubool) -> bool: 
        return not self.EQUALS(o)
    
    def distinct(self, o: ubool) -> bool: 
        return self.DISTINCT(o)
    
    def __ne__(self, other) -> bool:
        return self.DISTINCT(other)

    ''' Comparison operations '''

    def equalsC(self, o, conf) -> bool:
        return abs(self._c - o._c) <= (1 - conf)

    ''' Other Methods  '''
    def compareTo(self, o) -> int:
        x = self._c - o._c
        if (abs(x) < 0.001): return 0
        if (x < 0): return -1
        
        return 1    

    def copy(self) -> ubool:
        return ubool(self._c)

    ''' Conversions '''
    def __str__(self) -> str:
        return 'ubool({:5.3f})'.format(self._c)
    
    def __repr__(self) -> str:
        return self.__str__()

    def tobool(self, c: float = None) -> bool:
        if c is None:
            c = self.__class__.CERTAINTY
        return self._c >= c
    
    def __bool__(self) -> bool:
        return self.tobool()