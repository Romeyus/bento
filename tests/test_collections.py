from typing import ClassVar

import pytest

from bento import Map, MutMap


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
class TestMap:
    DATA: ClassVar = {"one": 1, "two": 2, "three": 3}

    @pytest.fixture
    def map(self) -> Map[str, int]:
        return Map(self.DATA)

    # =========================__bool__()=========================
    def test__bool__should_return_true_if_self_contains_data(
        self, map: Map[str, int]
    ) -> None:
        assert bool(map) is True

    def test__bool__should_return_false_if_self_does_not_contain_data(self) -> None:
        assert bool(Map[str, int]()) is False

    # =========================__contains__()=====================
    @pytest.mark.parametrize("key", ["one", "two", "three", "four"])
    def test__contains__should_return_false_if_self_does_not_contain_data(
        self, key: str
    ) -> None:
        assert (key in Map[str, int]()) is False

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__contains__should_return_true_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert (key in map) is True

    def test__contains__should_return_false_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert ("four" in map) is False


class TestMutMap:
    DATA: ClassVar = TestMap.DATA

    def map(self) -> MutMap[str, int]:
        return MutMap(self.DATA)
