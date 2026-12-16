from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, cast, override

# ========================================================================
# ===                           Results                                ===
# ========================================================================
type Result[T, E] = Ok[T, E] | Err[E, T]


class _Result[T, E](ABC):
    @abstractmethod
    def and_[U](self, result: Result[U, E]) -> Result[U, E]:
        """Returns `result`. If `self` is an `Err`, returns `self`."""

    @abstractmethod
    def and_then[U](self, result_fn: Callable[[T], Result[U, E]]) -> Result[U, E]:
        """Returns the result of `result_fn`. If `self` is an `Err`, returns `self`."""

    @abstractmethod
    def err(self) -> Option[E]:
        """Returns a `Some` with the contained value. If `self` is an `Ok`, returns `NOTHING`."""

    @abstractmethod
    def expect(self, message: str) -> T:
        """Returns the contained value. If `self` is an `Err`, raises an `UnwrapError` containing `message`."""

    @abstractmethod
    def expect_err(self, message: str) -> E:
        """Returns the contained value. If `self` is an `Ok`, raises an `UnwrapError` containing `message`."""

    @abstractmethod
    def map[U](self, fn: Callable[[T], U]) -> Result[U, E]:
        """Returns an `Ok` containing the result of `fn`. If `self` is an `Err`, returns `self`."""

    @abstractmethod
    def map_err[F](self, fn: Callable[[E], F]) -> Result[T, F]:
        """Returns an `Err` containing the result of `fn`. If `self` is an `Ok`, returns `self`."""

    @abstractmethod
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns the result of `fn` or `default`."""

    @abstractmethod
    def map_or_else[U](self, default_fn: Callable[[E], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `fn` or the result of `default_fn`."""

    @abstractmethod
    def ok(self) -> Option[T]:
        """Returns a `Some` with the contained value. If `self` is an `Err`, returns `NOTHING`."""

    @abstractmethod
    def or_[F](self, result: Result[T, F]) -> Result[T, F]:
        """Returns `result`. If `self` is an `Ok`, returns `self`."""

    @abstractmethod
    def or_else[F](self, result_fn: Callable[[E], Result[T, F]]) -> Result[T, F]:
        """Returns the result of `result_fn`. If `self` is an `Ok`, returns `self`."""

    @abstractmethod
    def unwrap(self) -> T:
        """Returns the contained value. If `self` is an `Err`, raises an `UnwrapError`."""

    @abstractmethod
    def unwrap_err(self) -> E:
        """Returns the contained value. If `self` is an `Ok`, raises an `UnwrapError`."""

    @abstractmethod
    def unwrap_or(self, default: T) -> T:
        """Returns the contained value or `default`."""

    @abstractmethod
    def unwrap_or_else(self, default_fn: Callable[[E], T]) -> T:
        """Returns the contained value or the result of `default_fn`."""


@dataclass(frozen=True, slots=True)
class Ok[T, E = Any](_Result[T, E]):
    value: T

    @override
    def and_[U](self, result: Result[U, E]) -> Result[U, E]:
        """Returns `result`."""
        return result

    @override
    def and_then[U](self, result_fn: Callable[[T], Result[U, E]]) -> Result[U, E]:
        """Returns the result of `result_fn`."""
        return result_fn(self.value)

    @override
    def err(self) -> Option[E]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def expect(self, message: str) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def expect_err(self, message: str) -> E:
        """Raises an `UnwrapError` containing `message`."""
        raise UnwrapError(message)

    @override
    def map[U](self, fn: Callable[[T], U]) -> Result[U, E]:
        """Returns a `Some` containing the result of `fn`."""
        return Ok(fn(self.value))

    @override
    def map_err[F](self, fn: Callable[[E], F]) -> Result[T, F]:
        """Returns `self`."""
        return cast(Result[T, F], self)

    @override
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns the result of `fn`."""
        return fn(self.value)

    @override
    def map_or_else[U](self, default_fn: Callable[[E], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `fn`."""
        return fn(self.value)

    @override
    def ok(self) -> Option[T]:
        """Returns a `Some` with the contained value."""
        return Some(self.value)

    @override
    def or_[F](self, result: Result[T, F]) -> Result[T, F]:
        """Returns `self`."""
        return cast(Result[T, F], self)

    @override
    def or_else[F](self, result_fn: Callable[[E], Result[T, F]]) -> Result[T, F]:
        """Returns `self`."""
        return cast(Result[T, F], self)

    @override
    def unwrap(self) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def unwrap_err(self) -> E:
        """Raises an `UnwrapError`."""
        raise UnwrapError(f"Called Result.unwrap_err() on an Ok, value={self.value!r}")

    @override
    def unwrap_or(self, default: T) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def unwrap_or_else(self, default_fn: Callable[[E], T]) -> T:
        """Returns the contained value."""
        return self.value


