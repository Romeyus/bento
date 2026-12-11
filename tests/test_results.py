import pytest

from bento import NOTHING, Err, Ok, Some, UnwrapError


# ========================================================================
# ===                           Results                                ===
# ========================================================================
class TestOk:
    CONTAINED_VALUE = 100

    @pytest.fixture
    def ok(self) -> Ok[int]:
        return Ok(self.CONTAINED_VALUE)

    # =========================unwrap()=========================
    def test_unwrap_should_return_contained_value(self, ok: Ok[int]) -> None:
        assert ok.unwrap() == self.CONTAINED_VALUE


class TestErr:
    CONTAINED_VALUE = "Failure"

    @pytest.fixture
    def err(self) -> Err[str]:
        return Err(self.CONTAINED_VALUE)

    # =========================unwrap()=========================
    def test_unwrap_should_raise_unwrap_error(self, err: Err[str]) -> None:
        with pytest.raises(UnwrapError):
            err.unwrap()


# ========================================================================
# ===                           Options                                ===
# ========================================================================
class TestSome:
    CONTAINED_VALUE = 100

    @pytest.fixture
    def some(self) -> Some[int]:
        return Some(self.CONTAINED_VALUE)

    # =========================unwrap()=========================
    def test_unwrap_should_return_contained_value(self, some: Some[int]) -> None:
        assert some.unwrap() == self.CONTAINED_VALUE


class TestNothing:
    # =========================unwrap()=========================
    def test_unwrap_should_raise_unwrap_error(self) -> None:
        with pytest.raises(UnwrapError):
            NOTHING.unwrap()
