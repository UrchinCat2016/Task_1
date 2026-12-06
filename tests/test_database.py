from praktikum.database import Database
from tests.data import DATABASE_BUNS, DATABASE_INGREDIENTS


class TestDatabase:
    def test_available_buns(self):
        buns = Database().available_buns()

        assert [(bun.get_name(), bun.get_price()) for bun in buns] == DATABASE_BUNS

    def test_available_ingredients(self):
        ingredients = Database().available_ingredients()

        assert [
            (item.get_type(), item.get_name(), item.get_price()) for item in ingredients
        ] == DATABASE_INGREDIENTS