@dataclass(frozen=True, slots=True)
class Err[E, T = Any](_Result[T, E]):
    value: E

    @override
    def and_[U](self, result: Result[U, E]) -> Result[U, E]:
        """Returns `self`."""
        return cast(Result[U, E], self)

    @override
    def and_then[U](self, result_fn: Callable[[T], Result[U, E]]) -> Result[U, E]:
        """Returns `self`."""
        return cast(Result[U, E], self)

    @override
    def err(self) -> Option[E]:
        """Returns a `Some` with the contained value."""
        return Some(self.value)

    @override
    def expect(self, message: str) -> T:
        """Raises an `UnwrapError` containing `message`."""
        raise UnwrapError(message)

    @override
    def expect_err(self, message: str) -> E:
        """Returns the contained value."""
        return self.value

    @override
    def map[U](self, fn: Callable[[T], U]) -> Result[U, E]:
        """Returns `self`."""
        return cast(Result[U, E], self)

    @override
    def map_err[F](self, fn: Callable[[E], F]) -> Result[T, F]:
        """Returns an `Err` containing the result of `fn`."""
        return Err(fn(self.value))

    @override
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns `default`."""
        return default

    @override
    def map_or_else[U](self, default_fn: Callable[[E], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `default_fn`."""
        return default_fn(self.value)

    @override
    def ok(self) -> Option[T]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def or_[F](self, result: Result[T, F]) -> Result[T, F]:
        """Returns `result`."""
        return result

    @override
    def or_else[F](self, result_fn: Callable[[E], Result[T, F]]) -> Result[T, F]:
        """Returns the result of `result_fn`."""
        return result_fn(self.value)

    @override
    def unwrap(self) -> T:
        """Raises an `UnwrapError`."""
        raise UnwrapError(f"Called Result.unwrap() on an Err, value={self.value!r}")

    @override
    def unwrap_err(self) -> E:
        """Returns the contained value."""
        return self.value

    @override
    def unwrap_or(self, default: T) -> T:
        """Returns `default`."""
        return default

    @override
    def unwrap_or_else(self, default_fn: Callable[[E], T]) -> T:
        """Returns the result of `default_fn`."""
        return default_fn(self.value)


# ========================================================================
# ===                           Options                                ===
# ========================================================================
type Option[T] = Some[T] | Nothing[T]


class _Option[T](ABC):
    @abstractmethod
    def and_[U](self, option: Option[U]) -> Option[U]:
        """Returns `option`. If `self` is a `Nothing`, returns `NOTHING`."""

    @abstractmethod
    def and_then[U](self, option_fn: Callable[[T], Option[U]]) -> Option[U]:
        """Returns the result of `option_fn`. If `self` is a `Nothing`, returns `NOTHING`."""

    @abstractmethod
    def expect(self, message: str) -> T:
        """Returns the contained value. If `self` is a `Nothing`, raises an `UnwrapError` containing `message`."""

    @abstractmethod
    def filter(self, predicate: Callable[[T], bool]) -> Option[T]:
        """Returns `self` if `self` is a `Some` and `predicate` result is `True`, otherwise returns `NOTHING`."""

    @abstractmethod
    def map[U](self, fn: Callable[[T], U]) -> Option[U]:
        """Returns a `Some` containing the result of `fn`. If `self` is a `Nothing`, returns `NOTHING`."""

    @abstractmethod
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns the result of `fn` or `default`."""

    @abstractmethod
    def map_or_else[U](self, default_fn: Callable[[], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `fn` or the result of `default_fn`."""

    @abstractmethod
    def ok_or[E](self, error: E) -> Result[T, E]:
        """Returns an `Ok` with the contained value. If `self` is a `Nothing`, returns an `Err` containing `error`."""

    @abstractmethod
    def or_(self, option: Option[T]) -> Option[T]:
        """Returns `option`. If `self` is a `Some`, returns `self`."""

    @abstractmethod
    def or_else(self, option_fn: Callable[[], Option[T]]) -> Option[T]:
        """Returns the result of `option_fn`. If `self` is a `Some`, returns `self`."""

    @abstractmethod
    def unwrap(self) -> T:
        """Returns the contained value. If `self` is a `Nothing`, raises an `UnwrapError`."""

    @abstractmethod
    def unwrap_or(self, default: T) -> T:
        """Returns the contained value or `default`."""

    @abstractmethod
    def unwrap_or_else(self, default_fn: Callable[[], T]) -> T:
        """Returns the contained value or the result of `default_fn`."""


