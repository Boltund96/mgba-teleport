import json
import os
import socket
import tkinter as tk
from tkinter import ttk, messagebox

HOST, PORT = "127.0.0.1", 8888
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lokacje.json")

# Nazwy map FireRed/LeafGreen: (grupa, numer) -> nazwa
MAP_NAMES = {
    (0, 0): 'Battle Colosseum 2P',
    (0, 1): 'Trade Center',
    (0, 2): 'Record Corner',
    (0, 3): 'Battle Colosseum 4P',
    (0, 4): 'Union Room',
    (1, 0): 'Viridian Forest',
    (1, 1): 'Mt Moon 1F',
    (1, 2): 'Mt Moon B1F',
    (1, 3): 'Mt Moon B2F',
    (1, 4): 'S.S. Anne Exterior',
    (1, 5): 'S.S. Anne 1F Corridor',
    (1, 6): 'S.S. Anne 2F Corridor',
    (1, 7): 'S.S. Anne 3F Corridor',
    (1, 8): 'S.S. Anne B1F Corridor',
    (1, 9): 'S.S. Anne Deck',
    (1, 10): 'S.S. Anne Kitchen',
    (1, 11): "S.S. Anne Captain's Office",
    (1, 12): 'S.S. Anne 1F Room 1',
    (1, 13): 'S.S. Anne 1F Room 2',
    (1, 14): 'S.S. Anne 1F Room 3',
    (1, 15): 'S.S. Anne 1F Room 4',
    (1, 16): 'S.S. Anne 1F Room 5',
    (1, 17): 'S.S. Anne 1F Room 7',
    (1, 18): 'S.S. Anne 2F Room 1',
    (1, 19): 'S.S. Anne 2F Room 2',
    (1, 20): 'S.S. Anne 2F Room 3',
    (1, 21): 'S.S. Anne 2F Room 4',
    (1, 22): 'S.S. Anne 2F Room 5',
    (1, 23): 'S.S. Anne 2F Room 6',
    (1, 24): 'S.S. Anne B1F Room 1',
    (1, 25): 'S.S. Anne B1F Room 2',
    (1, 26): 'S.S. Anne B1F Room 3',
    (1, 27): 'S.S. Anne B1F Room 4',
    (1, 28): 'S.S. Anne B1F Room 5',
    (1, 29): 'S.S. Anne 1F Room 6',
    (1, 30): 'Underground Path North Entrance',
    (1, 31): 'Underground Path North-South Tunnel',
    (1, 32): 'Underground Path South Entrance',
    (1, 33): 'Underground Path West Entrance',
    (1, 34): 'Underground Path West-East Tunnel',
    (1, 35): 'Underground Path East Entrance',
    (1, 36): "Diglett's Cave North Entrance",
    (1, 37): "Diglett's Cave B1F",
    (1, 38): "Diglett's Cave South Entrance",
    (1, 39): 'Victory Road 1F',
    (1, 40): 'Victory Road 2F',
    (1, 41): 'Victory Road 3F',
    (1, 42): 'Rocket Hideout B1F',
    (1, 43): 'Rocket Hideout B2F',
    (1, 44): 'Rocket Hideout B3F',
    (1, 45): 'Rocket Hideout B4F',
    (1, 46): 'Rocket Hideout Elevator',
    (1, 47): 'Silph Co. 1F',
    (1, 48): 'Silph Co. 2F',
    (1, 49): 'Silph Co. 3F',
    (1, 50): 'Silph Co. 4F',
    (1, 51): 'Silph Co. 5F',
    (1, 52): 'Silph Co. 6F',
    (1, 53): 'Silph Co. 7F',
    (1, 54): 'Silph Co. 8F',
    (1, 55): 'Silph Co. 9F',
    (1, 56): 'Silph Co. 10F',
    (1, 57): 'Silph Co. 11F',
    (1, 58): 'Silph Co. Elevator',
    (1, 59): 'Pokémon Mansion 1F',
    (1, 60): 'Pokémon Mansion 2F',
    (1, 61): 'Pokémon Mansion 3F',
    (1, 62): 'Pokémon Mansion B1F',
    (1, 63): 'Safari Zone Center',
    (1, 64): 'Safari Zone East',
    (1, 65): 'Safari Zone North',
    (1, 66): 'Safari Zone West',
    (1, 67): 'Safari Zone Center Rest House',
    (1, 68): 'Safari Zone East Rest House',
    (1, 69): 'Safari Zone North Rest House',
    (1, 70): 'Safari Zone West Rest House',
    (1, 71): 'Safari Zone Secret House',
    (1, 72): 'Cerulean Cave 1F',
    (1, 73): 'Cerulean Cave 2F',
    (1, 74): 'Cerulean Cave B1F',
    (1, 75): "Pokémon League Lorelei's Room",
    (1, 76): "Pokémon League Bruno's Room",
    (1, 77): "Pokémon League Agatha's Room",
    (1, 78): "Pokémon League Lance's Room",
    (1, 79): "Pokémon League Champion's Room",
    (1, 80): 'Pokémon League Hall Of Fame',
    (1, 81): 'Rock Tunnel 1F',
    (1, 82): 'Rock Tunnel B1F',
    (1, 83): 'Seafoam Islands 1F',
    (1, 84): 'Seafoam Islands B1F',
    (1, 85): 'Seafoam Islands B2F',
    (1, 86): 'Seafoam Islands B3F',
    (1, 87): 'Seafoam Islands B4F',
    (1, 88): 'Pokémon Tower 1F',
    (1, 89): 'Pokémon Tower 2F',
    (1, 90): 'Pokémon Tower 3F',
    (1, 91): 'Pokémon Tower 4F',
    (1, 92): 'Pokémon Tower 5F',
    (1, 93): 'Pokémon Tower 6F',
    (1, 94): 'Pokémon Tower 7F',
    (1, 95): 'Power Plant',
    (1, 96): 'Mt. Ember Ruby Path B4F',
    (1, 97): 'Mt. Ember Exterior',
    (1, 98): 'Mt. Ember Summit Path 1F',
    (1, 99): 'Mt. Ember Summit Path 2F',
    (1, 100): 'Mt. Ember Summit Path 3F',
    (1, 101): 'Mt. Ember Summit',
    (1, 102): 'Mt. Ember Ruby Path B5F',
    (1, 103): 'Mt. Ember Ruby Path 1F',
    (1, 104): 'Mt. Ember Ruby Path B1F',
    (1, 105): 'Mt. Ember Ruby Path B2F',
    (1, 106): 'Mt. Ember Ruby Path B3F',
    (1, 107): 'Mt. Ember Ruby Path B1F Stairs',
    (1, 108): 'Mt. Ember Ruby Path B2F Stairs',
    (1, 109): 'Three Island Berry Forest',
    (1, 110): 'Four Island Icefall Cave Entrance',
    (1, 111): 'Four Island Icefall Cave 1F',
    (1, 112): 'Four Island Icefall Cave B1F',
    (1, 113): 'Four Island Icefall Cave Back',
    (1, 114): 'Five Island Rocket Warehouse',
    (1, 115): 'Six Island Dotted Hole 1F',
    (1, 116): 'Six Island Dotted Hole B1F',
    (1, 117): 'Six Island Dotted Hole B2F',
    (1, 118): 'Six Island Dotted Hole B3F',
    (1, 119): 'Six Island Dotted Hole B4F',
    (1, 120): 'Six Island Dotted Hole Sapphire Room',
    (1, 121): 'Six Island Pattern Bush',
    (1, 122): 'Six Island Altering Cave',
    (2, 0): 'Navel Rock Exterior',
    (2, 1): 'Trainer Tower 1F',
    (2, 2): 'Trainer Tower 2F',
    (2, 3): 'Trainer Tower 3F',
    (2, 4): 'Trainer Tower 4F',
    (2, 5): 'Trainer Tower 5F',
    (2, 6): 'Trainer Tower 6F',
    (2, 7): 'Trainer Tower 7F',
    (2, 8): 'Trainer Tower 8F',
    (2, 9): 'Trainer Tower Roof',
    (2, 10): 'Trainer Tower Lobby',
    (2, 11): 'Trainer Tower Elevator',
    (2, 12): 'Five Island Lost Cave Entrance',
    (2, 13): 'Five Island Lost Cave Room 1',
    (2, 14): 'Five Island Lost Cave Room 2',
    (2, 15): 'Five Island Lost Cave Room 3',
    (2, 16): 'Five Island Lost Cave Room 4',
    (2, 17): 'Five Island Lost Cave Room 5',
    (2, 18): 'Five Island Lost Cave Room 6',
    (2, 19): 'Five Island Lost Cave Room 7',
    (2, 20): 'Five Island Lost Cave Room 8',
    (2, 21): 'Five Island Lost Cave Room 9',
    (2, 22): 'Five Island Lost Cave Room 10',
    (2, 23): 'Five Island Lost Cave Room 11',
    (2, 24): 'Five Island Lost Cave Room 12',
    (2, 25): 'Five Island Lost Cave Room 13',
    (2, 26): 'Five Island Lost Cave Room 14',
    (2, 27): 'Seven Island Tanoby Ruins Monean Chamber',
    (2, 28): 'Seven Island Tanoby Ruins Liptoo Chamber',
    (2, 29): 'Seven Island Tanoby Ruins Weepth Chamber',
    (2, 30): 'Seven Island Tanoby Ruins Dilford Chamber',
    (2, 31): 'Seven Island Tanoby Ruins Scufib Chamber',
    (2, 32): 'Seven Island Tanoby Ruins Rixy Chamber',
    (2, 33): 'Seven Island Tanoby Ruins Viapois Chamber',
    (2, 34): 'Three Island Dunsparce Tunnel',
    (2, 35): 'Seven Island Sevault Canyon Tanoby Key',
    (2, 36): 'Navel Rock 1F',
    (2, 37): 'Navel Rock Summit',
    (2, 38): 'Navel Rock Base',
    (2, 39): 'Navel Rock Summit Path 2F',
    (2, 40): 'Navel Rock Summit Path 3F',
    (2, 41): 'Navel Rock Summit Path 4F',
    (2, 42): 'Navel Rock Summit Path 5F',
    (2, 43): 'Navel Rock Base Path B1F',
    (2, 44): 'Navel Rock Base Path B2F',
    (2, 45): 'Navel Rock Base Path B3F',
    (2, 46): 'Navel Rock Base Path B4F',
    (2, 47): 'Navel Rock Base Path B5F',
    (2, 48): 'Navel Rock Base Path B6F',
    (2, 49): 'Navel Rock Base Path B7F',
    (2, 50): 'Navel Rock Base Path B8F',
    (2, 51): 'Navel Rock Base Path B9F',
    (2, 52): 'Navel Rock Base Path B10F',
    (2, 53): 'Navel Rock Base Path B11F',
    (2, 54): 'Navel Rock B1F',
    (2, 55): 'Navel Rock Fork',
    (2, 56): 'Birth Island Exterior',
    (2, 57): 'One Island Kindle Road Ember Spa',
    (2, 58): 'Birth Island Harbor',
    (2, 59): 'Navel Rock Harbor',
    (3, 0): 'Pallet Town',
    (3, 1): 'Viridian City',
    (3, 2): 'Pewter City',
    (3, 3): 'Cerulean City',
    (3, 4): 'Lavender Town',
    (3, 5): 'Vermilion City',
    (3, 6): 'Celadon City',
    (3, 7): 'Fuchsia City',
    (3, 8): 'Cinnabar Island',
    (3, 9): 'Indigo Plateau Exterior',
    (3, 10): 'Saffron City',
    (3, 11): 'Saffron City Connection',
    (3, 12): 'One Island',
    (3, 13): 'Two Island',
    (3, 14): 'Three Island',
    (3, 15): 'Four Island',
    (3, 16): 'Five Island',
    (3, 17): 'Seven Island',
    (3, 18): 'Six Island',
    (3, 19): 'Route 1',
    (3, 20): 'Route 2',
    (3, 21): 'Route 3',
    (3, 22): 'Route 4',
    (3, 23): 'Route 5',
    (3, 24): 'Route 6',
    (3, 25): 'Route 7',
    (3, 26): 'Route 8',
    (3, 27): 'Route 9',
    (3, 28): 'Route 10',
    (3, 29): 'Route 11',
    (3, 30): 'Route 12',
    (3, 31): 'Route 13',
    (3, 32): 'Route 14',
    (3, 33): 'Route 15',
    (3, 34): 'Route 16',
    (3, 35): 'Route 17',
    (3, 36): 'Route 18',
    (3, 37): 'Route 19',
    (3, 38): 'Route 20',
    (3, 39): 'Route 21 North',
    (3, 40): 'Route 21 South',
    (3, 41): 'Route 22',
    (3, 42): 'Route 23',
    (3, 43): 'Route 24',
    (3, 44): 'Route 25',
    (3, 45): 'One Island Kindle Road',
    (3, 46): 'One Island Treasure Beach',
    (3, 47): 'Two Island Cape Brink',
    (3, 48): 'Three Island Bond Bridge',
    (3, 49): 'Three Island Port',
    (3, 50): 'Prototype Sevii Isle 6',
    (3, 51): 'Prototype Sevii Isle 7',
    (3, 52): 'Prototype Sevii Isle 8',
    (3, 53): 'Prototype Sevii Isle 9',
    (3, 54): 'Five Island Resort Gorgeous',
    (3, 55): 'Five Island Water Labyrinth',
    (3, 56): 'Five Island Meadow',
    (3, 57): 'Five Island Memorial Pillar',
    (3, 58): 'Six Island Outcast Island',
    (3, 59): 'Six Island Green Path',
    (3, 60): 'Six Island Water Path',
    (3, 61): 'Six Island Ruin Valley',
    (3, 62): 'Seven Island Trainer Tower',
    (3, 63): 'Seven Island Sevault Canyon Entrance',
    (3, 64): 'Seven Island Sevault Canyon',
    (3, 65): 'Seven Island Tanoby Ruins',
    (4, 0): "Pallet Town Player's House 1F",
    (4, 1): "Pallet Town Player's House 2F",
    (4, 2): "Pallet Town Rival's House",
    (4, 3): "Pallet Town Professor Oak's Lab",
    (5, 0): 'Viridian City House 1',
    (5, 1): 'Viridian City Gym',
    (5, 2): 'Viridian City House 2',
    (5, 3): 'Viridian City Mart',
    (5, 4): 'Viridian City Pokémon Center 1F',
    (5, 5): 'Viridian City Pokémon Center 2F',
    (6, 0): 'Pewter City Museum 1F',
    (6, 1): 'Pewter City Museum 2F',
    (6, 2): 'Pewter City Gym',
    (6, 3): 'Pewter City Mart',
    (6, 4): 'Pewter City House 1',
    (6, 5): 'Pewter City Pokémon Center 1F',
    (6, 6): 'Pewter City Pokémon Center 2F',
    (6, 7): 'Pewter City House 2',
    (7, 0): 'Cerulean City House 1',
    (7, 1): 'Cerulean City House 2',
    (7, 2): 'Cerulean City House 3',
    (7, 3): 'Cerulean City Pokémon Center 1F',
    (7, 4): 'Cerulean City Pokémon Center 2F',
    (7, 5): 'Cerulean City Gym',
    (7, 6): 'Cerulean City Bike Shop',
    (7, 7): 'Cerulean City Mart',
    (7, 8): 'Cerulean City House 4',
    (7, 9): 'Cerulean City House 5',
    (8, 0): 'Lavender Town Pokémon Center 1F',
    (8, 1): 'Lavender Town Pokémon Center 2F',
    (8, 2): 'Lavender Town Volunteer Pokémon House',
    (8, 3): 'Lavender Town House 1',
    (8, 4): 'Lavender Town House 2',
    (8, 5): 'Lavender Town Mart',
    (9, 0): 'Vermilion City House 1',
    (9, 1): 'Vermilion City Pokémon Center 1F',
    (9, 2): 'Vermilion City Pokémon Center 2F',
    (9, 3): 'Vermilion City Pokémon Fan Club',
    (9, 4): 'Vermilion City House 2',
    (9, 5): 'Vermilion City Mart',
    (9, 6): 'Vermilion City Gym',
    (9, 7): 'Vermilion City House 3',
    (10, 0): 'Celadon City Department Store 1F',
    (10, 1): 'Celadon City Department Store 2F',
    (10, 2): 'Celadon City Department Store 3F',
    (10, 3): 'Celadon City Department Store 4F',
    (10, 4): 'Celadon City Department Store 5F',
    (10, 5): 'Celadon City Department Store Roof',
    (10, 6): 'Celadon City Department Store Elevator',
    (10, 7): 'Celadon City Condominiums 1F',
    (10, 8): 'Celadon City Condominiums 2F',
    (10, 9): 'Celadon City Condominiums 3F',
    (10, 10): 'Celadon City Condominiums Roof',
    (10, 11): 'Celadon City Condominiums Roof Room',
    (10, 12): 'Celadon City Pokémon Center 1F',
    (10, 13): 'Celadon City Pokémon Center 2F',
    (10, 14): 'Celadon City Game Corner',
    (10, 15): 'Celadon City Game Corner Prize Room',
    (10, 16): 'Celadon City Gym',
    (10, 17): 'Celadon City Restaurant',
    (10, 18): 'Celadon City House 1',
    (10, 19): 'Celadon City Hotel',
    (11, 0): 'Fuchsia City Safari Zone Entrance',
    (11, 1): 'Fuchsia City Mart',
    (11, 2): 'Fuchsia City Safari Zone Office',
    (11, 3): 'Fuchsia City Gym',
    (11, 4): 'Fuchsia City House 1',
    (11, 5): 'Fuchsia City Pokémon Center 1F',
    (11, 6): 'Fuchsia City Pokémon Center 2F',
    (11, 7): "Fuchsia City Warden's House",
    (11, 8): 'Fuchsia City House 2',
    (11, 9): 'Fuchsia City House 3',
    (12, 0): 'Cinnabar Island Gym',
    (12, 1): 'Cinnabar Island Pokémon Lab Entrance',
    (12, 2): 'Cinnabar Island Pokémon Lab Lounge',
    (12, 3): 'Cinnabar Island Pokémon Lab Research Room',
    (12, 4): 'Cinnabar Island Pokémon Lab Experiment Room',
    (12, 5): 'Cinnabar Island Pokémon Center 1F',
    (12, 6): 'Cinnabar Island Pokémon Center 2F',
    (12, 7): 'Cinnabar Island Mart',
    (13, 0): 'Indigo Plateau Pokémon Center 1F',
    (13, 1): 'Indigo Plateau Pokémon Center 2F',
    (14, 0): "Saffron City Copycat's House 1F",
    (14, 1): "Saffron City Copycat's House 2F",
    (14, 2): 'Saffron City Dojo',
    (14, 3): 'Saffron City Gym',
    (14, 4): 'Saffron City House',
    (14, 5): 'Saffron City Mart',
    (14, 6): 'Saffron City Pokémon Center 1F',
    (14, 7): 'Saffron City Pokémon Center 2F',
    (14, 8): "Saffron City Mr. Psychic's House",
    (14, 9): 'Saffron City Pokémon Trainer Fan Club',
    (15, 0): 'Route 2 Viridian Forest South Entrance',
    (15, 1): 'Route 2 House',
    (15, 2): 'Route 2 East Building',
    (15, 3): 'Route 2 Viridian Forest North Entrance',
    (16, 0): 'Route 4 Pokémon Center 1F',
    (16, 1): 'Route 4 Pokémon Center 2F',
    (17, 0): 'Route 5 Pokémon Day Care',
    (17, 1): 'Route 5 South Entrance',
    (18, 0): 'Route 6 North Entrance',
    (18, 1): 'Route 6 Unused House',
    (19, 0): 'Route 7 East Entrance',
    (20, 0): 'Route 8 West Entrance',
    (21, 0): 'Route 10 Pokémon Center 1F',
    (21, 1): 'Route 10 Pokémon Center 2F',
    (22, 0): 'Route 11 East Entrance 1F',
    (22, 1): 'Route 11 East Entrance 2F',
    (23, 0): 'Route 12 North Entrance 1F',
    (23, 1): 'Route 12 North Entrance 2F',
    (23, 2): 'Route 12 Fishing House',
    (24, 0): 'Route 15 West Entrance 1F',
    (24, 1): 'Route 15 West Entrance 2F',
    (25, 0): 'Route 16 House',
    (25, 1): 'Route 16 North Entrance 1F',
    (25, 2): 'Route 16 North Entrance 2F',
    (26, 0): 'Route 18 East Entrance 1F',
    (26, 1): 'Route 18 East Entrance 2F',
    (27, 0): 'Route 19 Unused House',
    (28, 0): 'Route 22 North Entrance',
    (29, 0): 'Route 23 Unused House',
    (30, 0): 'Route 25 Sea Cottage',
    (31, 0): 'Seven Island House Room 1',
    (31, 1): 'Seven Island House Room 2',
    (31, 2): 'Seven Island Mart',
    (31, 3): 'Seven Island Pokémon Center 1F',
    (31, 4): 'Seven Island Pokémon Center 2F',
    (31, 5): 'Seven Island Unused House',
    (31, 6): 'Seven Island Harbor',
    (32, 0): 'One Island Pokémon Center 1F',
    (32, 1): 'One Island Pokémon Center 2F',
    (32, 2): 'One Island House 1',
    (32, 3): 'One Island House 2',
    (32, 4): 'One Island Harbor',
    (33, 0): 'Two Island Joyful Game Corner',
    (33, 1): 'Two Island House',
    (33, 2): 'Two Island Pokémon Center 1F',
    (33, 3): 'Two Island Pokémon Center 2F',
    (33, 4): 'Two Island Harbor',
    (34, 0): 'Three Island House 1',
    (34, 1): 'Three Island Pokémon Center 1F',
    (34, 2): 'Three Island Pokémon Center 2F',
    (34, 3): 'Three Island Mart',
    (34, 4): 'Three Island House 2',
    (34, 5): 'Three Island House 3',
    (34, 6): 'Three Island House 4',
    (34, 7): 'Three Island House 5',
    (35, 0): 'Four Island Pokémon Day Care',
    (35, 1): 'Four Island Pokémon Center 1F',
    (35, 2): 'Four Island Pokémon Center 2F',
    (35, 3): 'Four Island House 1',
    (35, 4): "Four Island Lorelei's House",
    (35, 5): 'Four Island Harbor',
    (35, 6): 'Four Island House 2',
    (35, 7): 'Four Island Mart',
    (36, 0): 'Five Island Pokémon Center 1F',
    (36, 1): 'Five Island Pokémon Center 2F',
    (36, 2): 'Five Island Harbor',
    (36, 3): 'Five Island House 1',
    (36, 4): 'Five Island House 2',
    (37, 0): 'Six Island Pokémon Center 1F',
    (37, 1): 'Six Island Pokémon Center 2F',
    (37, 2): 'Six Island Harbor',
    (37, 3): 'Six Island House',
    (37, 4): 'Six Island Mart',
    (38, 0): 'Three Island Harbor',
    (39, 0): 'Five Island Resort Gorgeous House',
    (40, 0): 'Two Island Cape Brink House',
    (41, 0): 'Six Island Water Path House 1',
    (41, 1): 'Six Island Water Path House 2',
    (42, 0): 'Seven Island Sevault Canyon House',
}


