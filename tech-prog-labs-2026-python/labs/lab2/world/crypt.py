from labs.lab2.enemy.enemy import Enemy
from labs.lab2.enemy.skeleton import Skeleton
from labs.lab2.item.default_catalog import BONE_BOW, CRYPT_MAIL, KNIGHT_BLADE, NECROMANCER_STAFF
from labs.lab2.item.item_catalog import ItemCatalog
from labs.lab2.world.location import Location


class Crypt(Location):

    CODE = "crypt"

    def __init__(self, catalog: ItemCatalog) -> None:
        super().__init__(Crypt.CODE, "Заброшенный склеп", 3, catalog)

    def _create_enemy(self) -> Enemy:
        return Skeleton()

    @property
    def _loot_table(self) -> tuple[str, ...]:
        return (KNIGHT_BLADE, BONE_BOW, NECROMANCER_STAFF, CRYPT_MAIL)