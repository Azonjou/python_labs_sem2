from labs.lab2.item.armor import Armor
from labs.lab2.item.default_catalog import HUNTING_BOW, LEATHER_ARMOR
from labs.lab2.item.item_catalog import ItemCatalog
from labs.lab2.item.weapon import Weapon
from labs.lab2.kit.starter_kit_factory import StarterKitFactory


class RangerKitFactory(StarterKitFactory):

    def __init__(self, catalog: ItemCatalog) -> None:
        self._catalog = catalog

    def create_weapon(self) -> Weapon:
        return self._catalog.create_weapon(HUNTING_BOW)

    def create_armor(self) -> Armor:
        return self._catalog.create_armor(LEATHER_ARMOR)