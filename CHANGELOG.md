# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Fixed
- Corrected the numerator variance contribution when dividing two uncertain numbers (#1).

## [1.2.0] - 2026-11-30

### Added
- Public package exports in `src/uncertainty/__init__.py` (`ubool`, `sbool`, `uint`, `ufloat`, `ustr`, `uenum`, `Result`) via `__all__`.
- `ufloat.mod`, `ufloat.__mod__`, `ufloat.__rmod__`, and `uint.__rmod__` to support modulo operations with `float` and `ufloat`.
- `uenum.copy()` method for consistency with other uncertain datatypes.
- Regression unit tests across `test_ubool.py`, `test_sbool.py`, `test_uenum.py`, `test_ufloat.py`, and `test_ustr.py` (150 total tests).

### Changed
- Explicitly set `__hash__ = None` on all uncertain datatypes (`ubool`, `sbool`, `uint`, `ufloat`, `ustr`, `uenum`) to strictly uphold Python's equality/hash contract under approximate/fuzzy equality and mutability.
- Replaced circular imports through `uncertainty.utypes` with direct module imports across all library modules so every module can be imported standalone.
- Added `@staticmethod` decorators to static factory, certainty, and fusion methods in `ubool`, `sbool`, and `ustr`.
- Cleaned up inaccurate type annotations across `ubool`, `sbool`, `unumbers`, `ustr`, and `uenum`.
- Updated `utypes.min` / `utypes.max` (`__search`) to support native numeric arguments and single iterable arguments (e.g., `min([3, 1, 2])`).
- Updated `utypes` logical operators (`AND`, `OR`, `XOR`, `IMPLIES`, `EQUIVALENT`, `EQUALS`, `DISTINCT`, `NOT`) to support native `bool` operands.
- Updated `sbool.discount` and `sbool.discountB` to accept any `Iterable[sbool]` in addition to a single `sbool`.

### Fixed
- **`ubool`**:
  - Fixed copy construction `ubool(other_ubool)` accessing nonexistent `c.c` attribute instead of `c._c`.
  - Fixed `bool` type check ordering before `int` in `__init__`.
  - Added `[0.0, 1.0]` range validation and `bool` rejection to the `confidence` setter.
  - Fixed `IMPLIES` returning `ubool(self._c)` instead of `ubool(1.0)` when `self` and `o` are the same object.
  - Fixed `EQUIVALENT2` failing with native `bool` operands.
- **`sbool`**:
  - Fixed `_createFromsbool` leaving `_relative_weight` uninitialized.
  - Fixed `_createFromFloats` validating string inputs before converting them to `float`.
  - Fixed `createVacuousOpinion` raising `TypeError` when formatting its `ValueError` message.
  - Fixed `certainty()` returning `0.0` instead of `1.0` for dogmatic opinions (`u == 0.0`).
  - Fixed `applyOn(x)` accessing nonexistent `x.c` instead of `x.confidence`.
  - Fixed `distinct()` applying a double negation (returning `EQUALS` instead of `DISTINCT`).
  - Fixed `__rrshift__` converting `left` to `ubool` instead of `sbool`.
  - Fixed `getRelativeWeight(opinion)` raising `ZeroDivisionError` when `opinion.relative_weight == 0.0`.
  - Fixed `union()` validating `s` before converting non-`sbool` arguments, corrected the uncertainty numerator/denominator (`(a_x * u_x + a_y * u_y) / (a_x + a_y)`), and guarded against `a_x + a_y == 0.0`.
  - Fixed `weightedUnion`, `cbFusion`, `minimumFusion`, and `majorityFusion` not checking `opinions is None` and guarded `weightedUnion` against zero sum of base rates.
  - Fixed `deduceY` Case III formula typos and added zero-denominator guards in Cases II and III.
  - Fixed Java-style `opinions.iterator().next().copy()` in `aleatoryCumulativeFusion` and `epistemicCumulativeFusion` for single-element inputs.
  - Fixed `weightedFusion` (Case 3, all vacuous) averaging only the first base rate instead of all opinions.
  - Fixed duplicate `discountB` method definition shadowing the binary `sbool` overload.
- **`unumbers` (`uint` / `ufloat`)**:
  - Fixed `uint(ufloat(...))` raising `ValueError` due to `x.value` being `float`.
  - Fixed `uint.add`, `uint.sub`, `uint.mul`, and `uint.div` dropping `covariance` when delegating to `ufloat`.
  - Fixed `uint.__div` using fuzzy `r == self` instead of identity `id(r) == id(self)`.
  - Fixed `uint.equals` returning `ubool` instead of crisp `bool`, and updated `ufloat.equals` to accept `int` and `uint`.
  - Fixed `uint.uEquals` and `ufloat.uEquals` always returning `ubool(0)` for mixed `uint`/`ufloat`/`int`/`float` comparisons.
  - Fixed `uint.tofloat()` returning `int` instead of `float`.
  - Fixed `ufloat.pdf` referencing nonexistent `math.PI` instead of `math.pi`.
  - Fixed inverted `None` check in `ufloat.CNDF2`.
  - Fixed `ufloat.pow` and `ufloat.sqrt` edge cases at `x == 0.0`.
  - Clamped `ufloat.le` and `ufloat.ge` probabilities to `[0.0, 1.0]` to prevent floating-point rounding errors.
- **`ustr`**:
  - Fixed `__bool__` calling `toint()` instead of returning `bool(self._string)`.
  - Fixed `__init__` not converting non-`str` inputs to `str`.
  - Fixed `uEqualsIgnoreCase` calling nonexistent `.upper()` instead of `.uUpper()`.
  - Fixed operator precedence in `uSubstring` when `step` is provided, and guarded against `ZeroDivisionError` on empty strings or full slices.
  - Fixed `__distToConf` raising `ZeroDivisionError` when concatenating two empty strings.
  - Fixed `uFirstLower` raising `IndexError` on empty strings.
  - Fixed `at(idx)` off-by-one upper bound (`idx >= len(self._string)`) and `TypeError` in exception message string concatenation.
  - Fixed `__levenshteinDist` 0-based indexing bug.
  - Fixed `uEquals`, `lt`, `gt`, `le`, and `ge` failing when compared with native `str` (or `None`).
- **`uenum`**:
  - Fixed infinite recursion in `uDistinct` calling itself instead of `self.uEquals(other).NOT()`.
  - Fixed `uEquals` returning `ubool(1.0)` instead of `ubool(0.0)` for `None`/incompatible types, and fixed `KeyError` when comparing enums with different key sets.
  - Fixed `__init__` leaving `_elements` uninitialized for invalid `literals` and missing `[0.0, 1.0]` confidence validation.
- **`utypes`**:
  - Fixed `IMPLIES` swapping operands when the left-hand operand is a native `bool`.
  - Fixed `is_utype` omitting `sbool`.
  - Fixed `__call_func` raising `NotImplemented` instead of `NotImplementedError`.
  - Fixed `abs()` missing `return` for non-`unumber` values.
- **Tests**:
  - Renamed duplicate test methods in `test/test_ustr.py` (`test_touint` and `test_le`) that were shadowing earlier tests.

### Removed
- Unused `numpy>=1.25.0` dependency from `pyproject.toml`.

### Known Limitations & Compatibility Notes
The following behaviors were intentionally left unchanged to preserve compatibility with the existing test suite and the original Java reference implementation:
- **Division error propagation (`uint.__div`, `ufloat.__div`)**: retains the legacy Java formula (which omits `abs(self._x)` in the scalar-numerator case, divides `self._u**2` by `abs(r.value)` instead of `r.value**2`, and omits the factor of `2` in the covariance term) because `test_ufloat.py` and `test_uint.py` assert those exact values.
- **`ustr.toubool()`**: returns `ubool(0.8)` for `ustr('False', 0.8)` rather than `ubool(0.2)`, as asserted by `test_ustr.py`.
- **`ustr.uSubstring()` negative-index sizing**: preserves the existing `newSize` calculation for negative bounds asserted by `test_ustr.py`, and `ustr.at()` continues to reject negative indices (Java `charAt` semantics).
- **`sbool.ccFusion()`**: preserves the single-dogmatic-opinion behavior asserted by `test_sbool.py` (`ccFusion([r, u]) == u`), and `tabulateOptions` remains $O(4^N)$ in time and memory.
- **`test/test_files.py`**: continues using `exec()` (which always returns `None`), so `.in` test files are not actively asserted until those files are audited and migrated to `eval()`.
