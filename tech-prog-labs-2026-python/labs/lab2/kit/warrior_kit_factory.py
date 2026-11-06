from labs.lab2.item.armor import Armor
from labs.lab2.item.default_catalog import CHAINMAIL, TRAINING_SWORD
from labs.lab2.item.item_catalog import ItemCatalog
from labs.lab2.item.weapon import Weapon
from labs.lab2.kit.starter_kit_factory import StarterKitFactory


class WarriorKitFactory(StarterKitFactory):

    def __init__(self, catalog: ItemCatalog) -> None:
        self._catalog = catalog

    def create_weapon(self) -> Weapon:
        return self._catalog.create_weapon(TRAINING_SWORD)

    def create_armor(self) -> Armor:
        return self._catalog.create_armor(CHAINMAIL)