def map_name(g, n):
    return MAP_NAMES.get((g, n), f"Nieznana mapa {g}.{n}")


class App:
    def __init__(self, root):
        self.root = root
        root.title("Lokalizator Pokemon GBA")
        self.sock = None
        self.buf = ""
        self.pos = None
        self.locations = self.load()  # {nazwa: [grp, num, x, y]}

        self.status = tk.StringVar(value="Rozłączono")
        self.posvar = tk.StringVar(value="—")

        f = ttk.Frame(root, padding=12)
        f.grid()

        ttk.Label(f, textvariable=self.status).grid(row=0, column=0, sticky="w")
        ttk.Button(f, text="Połącz", command=self.connect).grid(row=0, column=1, sticky="e")
        ttk.Label(f, textvariable=self.posvar, font=("Consolas", 13), justify="center").grid(
            row=1, column=0, columnspan=2, pady=8)

        # zapis nowej lokacji
        ttk.Label(f, text="Nazwa lokacji:").grid(row=2, column=0, sticky="w")
        self.name = ttk.Entry(f, width=28)
        self.name.grid(row=3, column=0, sticky="we", padx=(0, 4))
        self.name.bind("<Return>", lambda e: self.save_here())
        ttk.Button(f, text="Zapisz tutaj", command=self.save_here).grid(row=3, column=1)

        # lista lokacji
        lf = ttk.Frame(f)
        lf.grid(row=4, column=0, columnspan=2, pady=8, sticky="nsew")
        self.listbox = tk.Listbox(lf, width=60, height=10, exportselection=False)
        sb = ttk.Scrollbar(lf, command=self.listbox.yview)
        self.listbox.config(yscrollcommand=sb.set)
        self.listbox.grid(row=0, column=0)
        sb.grid(row=0, column=1, sticky="ns")
        self.listbox.bind("<Double-Button-1>", lambda e: self.goto_selected())

        bf = ttk.Frame(f)
        bf.grid(row=5, column=0, columnspan=2)
        ttk.Button(bf, text="Teleportuj", command=self.goto_selected).grid(row=0, column=0, padx=2)
        ttk.Button(bf, text="Usuń", command=self.delete_selected).grid(row=0, column=1, padx=2)

        # ręczny teleport
        ttk.Separator(f).grid(row=6, column=0, columnspan=2, sticky="we", pady=10)
        ttk.Label(f, text="Ręcznie: wybierz mapę (lub wpisz grupę i numer), potem X i Y").grid(
            row=7, column=0, columnspan=2, sticky="w")
        self.map_choices = [f"{name}  [{g}.{n}]" for (g, n), name in sorted(
            MAP_NAMES.items(), key=lambda kv: kv[1].lower())]
        self.mapbox = ttk.Combobox(f, values=self.map_choices, width=58)
        self.mapbox.grid(row=8, column=0, columnspan=2, pady=(2, 4), sticky="w")
        self.mapbox.bind("<<ComboboxSelected>>", self.on_map_selected)
        self.mapbox.bind("<KeyRelease>", self.filter_maps)
        mf = ttk.Frame(f)
        mf.grid(row=9, column=0, columnspan=2, sticky="w")
        self.entries = []
        for i in range(4):
            e = ttk.Entry(mf, width=6)
            e.grid(row=0, column=i, padx=2)
            self.entries.append(e)
        ttk.Button(mf, text="Teleportuj", command=self.goto_entered).grid(row=0, column=4, padx=6)

        self.refresh_list()
        self.poll()

    # ---------- plik z lokacjami ----------
    def load(self):
        try:
            with open(FILE, encoding="utf-8") as fh:
                data = json.load(fh)
            return {k: list(v) for k, v in data.items()}
        except (OSError, ValueError):
            return {}

    def save_file(self):
        try:
            with open(FILE, "w", encoding="utf-8") as fh:
                json.dump(self.locations, fh, ensure_ascii=False, indent=2)
        except OSError as e:
            self.status.set(f"Nie udało się zapisać pliku: {e}")

    def refresh_list(self, select=None):
        self.listbox.delete(0, "end")
        self.names = sorted(self.locations, key=str.lower)
        for n in self.names:
            g, m, x, y = self.locations[n]
            self.listbox.insert("end", f"{n}   —   {map_name(g, m)} ({x}, {y})")
        if select in self.names:
            self.listbox.selection_set(self.names.index(select))

    # ---------- akcje ----------
    def save_here(self):
        name = self.name.get().strip()
        if not self.pos:
            self.status.set("Brak pozycji — połącz się z mGBA")
            return
        if not name:
            self.status.set("Wpisz nazwę lokacji")
            return
        if name in self.locations and not messagebox.askyesno(
                "Nadpisać?", f"Lokacja „{name}” już istnieje. Nadpisać?"):
            return
        self.locations[name] = list(self.pos)
        self.save_file()
        self.refresh_list(select=name)
        self.name.delete(0, "end")
        self.status.set(f"Zapisano: {name}")

    def selected_name(self):
        sel = self.listbox.curselection()
        return self.names[sel[0]] if sel else None

    def goto_selected(self):
        n = self.selected_name()
        if n:
            self.warp(*self.locations[n])
            self.status.set(f"Teleport: {n}")

    def delete_selected(self):
        n = self.selected_name()
        if n and messagebox.askyesno("Usunąć?", f"Usunąć lokację „{n}”?"):
            del self.locations[n]
            self.save_file()
            self.refresh_list()

    def filter_maps(self, event=None):
        if event and event.keysym in ("Up", "Down", "Return", "Escape", "Tab"):
            return
        q = self.mapbox.get().lower()
        self.mapbox["values"] = [c for c in self.map_choices if q in c.lower()] or self.map_choices

    def on_map_selected(self, event=None):
        text = self.mapbox.get()
        try:
            g, n = text.rsplit("[", 1)[1].rstrip("]").split(".")
        except (IndexError, ValueError):
            return
        for e, v in zip(self.entries[:2], (g, n)):
            e.delete(0, "end")
            e.insert(0, v)
        if self.pos:  # domyślnie wstaw bieżące X, Y
            for e, v in zip(self.entries[2:], self.pos[2:]):
                if not e.get():
                    e.insert(0, str(v))

    def goto_entered(self):
        try:
            self.warp(*(int(e.get()) for e in self.entries))
        except ValueError:
            self.status.set("Wpisz 4 liczby")

    def warp(self, g, n, x, y):
        self.send(f"WARP {g} {n} {x} {y}")

    # ---------- połączenie ----------
    def connect(self):
        try:
            self.sock = socket.create_connection((HOST, PORT), timeout=1)
            self.sock.setblocking(False)
            self.status.set("Połączono")
        except OSError as e:
            self.sock = None
            self.status.set(f"Błąd połączenia: {e}")

    def send(self, text):
        if not self.sock:
            self.status.set("Nie połączono z mGBA")
            return
        try:
            self.sock.sendall((text + "\n").encode())
        except OSError:
            self.sock = None
            self.status.set("Rozłączono")

    def poll(self):
        if self.sock:
            try:
                self.sock.sendall(b"GET\n")
            except OSError:
                self.sock = None
                self.status.set("Rozłączono")
        if self.sock:
            try:
                data = self.sock.recv(1024)
                if data:
                    self.buf += data.decode()
                else:
                    self.sock = None
                    self.status.set("Rozłączono (serwer zamknął połączenie)")
            except BlockingIOError:
                pass
            except OSError:
                self.sock = None
                self.status.set("Rozłączono")
            while "\n" in self.buf:
                line, self.buf = self.buf.split("\n", 1)
                if line.startswith("POS"):
                    self.pos = tuple(int(v) for v in line.split()[1:])
                    g, n, x, y = self.pos
                    self.posvar.set(f"{map_name(g, n)}  [{g}.{n}]\nX={x}   Y={y}")
        self.root.after(200, self.poll)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