@dataclass(frozen=True, slots=True)
class Some[T](_Option[T]):
    value: T

    @override
    def and_[U](self, option: Option[U]) -> Option[U]:
        """Returns `option`."""
        return option

    @override
    def and_then[U](self, option_fn: Callable[[T], Option[U]]) -> Option[U]:
        """Returns the result of `option_fn`."""
        return option_fn(self.value)

    @override
    def expect(self, message: str) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def filter(self, predicate: Callable[[T], bool]) -> Option[T]:
        """Returns `self` if `predicate` result is `True`, otherwise returns `NOTHING`."""
        return self if predicate(self.value) else NOTHING

    @override
    def map[U](self, fn: Callable[[T], U]) -> Option[U]:
        """Returns a `Some` containing the result of `fn`."""
        return Some(fn(self.value))

    @override
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns the result of `fn`."""
        return fn(self.value)

    @override
    def map_or_else[U](self, default_fn: Callable[[], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `fn`."""
        return fn(self.value)

    @override
    def ok_or[E](self, error: E) -> Result[T, E]:
        """Returns an `Ok` with the contained value."""
        return Ok(self.value)

    @override
    def or_(self, option: Option[T]) -> Option[T]:
        """Returns `self`."""
        return self

    @override
    def or_else(self, option_fn: Callable[[], Option[T]]) -> Option[T]:
        """Returns `self`."""
        return self

    @override
    def unwrap(self) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def unwrap_or(self, default: T) -> T:
        """Returns the contained value."""
        return self.value

    @override
    def unwrap_or_else(self, default_fn: Callable[[], T]) -> T:
        """Returns the contained value."""
        return self.value


@dataclass(frozen=True, slots=True)
class Nothing[T = Any](_Option[T]):
    value: None = field(default=None, init=False)

    @override
    def and_[U](self, option: Option[U]) -> Option[U]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def and_then[U](self, option_fn: Callable[[T], Option[U]]) -> Option[U]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def expect(self, message: str) -> T:
        """Raises an `UnwrapError` containing `message`."""
        raise UnwrapError(message)

    @override
    def filter(self, predicate: Callable[[T], bool]) -> Option[T]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def map[U](self, fn: Callable[[T], U]) -> Option[U]:
        """Returns `NOTHING`."""
        return NOTHING

    @override
    def map_or[U](self, default: U, fn: Callable[[T], U]) -> U:
        """Returns `default`."""
        return default

    @override
    def map_or_else[U](self, default_fn: Callable[[], U], fn: Callable[[T], U]) -> U:
        """Returns the result of `default_fn`."""
        return default_fn()

    @override
    def ok_or[E](self, error: E) -> Result[T, E]:
        """Returns an `Err` containing `error`."""
        return Err(error)

    @override
    def or_(self, option: Option[T]) -> Option[T]:
        """Returns `option`."""
        return option

    @override
    def or_else(self, option_fn: Callable[[], Option[T]]) -> Option[T]:
        """Returns the result of `option_fn`."""
        return option_fn()

    @override
    def unwrap(self) -> T:
        """Raises an `UnwrapError`."""
        raise UnwrapError("Called Option.unwrap() on a Nothing")

    @override
    def unwrap_or(self, default: T) -> T:
        """Returns `default`."""
        return default

    @override
    def unwrap_or_else(self, default_fn: Callable[[], T]) -> T:
        """Returns the result of `default_fn`."""
        return default_fn()


NOTHING = Nothing()


# ========================================================================
# ===                           Errors                                 ===
# ========================================================================
class UnwrapError(Exception):
    """Raised when unwrapping a contained value from a `Result` or `Option` fails."""

    @override
    def __init__(self, message: str) -> None:
        super().__init__(message)
