# Genshin Artifact Simulator
import random

# Artifact slots

class ArtifactPiece:
    def __init__(self, piece_type, possible_main_stats, possible_sub_stats):
        self.piece_type = piece_type
        self.possible_main_stats = possible_main_stats
        self.possible_sub_stats = possible_sub_stats
        self.main_stat = None
        self.sub_stats = []
        
    def generate_base_substat_value(self, substat, upgrade_level=0):
        # Define base and upgrade value tiers for different substat types
        stat_upgrade_tiers = {
            # Percentage stats
            'HP%': {
                'base': (4.0, 6.2),
                'upgrades': [(0.8, 1.2), (1.0, 1.5), (1.2, 1.8), (1.4, 2.0), (1.6, 2.2)]
            },
            'ATK%': {
                'base': (4.0, 6.2),
                'upgrades': [(0.8, 1.2), (1.0, 1.5), (1.2, 1.8), (1.4, 2.0), (1.6, 2.2)]
            },
            'DEF%': {
                'base': (4.0, 6.2),
                'upgrades': [(0.8, 1.2), (1.0, 1.5), (1.2, 1.8), (1.4, 2.0), (1.6, 2.2)]
            },
            'CRIT Rate': {
                'base': (3.1, 4.4),
                'upgrades': [(0.6, 0.8), (0.7, 1.0), (0.8, 1.2), (1.0, 1.4), (1.2, 1.6)]
            },
            'CRIT DMG': {
                'base': (6.2, 8.8),
                'upgrades': [(1.2, 1.6), (1.4, 2.0), (1.6, 2.2), (1.8, 2.4), (2.0, 2.6)]
            },
            'Energy Recharge': {
                'base': (4.5, 6.5),
                'upgrades': [(0.8, 1.2), (1.0, 1.5), (1.2, 1.8), (1.4, 2.0), (1.6, 2.2)]
            },
            
            # Flat stats
            'HP': {
                'base': (254, 381),
                'upgrades': [(50, 80), (60, 90), (70, 100), (80, 110), (90, 120)]
            },
            'ATK': {
                'base': (16, 23),
                'upgrades': [(3, 5), (4, 6), (5, 7), (6, 8), (7, 9)]
            },
            'DEF': {
                'base': (19, 28),
                'upgrades': [(4, 6), (5, 7), (6, 8), (7, 9), (8, 10)]
            },
            'Elemental Mastery': {
                'base': (19, 28),
                'upgrades': [(4, 6), (5, 7), (6, 8), (7, 9), (8, 10)]
            }
        }
        
        # If substat not in predefined ranges, use a default range
        if substat not in stat_upgrade_tiers:
            return round(random.uniform(10, 30), 1)
        
        # Generate base value or upgrade value based on upgrade level
        if upgrade_level == 0:
            # Base value
            min_val, max_val = stat_upgrade_tiers[substat]['base']
            return round(random.uniform(min_val, max_val), 1)
        elif 1 <= upgrade_level <= 5:
            # Upgrade value
            min_val, max_val = stat_upgrade_tiers[substat]['upgrades'][upgrade_level - 1]
            return round(random.uniform(min_val, max_val), 1)
        else:
            # Invalid upgrade level
            return 0

    def roll_main_stat(self):
        # Choose a random main stat
        self.main_stat = random.choice(self.possible_main_stats)
        return self.main_stat

    def roll_sub_stats(self):
        # Randomly choose 4 unique substats
        num_substats = random.randint(3, 4)
        sub_stats = random.sample(self.possible_sub_stats, num_substats)
        
        # Generate base values for each substat
        sub_stats_with_values = []
        for substat in sub_stats:
            base_value = self.generate_base_substat_value(substat, 0)
            sub_stats_with_values.append({
                'name': substat,
                'base_value': base_value,
                'upgrades': [base_value]
            })
        
        self.sub_stats = sub_stats_with_values
        return sub_stats_with_values

