from __future__ import annotations

from dataclasses import dataclass

from labs.lab2.combat.battle_event import BattleEvent
from labs.lab2.combat.outcome import Outcome
from labs.lab2.combat.participant import Participant


# результат боя: кто сражался, чем все закончилось и что происходило по ходу дела
@dataclass(frozen=True)
class BattleReport:
    hero: Participant
    enemy: Participant
    outcome: Outcome
    events: tuple[BattleEvent, ...]