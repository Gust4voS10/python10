from typing import Any

def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x['power'] >= min_power, mages))

def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))

def mage_stats(mages: list[dict]) -> dict:
    powers = [m['power'] for m in mages]
    return {
        'max_power': max(powers, key=lambda x: x) if powers else 0,
        'min_power': min(powers, key=lambda x: x) if powers else 0,
        'avg_power': round(sum(powers) / len(powers), 2) if powers else 0.0
    }


def main() -> None:
    try:
        artifacts = [
            {'name': 'Echo of the Void', 'power': 94, 'type': 'helmet'},
            {'name': 'Whispering Ledger', 'power': 91, 'type': 'codex'},
            {'name': 'Sunderer of Realms', 'power': 98, 'type': 'heavy_weapon'},
        ]
    except Exception:
        print("Invalid artifact list")

    try:
        mages = [
            {'name': 'Thalric', 'power': 95, 'element': 'aether'},
            {'name': 'Zoltan', 'power': 82, 'element': 'gravity'},
            {'name': 'Lyra', 'power': 88, 'element': 'frost'},
            {'name': 'Xerxes', 'power': 74, 'element': 'plasma'},
        ]
    except Exception:
        print("Invalid mage list")

    try:
        spells = ['lightning', 'tsunami', 'fireball', 'darkness']
    except Exception:
        print("Invalid spell list")

    print("\nTESTING ARTIFACT SORTER...")

    try:
        result = artifact_sorter(artifacts)
        print("\nBefore:")
        print(artifacts)
        print("\nAfter:")
        print(result)
    except Exception:
        print("Invalid artifact list")

    print("\nTESTING MAGE FILTER...")

    try:
        print("\nBefore:")
        print(mages)
        print("\nAfter:")
        print(power_filter(mages, 70))
    except Exception:
        print("Invalid mage list")

    print("\nTESTING SPELL TRANSFORMER...")

    try:
        print("\nBefore:")
        print(spells)
        print("\nAfter:")
        print(spell_transformer(spells))
    except Exception:
        print("Invalid spell list")

    print("\nTESTING MAGE STAT CALCULATOR...")

    try:
        print("\nMage list:")
        for mage in mages:
            print(f"Name: {mage["name"]} - Power: {mage["power"]}")
        print("\nStatistics:")
        stats = mage_stats(mages)
        print(f"Most powerful mage's power level: {stats["max_power"]}")
        print(f"Least powerful mage's power level: {stats["min_power"]}")
        print(f"Average mages's power level: {stats["avg_power"]}")
    except Exception:
        print("Invalid mage list")


if __name__ == '__main__':
    main()