from labs.lab2.enemy.dragon import Dragon
from labs.lab2.enemy.enemy import Enemy
from labs.lab2.item.default_catalog import DAWN_BLADE, DRAGONSCALE_ARMOR
from labs.lab2.item.item_catalog import ItemCatalog
from labs.lab2.world.location import Location


class DragonLair(Location):

    CODE = "dragon-lair"

    def __init__(self, catalog: ItemCatalog) -> None:
        super().__init__(DragonLair.CODE, "Логово дракона", 5, catalog)

    def _create_enemy(self) -> Enemy:
        return Dragon()

    @property
    def _loot_table(self) -> tuple[str, ...]:
        return (DAWN_BLADE, DRAGONSCALE_ARMOR)