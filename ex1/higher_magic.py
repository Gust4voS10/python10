from collections.abc import Callable

def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined

def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    return lambda target, power: base_spell(target, power * multiplier)

def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def wrapper(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return wrapper

def spell_sequence(spells: list[Callable]) -> Callable:
    return lambda target, power: [s(target, power) for s in spells]


if __name__ == "__main__":
    mages = [
        {'name': 'Thalric', 'power': 95, 'element': 'aether'},
        {'name': 'Zoltan', 'power': 82, 'element': 'gravity'}
    ]
    
    artifacts = [
        {'name': 'Sunderer of Realms', 'power': 98, 'type': 'heavy_weapon'},
        {'name': 'Temporal Hourglass', 'power': 89, 'type': 'trinket'}
    ]

    fire_bolt = lambda t, p: f"Lançando Fire Bolt em {t} com {p} de dano!"
    ice_nova = lambda t, p: f"Congelando {t} com uma Ice Nova de poder {p}!"

    print(f"--- Início do Duelo: {mages[0]['name']} vs {mages[1]['name']} ---")

    boosted_fire = power_amplifier(fire_bolt, 2)
    print(f"\n[Amplifier]: {boosted_fire('Dummy', mages[0]['power'])}")

    dual_cast = spell_combiner(fire_bolt, ice_nova)
    print(f"\n[Combiner]: Resultado: {dual_cast('Hydra', 50)}")

    high_level_check = lambda t, p: p > 90
    elite_spell = conditional_caster(high_level_check, ice_nova)
    
    print(f"\n[Conditional] {mages[0]['name']} (Poder {mages[0]['power']}): {elite_spell('Inimigo', mages[0]['power'])}")
    print(f"[Conditional] {mages[1]['name']} (Poder {mages[1]['power']}): {elite_spell('Inimigo', mages[1]['power'])}")

    combo_list = [fire_bolt, ice_nova, fire_bolt]
    barrage = spell_sequence(combo_list)
    print(f"\n[Sequence] Combo de 3 feitiços:")
    for result in barrage("Boss Final", 100):
        print(f" - {result}")