from abc import ABC
from dataclasses import dataclass, field
from typing import Any

# ========================================================================
# ===                           Results                                ===
# ========================================================================
type Result[T, E] = Ok[T, E] | Err[E, T]


class _Result[T, E](ABC): ...


@dataclass(frozen=True, slots=True)
class Ok[T, E = Any](_Result[T, E]):
    value: T


@dataclass(frozen=True, slots=True)
class Err[E, T = Any](_Result[T, E]):
    value: E


# ========================================================================
# ===                           Options                                ===
# ========================================================================
type Option[T] = Some[T] | Nothing[T]


class _Option[T](ABC): ...


@dataclass(frozen=True, slots=True)
class Some[T](_Option[T]):
    value: T


@dataclass(frozen=True, slots=True)
class Nothing[T = Any](_Option[T]):
    value: None = field(default=None, init=False)


NOTHING = Nothing()
