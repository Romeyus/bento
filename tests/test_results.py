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

    # =========================unwrap_err()=====================
    def test_unwrap_err_should_raise_unwrap_error(self, ok: Ok[int]) -> None:
        with pytest.raises(UnwrapError):
            ok.unwrap_err()

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_contained_value(self, ok: Ok[int]) -> None:
        assert ok.unwrap_or(200) == self.CONTAINED_VALUE


class TestErr:
    CONTAINED_VALUE = "Failure"

    @pytest.fixture
    def err(self) -> Err[str]:
        return Err(self.CONTAINED_VALUE)

    # =========================unwrap()=========================
    def test_unwrap_should_raise_unwrap_error(self, err: Err[str]) -> None:
        with pytest.raises(UnwrapError):
            err.unwrap()

    # =========================unwrap_err()=====================
    def test_unwrap_err_should_return_contained_value(self, err: Err[str]) -> None:
        assert err.unwrap_err() == self.CONTAINED_VALUE

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_default(self, err: Err[str]) -> None:
        assert err.unwrap_or(200) == 200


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

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_contained_value(self, some: Some[int]) -> None:
        assert some.unwrap_or(200) == self.CONTAINED_VALUE


class TestNothing:
    # =========================unwrap()=========================
    def test_unwrap_should_raise_unwrap_error(self) -> None:
        with pytest.raises(UnwrapError):
            NOTHING.unwrap()

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_default(self) -> None:
        assert NOTHING.unwrap_or(200) == 200