artifactPieces = {
    "Flower": ArtifactPiece("Flower", ["HP (4780)"], ["HP%", "ATK", "ATK%", "DEF", "DEF%", "Energy Recharge", "Elemental Mastery", "CritRate", "CritDMG"]),
    "Feather": ArtifactPiece("Feather", ["ATK (311)"], ["HP%", "ATK", "ATK%", "DEF", "DEF%", "Energy Recharge", "Elemental Mastery", "CritRate", "CritDMG"]),
    "Sands": ArtifactPiece("Sands", ["HP% (46.6)", "ATK% (46.6)", "DEF% (58.3)", "Energy Recharge (51.8)", "Elemental Mastery (187)"], ["HP", "ATK", "ATK%", "DEF", "DEF%", "Energy Recharge", "Elemental Mastery", "CritRate", "CritDMG"]),
    "Goblet": ArtifactPiece("Goblet", ["HP% (46.6)", "ATK% (46.6)", "DEF% (58.3)", "Elemental Mastery (187)", "Pyro DMG (46.6)", "Hydro DMG (46.6)", "Cryo DMG (46.6)", "Electro DMG (46.6)", "Anemo DMG (46.6)", "Geo DMG (46.6)", "Physical DMG (46.6)" , "Energy Recharge (51.8)"], ["ATK", "ATK%", "DEF", "DEF%", "HP%", "HP", "Energy Recharge", "Elemental Mastery", "CritRate", "CritDMG"]),
    "Circlet": ArtifactPiece("Circlet", ["HP% (46.6%)", "ATK% (46.6%)", "DEF% (46.6%)", "CRIT Rate (31.1%)", "CRIT DMG (62.2%)", "Energy Recharge (51.8)", "Healing Bonus (35.9)", "Elemental Mastery (187)"], ["ATK", "ATK%", "DEF", "DEF%", "HP%", "HP", "Energy Recharge", "Elemental Mastery", "CritRate", "CritDMG"])
}

## Runs per day

for days in range(1, 5):
    print(f"\n =========== Day: {days} ===========\n")
    for runs in range(1, 4):
        artifactNumber = random.random()
        print(f"\nRun: {runs}\n")
        if artifactNumber < 0.10:
            artifacts = [random.choice(list(artifactPieces.values())) for _ in range(4)]
            for i, arti in enumerate(artifacts, 1):
                main_stat = arti.roll_main_stat()
                sub_stats = arti.roll_sub_stats()
                print(f"{arti.piece_type} - {main_stat}")
                # Simulate 5 potential upgrades
                for upgrade_round in range(5):
                    # Randomly select a substat to upgrade
                    if sub_stats:
                        upgrade_index = random.randint(0, len(sub_stats) - 1)
                        
                        # Generate upgrade value
                        upgrade_value = arti.generate_base_substat_value(sub_stats[upgrade_index]['name'], upgrade_round + 1)
                
                # Print substats with base and upgrade values
                for substat in sub_stats:
                    print(f"	{substat['name']}: {substat['base_value']}")
        elif artifactNumber < 0.50:
            artifacts = [random.choice(list(artifactPieces.values())) for _ in range(3)]
            for i, arti in enumerate(artifacts, 1):
                main_stat = arti.roll_main_stat()
                sub_stats = arti.roll_sub_stats()
                print(f"{arti.piece_type} - {main_stat}")
                # Simulate 5 potential upgrades
                for upgrade_round in range(5):
                    # Randomly select a substat to upgrade
                    if sub_stats:
                        upgrade_index = random.randint(0, len(sub_stats) - 1)
                        
                        # Generate upgrade value
                        upgrade_value = arti.generate_base_substat_value(sub_stats[upgrade_index]['name'], upgrade_round + 1)
                
                        # Add upgrade value to the list of upgrades for this substat
                        sub_stats[upgrade_index]['upgrades'].append(upgrade_value)
                
                # Print substats with base and upgrade values
                for substat in sub_stats:
                    print(f"	{substat['name']}: {substat['base_value']}, Upgrades: {substat['upgrades']}")
        else:
            artifacts = [random.choice(list(artifactPieces.values())) for _ in range(2)]
            for i, arti in enumerate(artifacts, 1):
                main_stat = arti.roll_main_stat()
                sub_stats = arti.roll_sub_stats()
                print(f"{arti.piece_type} - {main_stat}")
                # Simulate 5 potential upgrades
                for upgrade_round in range(5):
                    # Randomly select a substat to upgrade
                    if sub_stats:
                        upgrade_index = random.randint(0, len(sub_stats) - 1)
                        
                        # Generate upgrade value
                        upgrade_value = arti.generate_base_substat_value(sub_stats[upgrade_index]['name'], upgrade_round + 1)
                
                        # Add upgrade value to the list of upgrades for this substat
                        sub_stats[upgrade_index]['upgrades'].append(upgrade_value)
                
                # Print substats with base and upgrade values
                for substat in sub_stats:
                    print(f"	{substat['name']}: {substat['base_value']}")
            
        
# Add a character as the base for the modifications (Function)
# Add a weapon as the base for the modifications (Function)
# Break the simulation if all piece upgrades to the "good rolls"