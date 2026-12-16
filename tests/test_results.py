from unittest.mock import Mock

import pytest

from bento import NOTHING, Err, Ok, Option, Result, Some, UnwrapError


# ========================================================================
# ===                           Results                                ===
# ========================================================================
class TestOk:
    CONTAINED_VALUE = 100

    @pytest.fixture
    def ok(self) -> Ok[int]:
        return Ok(self.CONTAINED_VALUE)

    # =========================and_()===========================
    @pytest.mark.parametrize("result", [Ok(500), Err("Late error")])
    def test_and_should_return_result(
        self, ok: Ok[int], result: Result[int, str]
    ) -> None:
        assert ok.and_(result) is result

    # =========================and_then()=======================
    def test_and_then_should_return_result_fn_result(self, ok: Ok[int]) -> None:
        assert ok.and_then(lambda x: Err(str(x))) == Err(str(self.CONTAINED_VALUE))

    def test_and_then_should_call_result_fn_once_with_contained_value(
        self, ok: Ok[int]
    ) -> None:
        result_fn = Mock()
        ok.and_then(result_fn)
        result_fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================err()============================
    def test_err_should_return_nothing(self, ok: Ok[int]) -> None:
        assert ok.err() is NOTHING

    # =========================expect()=========================
    def test_expect_should_return_contained_value(self, ok: Ok[int]) -> None:
        assert ok.expect("Testing expect") == self.CONTAINED_VALUE

    # =========================expect_err()=====================
    def test_expect_err_should_raise_unwrap_error_containing_message(
        self, ok: Ok[int]
    ) -> None:
        with pytest.raises(UnwrapError, match="Testing expect_err"):
            ok.expect_err("Testing expect_err")

    # =========================map()============================
    def test_map_should_return_ok_containing_fn_result(self, ok: Ok[int]) -> None:
        assert ok.map(lambda x: x * 2) == Ok(self.CONTAINED_VALUE * 2)

    def test_map_should_call_fn_once_with_contained_value(self, ok: Ok[int]) -> None:
        fn = Mock()
        ok.map(fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map_err()========================
    def test_map_err_should_return_self(self, ok: Ok[int]) -> None:
        assert ok.map_err(str.upper) is ok

    def test_map_err_should_not_call_fn(self, ok: Ok[int]) -> None:
        fn = Mock()
        ok.map_err(fn)
        fn.assert_not_called()

    # =========================map_or()=========================
    def test_map_or_should_return_fn_result(self, ok: Ok[int]) -> None:
        assert ok.map_or(500, lambda x: x * 2) == self.CONTAINED_VALUE * 2

    def test_map_or_should_call_fn_once_with_contained_value(self, ok: Ok[int]) -> None:
        fn = Mock()
        ok.map_or(500, fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map_or_else()====================
    def test_map_or_else_should_return_fn_result(self, ok: Ok[int]) -> None:
        assert ok.map_or_else(len, lambda x: x * 2) == self.CONTAINED_VALUE * 2

    def test_map_or_else_should_call_fn_once_with_contained_value(
        self, ok: Ok[int]
    ) -> None:
        fn = Mock()
        ok.map_or_else(len, fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    def test_map_or_else_should_not_call_default_fn(self, ok: Ok[int]) -> None:
        default_fn = Mock()
        ok.map_or_else(default_fn, lambda x: x * 2)
        default_fn.assert_not_called()

    # =========================ok()=============================
    def test_ok_should_return_some_with_contained_value(self, ok: Ok[int]) -> None:
        assert ok.ok() == Some(self.CONTAINED_VALUE)

    # =========================or_()============================
    @pytest.mark.parametrize("result", [Ok(500), Err("Late error")])
    def test_or_should_return_self(self, ok: Ok[int], result: Result[int, str]) -> None:
        assert ok.or_(result) is ok

    # =========================or_else()========================
    def test_or_else_should_return_self(self, ok: Ok[int]) -> None:
        assert ok.or_else(lambda e: Ok(e.upper())) is ok

    def test_or_else_should_not_call_result_fn(self, ok: Ok[int]) -> None:
        result_fn = Mock()
        ok.or_else(result_fn)
        result_fn.assert_not_called()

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

    # =========================unwrap_or_else()=================
    def test_unwrap_or_else_should_return_contained_value(self, ok: Ok[int]) -> None:
        assert ok.unwrap_or_else(len) == self.CONTAINED_VALUE

    def test_unwrap_or_else_should_not_call_default_fn(self, ok: Ok[int]) -> None:
        default_fn = Mock()
        ok.unwrap_or_else(default_fn)
        default_fn.assert_not_called()


class TestErr:
    CONTAINED_VALUE = "Failure"

    @pytest.fixture
    def err(self) -> Err[str]:
        return Err(self.CONTAINED_VALUE)

    # =========================and_()===========================
    @pytest.mark.parametrize("result", [Ok(500), Err("Late error")])
    def test_and_should_return_self(
        self, err: Err[str], result: Result[int, str]
    ) -> None:
        assert err.and_(result) is err

    # =========================and_then()=======================
    def test_and_then_should_return_self(self, err: Err[str]) -> None:
        assert err.and_then(lambda x: Err(str(x))) is err

    def test_and_then_should_not_call_result_fn(self, err: Err[str]) -> None:
        result_fn = Mock()
        err.and_then(result_fn)
        result_fn.assert_not_called()

    # =========================err()============================
    def test_err_should_return_some_with_contained_value(self, err: Err[str]) -> None:
        assert err.err() == Some(self.CONTAINED_VALUE)

    # =========================expect()=========================
    def test_expect_should_raise_unwrap_error_containing_message(
        self, err: Err[str]
    ) -> None:
        with pytest.raises(UnwrapError, match="Testing expect"):
            err.expect("Testing expect")

    # =========================expect_err()=====================
    def test_expect_err_should_return_contained_value(self, err: Err[str]) -> None:
        assert err.expect_err("Testing expect_err") == self.CONTAINED_VALUE

    # =========================map()============================
    def test_map_should_return_self(self, err: Err[str]) -> None:
        assert err.map(lambda x: x * 2) is err

    def test_map_should_not_call_fn(self, err: Err[str]) -> None:
        fn = Mock()
        err.map(fn)
        fn.assert_not_called()

    # =========================map_err()========================
    def test_map_err_should_return_err_containing_fn_result(
        self, err: Err[str]
    ) -> None:
        assert err.map_err(str.upper) == Err(self.CONTAINED_VALUE.upper())

    def test_map_err_should_call_fn_once_with_contained_value(
        self, err: Err[str]
    ) -> None:
        fn = Mock()
        err.map_err(fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map_or()=========================
    def test_map_or_should_return_default(self, err: Err[str]) -> None:
        assert err.map_or(500, lambda x: x * 2) == 500

    def test_map_or_should_not_call_fn(self, err: Err[str]) -> None:
        fn = Mock()
        err.map_or(500, fn)
        fn.assert_not_called()

    # =========================map_or_else()====================
    def test_map_or_else_should_return_default_fn_result(self, err: Err[str]) -> None:
        assert err.map_or_else(len, lambda x: x * 2) == len(self.CONTAINED_VALUE)

    def test_map_or_else_should_call_default_fn_once_with_contained_value(
        self, err: Err[str]
    ) -> None:
        default_fn = Mock()
        err.map_or_else(default_fn, lambda x: x * 2)
        default_fn.assert_called_once_with(self.CONTAINED_VALUE)

    def test_map_or_else_should_not_call_fn(self, err: Err[str]) -> None:
        fn = Mock()
        err.map_or_else(len, fn)
        fn.assert_not_called()

    # =========================ok()=============================
    def test_ok_should_return_nothing(self, err: Err[str]) -> None:
        assert err.ok() is NOTHING

    # =========================or_()============================
    @pytest.mark.parametrize("result", [Ok(500), Err("Late error")])
    def test_or_should_return_result(
        self, err: Err[str], result: Result[int, str]
    ) -> None:
        assert err.or_(result) is result

    # =========================or_else()========================
    def test_or_else_should_return_result_fn_result(self, err: Err[str]) -> None:
        assert err.or_else(lambda e: Err(e.upper())) == Err(
            self.CONTAINED_VALUE.upper()
        )

    def test_or_else_should_call_result_fn_once_with_contained_value(
        self, err: Err[str]
    ) -> None:
        result_fn = Mock()
        err.or_else(result_fn)
        result_fn.assert_called_once_with(self.CONTAINED_VALUE)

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

    # =========================unwrap_or_else()=================
    def test_unwrap_or_else_should_return_default_fn_result(
        self, err: Err[str]
    ) -> None:
        assert err.unwrap_or_else(len) == len(self.CONTAINED_VALUE)

    def test_unwrap_or_else_should_call_default_fn_once_with_contained_value(
        self, err: Err[str]
    ) -> None:
        default_fn = Mock()
        err.unwrap_or_else(default_fn)
        default_fn.assert_called_once_with(self.CONTAINED_VALUE)


# ========================================================================
# ===                           Options                                ===
# ========================================================================
class TestSome:
    CONTAINED_VALUE = 100

    @pytest.fixture
    def some(self) -> Some[int]:
        return Some(self.CONTAINED_VALUE)

    # =========================and_()===========================
    @pytest.mark.parametrize("option", [Some(500), NOTHING])
    def test_and_should_return_option(
        self, some: Some[int], option: Option[int]
    ) -> None:
        assert some.and_(option) is option

    # =========================and_then()=======================
    def test_and_then_should_return_option_fn_result(self, some: Some[int]) -> None:
        assert some.and_then(lambda x: Some(str(x))) == Some(str(self.CONTAINED_VALUE))

    def test_and_then_should_call_option_fn_once_with_contained_value(
        self, some: Some[int]
    ) -> None:
        option_fn = Mock()
        some.and_then(option_fn)
        option_fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================expect()=========================
    def test_expect_should_return_contained_value(self, some: Some[int]) -> None:
        assert some.expect("Testing expect") == self.CONTAINED_VALUE

    # =========================filter()=========================
    def test_filter_should_return_self_if_predicate_result_is_true(
        self, some: Some[int]
    ) -> None:
        assert some.filter(lambda _: True) is some

    def test_filter_should_return_nothing_if_predicate_result_is_false(
        self, some: Some[int]
    ) -> None:
        assert some.filter(lambda _: False) is NOTHING

    def test_filter_should_call_predicate_once_with_contained_value(
        self, some: Some[int]
    ) -> None:
        predicate = Mock()
        some.filter(predicate)
        predicate.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map()============================
    def test_map_should_return_some_containing_fn_result(self, some: Some[int]) -> None:
        assert some.map(lambda x: x * 2) == Some(self.CONTAINED_VALUE * 2)

    def test_map_should_call_fn_once_with_contained_value(
        self, some: Some[int]
    ) -> None:
        fn = Mock()
        some.map(fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map_or()=========================
    def test_map_or_should_return_fn_result(self, some: Some[int]) -> None:
        assert some.map_or(500, lambda x: x * 2) == self.CONTAINED_VALUE * 2

    def test_map_or_should_call_fn_once_with_contained_value(
        self, some: Some[int]
    ) -> None:
        fn = Mock()
        some.map_or(500, fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    # =========================map_or_else()====================
    def test_map_or_else_should_return_fn_result(self, some: Some[int]) -> None:
        assert (
            some.map_or_else(lambda: 500, lambda x: x * 2) == self.CONTAINED_VALUE * 2
        )

    def test_map_or_else_should_call_fn_once_with_contained_value(
        self, some: Some[int]
    ) -> None:
        fn = Mock()
        some.map_or_else(lambda: 500, fn)
        fn.assert_called_once_with(self.CONTAINED_VALUE)

    def test_map_or_else_should_not_call_default_fn(self, some: Some[int]) -> None:
        default_fn = Mock()
        some.map_or_else(default_fn, lambda x: x * 2)
        default_fn.assert_not_called()

    # =========================ok_or()==========================
    def test_ok_or_should_return_ok_with_contained_value(self, some: Some[int]) -> None:
        assert some.ok_or("Failure") == Ok(self.CONTAINED_VALUE)

    # =========================or_()============================
    @pytest.mark.parametrize("option", [Some(500), NOTHING])
    def test_or_should_return_self(self, some: Some[int], option: Option[int]) -> None:
        assert some.or_(option) is some

    # =========================or_else()========================
    def test_or_else_should_return_self(self, some: Some[int]) -> None:
        assert some.or_else(lambda: Some(500)) is some

    def test_or_else_should_not_call_option_fn(self, some: Some[int]) -> None:
        option_fn = Mock()
        some.or_else(option_fn)
        option_fn.assert_not_called()

    # =========================unwrap()=========================
    def test_unwrap_should_return_contained_value(self, some: Some[int]) -> None:
        assert some.unwrap() == self.CONTAINED_VALUE

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_contained_value(self, some: Some[int]) -> None:
        assert some.unwrap_or(200) == self.CONTAINED_VALUE

    # =========================unwrap_or_else()=================
    def test_unwrap_or_else_should_return_contained_value(
        self, some: Some[int]
    ) -> None:
        assert some.unwrap_or_else(lambda: 200) == self.CONTAINED_VALUE

    def test_unwrap_or_else_should_not_call_default_fn(self, some: Some[int]) -> None:
        default_fn = Mock()
        some.unwrap_or_else(default_fn)
        default_fn.assert_not_called()


class TestNothing:
    # =========================and_()===========================
    @pytest.mark.parametrize("option", [Some(500), NOTHING])
    def test_and_should_return_nothing(self, option: Option[int]) -> None:
        assert NOTHING.and_(option) is NOTHING

    # =========================and_then()=======================
    def test_and_then_should_return_nothing(self) -> None:
        assert NOTHING.and_then(lambda x: Some(str(x))) is NOTHING

    def test_and_then_should_not_call_option_fn(self) -> None:
        option_fn = Mock()
        NOTHING.and_then(option_fn)
        option_fn.assert_not_called()

    # =========================expect()=========================
    def test_expect_should_raise_unwrap_error_containing_message(self) -> None:
        with pytest.raises(UnwrapError, match="Testing expect"):
            NOTHING.expect("Testing expect")

    # =========================filter()=========================
    @pytest.mark.parametrize("predicate_result", [True, False])
    def test_filter_should_return_nothing(self, predicate_result: bool) -> None:
        assert NOTHING.filter(lambda _: predicate_result) is NOTHING

    def test_filter_should_not_call_predicate(self) -> None:
        predicate = Mock()
        NOTHING.filter(predicate)
        predicate.assert_not_called()

    # =========================map()============================
    def test_map_should_return_nothing(self) -> None:
        assert NOTHING.map(lambda x: x * 2) is NOTHING

    def test_map_should_not_call_fn(self) -> None:
        fn = Mock()
        NOTHING.map(fn)
        fn.assert_not_called()

    # =========================map_or()=========================
    def test_map_or_should_return_default(self) -> None:
        assert NOTHING.map_or(500, lambda x: x * 2) == 500

    def test_map_or_should_not_call_fn(self) -> None:
        fn = Mock()
        NOTHING.map_or(500, fn)
        fn.assert_not_called()

    # =========================map_or_else()====================
    def test_map_or_else_should_return_default_fn_result(self) -> None:
        assert NOTHING.map_or_else(lambda: 500, lambda x: x * 2) == 500

    def test_map_or_else_should_call_default_fn_once(self) -> None:
        default_fn = Mock()
        NOTHING.map_or_else(default_fn, lambda x: x * 2)
        default_fn.assert_called_once()

    def test_map_or_else_should_not_call_fn(self) -> None:
        fn = Mock()
        NOTHING.map_or_else(lambda: 500, fn)
        fn.assert_not_called()

    # =========================ok_or()==========================
    def test_ok_or_should_return_err_containing_error(self) -> None:
        assert NOTHING.ok_or("Failure") == Err("Failure")

    # =========================or_()============================
    @pytest.mark.parametrize("option", [Some(500), NOTHING])
    def test_or_should_return_option(self, option: Option[int]) -> None:
        assert NOTHING.or_(option) is option

    # =========================or_else()========================
    def test_or_else_should_return_option_fn_result(self) -> None:
        assert NOTHING.or_else(lambda: Some(500)) == Some(500)

    def test_or_else_should_call_option_fn_once(self) -> None:
        option_fn = Mock()
        NOTHING.or_else(option_fn)
        option_fn.assert_called_once()

    # =========================unwrap()=========================
    def test_unwrap_should_raise_unwrap_error(self) -> None:
        with pytest.raises(UnwrapError):
            NOTHING.unwrap()

    # =========================unwrap_or()======================
    def test_unwrap_or_should_return_default(self) -> None:
        assert NOTHING.unwrap_or(200) == 200

    # =========================unwrap_or_else()=================
    def test_unwrap_or_else_should_return_default_fn_result(self) -> None:
        assert NOTHING.unwrap_or_else(lambda: 200) == 200

    def test_unwrap_or_else_should_call_default_fn_once(self) -> None:
        default_fn = Mock()
        NOTHING.unwrap_or_else(default_fn)
        default_fn.assert_called_once()
