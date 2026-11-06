from labs.lab2.item.armor import Armor
from labs.lab2.item.default_catalog import APPRENTICE_STAFF, LINEN_ROBE
from labs.lab2.item.item_catalog import ItemCatalog
from labs.lab2.item.weapon import Weapon
from labs.lab2.kit.starter_kit_factory import StarterKitFactory


class MageKitFactory(StarterKitFactory):

    def __init__(self, catalog: ItemCatalog) -> None:
        self._catalog = catalog

    def create_weapon(self) -> Weapon:
        return self._catalog.create_weapon(APPRENTICE_STAFF)

    def create_armor(self) -> Armor:
        return self._catalog.create_armor(LINEN_ROBE)
