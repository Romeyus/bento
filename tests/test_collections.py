from typing import ClassVar

import pytest

from bento import NOTHING, Map, MutMap, Some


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

    # =========================__getitem__()=====================
    @pytest.mark.parametrize("key", ["one", "two", "three", "four"])
    def test__getitem__should_raise_key_error_if_self_does_not_contain_data(
        self, key: str
    ) -> None:
        with pytest.raises(KeyError):
            Map[str, int]()[key]

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__getitem__should_return_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map[key] == self.DATA[key]

    def test__getitem__should_raise_key_error_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        with pytest.raises(KeyError):
            map["four"]

    # =========================__iter__()=======================
    def test__iter__should_return_iterator_of_keys(self, map: Map[str, int]) -> None:
        assert tuple(iter(map)) == tuple(iter(self.DATA))

    # =========================__len__()========================
    def test__len__should_return_zero_if_self_does_not_contain_data(self) -> None:
        assert len(Map[str, int]()) == 0

    def test__len__should_return_length(self, map: Map[str, int]) -> None:
        assert len(map) == len(self.DATA)

    # =========================get()===========================
    @pytest.mark.parametrize("key", ["one", "two", "three", "four"])
    def test_get_should_return_nothing_if_self_does_not_contain_data(
        self, key: str
    ) -> None:
        assert Map[str, int]().get(key) is NOTHING

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_get_should_return_some_with_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map.get(key) == Some(self.DATA[key])

    def test_get_should_return_nothing_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert map.get("four") is NOTHING


class TestMutMap:
    DATA: ClassVar = TestMap.DATA

    @pytest.fixture
    def map(self) -> MutMap[str, int]:
        return MutMap(self.DATA)

    # =========================__delitem__====================
    @pytest.mark.parametrize("key", ["one", "two", "three", "four"])
    def test__delitem__should_raise_key_error_if_self_does_not_contain_data(
        self, key: str
    ) -> None:
        with pytest.raises(KeyError):
            del MutMap[str, int]()[key]

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__delitem__should_remove_key_if_key_is_in_self(
        self, map: MutMap[str, int], key: str
    ) -> None:
        del map[key]
        assert key not in map

    def test__delitem__should_raise_key_error_if_key_is_not_in_map(
        self, map: MutMap[str, int]
    ) -> None:
        with pytest.raises(KeyError):
            del map["four"]

    # =========================__setitem__()===================
    @pytest.mark.parametrize(
        "key, value", [("one", 100), ("two", 200), ("three", 300), ("four", 400)]
    )
    def test__setitem__should_set_key_to_value(
        self, map: MutMap[str, int], key: str, value: int
    ) -> None:
        map[key] = value
        assert map[key] == value
