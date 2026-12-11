from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, override

# ========================================================================
# ===                           Results                                ===
# ========================================================================
type Result[T, E] = Ok[T, E] | Err[E, T]


class _Result[T, E](ABC):
    @abstractmethod
    def unwrap(self) -> T:
        """Returns the contained value. If `self` is an `Err`, raises an `UnwrapError`."""


@dataclass(frozen=True, slots=True)
class Ok[T, E = Any](_Result[T, E]):
    value: T

    @override
    def unwrap(self) -> T:
        return self.value


@dataclass(frozen=True, slots=True)
class Err[E, T = Any](_Result[T, E]):
    value: E

    @override
    def unwrap(self) -> T:
        raise UnwrapError(f"Called Result.unwrap() on an Err, value={self.value!r}")


# ========================================================================
# ===                           Options                                ===
# ========================================================================
type Option[T] = Some[T] | Nothing[T]


class _Option[T](ABC):
    @abstractmethod
    def unwrap(self) -> T:
        """Returns the contained value. If `self` is a `Nothing`, raises an `UnwrapError`."""


@dataclass(frozen=True, slots=True)
class Some[T](_Option[T]):
    value: T

    @override
    def unwrap(self) -> T:
        return self.value


@dataclass(frozen=True, slots=True)
class Nothing[T = Any](_Option[T]):
    value: None = field(default=None, init=False)

    @override
    def unwrap(self) -> T:
        raise UnwrapError("Called Option.unwrap() on a Nothing")


NOTHING = Nothing()


# ========================================================================
# ===                           Errors                                 ===
# ========================================================================
class UnwrapError(Exception):
    @override
    def __init__(self, message: str) -> None:
        super().__init__(message)
