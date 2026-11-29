from __future__ import annotations

from collections.abc import Iterable

from uncertainty.ubool import ubool
from uncertainty.ustr import ustr

import math

class uenum:
    
    # Instance attributes:
    # elements: Dict[str, float] = {}

    def __init__(self, literals: Iterable[str], c: Iterable[float] = None) -> None:
        if c is None:
            if isinstance(literals, dict):
                self._elements = {}
                for k, v in literals.items():
                    if v < 0.0 or v > 1.0:
                        raise ValueError('Invalid confidence value (must be in [0.0, 1.0]): ' + str(v))
                    self._elements[k] = float(v)
            elif isinstance(literals, Iterable) and not isinstance(literals, (str, bytes)):
                self._elements = {}
                for item in literals:
                    if not isinstance(item, ustr):
                        raise ValueError('Expected ustr elements when c is None')
                    self._elements[item.string] = item.confidence
            else:
                raise ValueError('Invalid literals parameter: expected dict or iterable of ustr')
        else:
            if len(literals) != len(c):
                raise ValueError('Sizes of the parameters \'literals\' and \'conf\' are not the same.')

            self._elements = {}
            for lit, conf in zip(literals, c):
                if conf < 0.0 or conf > 1.0:
                    raise ValueError('Invalid confidence value (must be in [0.0, 1.0]): ' + str(conf))
                self._elements[lit] = float(conf)
    
    @property
    def elements(self) -> Iterable[str]:
        return self._elements
    
    @property
    def literals(self):
        return [i for i in self._elements.keys()]
    
    @property
    def ustrs(self):
        return [ustr(k, v) for k, v in self._elements.items()]

    def __str__(self) -> str:
        result = 'uenum{' 
        for k in self._elements:
            result += '{}={:5.3f}, '.format(k, self._elements[k])
        
        result += '}'
        return result
    
    def __repr__(self) -> str:
        return self.__str__()

    def equals(self, other: uenum) -> bool:
        if other is None or self.__class__ != other.__class__:
            return False
        
        return self._elements == other.elements

    def uEquals(self, other: uenum) -> ubool:
        if other is None or self.__class__ != other.__class__:
            return ubool(0.0)

        error = 0.0
        all_keys = set(self._elements.keys()) | set(other.elements.keys())
        for k in all_keys:
            c1 = self._elements.get(k, 0.0)
            c2 = other.elements.get(k, 0.0)
            error += (c1 - c2) * (c1 - c2)  # suma de diferencias al cuadrado
        
        error = math.sqrt(error / 2)

        return ubool(max(0.0, min(1.0, 1.0 - error)))
    
    def __eq__(self, other: uenum) -> ubool:
        return self.uEquals(other)

    __hash__ = None

    def uDistinct(self, other: uenum) -> ubool:
        return self.uEquals(other).NOT()
    
    def __ne__(self, other: uenum) -> ubool:
        return self.uDistinct(other)

    def copy(self) -> uenum:
        return uenum(self._elements.copy())
