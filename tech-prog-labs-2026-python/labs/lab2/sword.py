from labs.lab2.combat.hit import Hit
from labs.lab2.item.weapon import Weapon


class Sword(Weapon):

    def roll_damage(self) -> Hit:
        return Hit(self.damage, False)

    @property
    def description(self) -> str:
        return f"урон {self.damage}"