PLACES = [
    "near the market", "at the school", "on the main road", "in our street",
    "near the hospital", "at the bus stop", "in the office building", "near my house",
]

REPORTS = {
    "Fire": {
        "Critical": ["people are trapped inside a burning building", "huge fire spreading fast and a child is inside",
                     "gas cylinder explosion and flames everywhere", "factory on fire with workers stuck inside"],
        "High": ["a house is on fire", "flames coming out of a shop", "electrical fire with thick smoke",
                 "a car is burning", "kitchen caught fire and the room is full of smoke", "our home is on fire"],
        "Medium": ["smoke coming from an electric pole", "small fire in a kitchen", "garbage is burning and smoke is spreading",
                   "sparks and burning smell from a transformer"],
        "Low": ["small pile of leaves burning", "little smoke from dry grass", "fire is already out please check",
                "burnt wire but no flames now"],
    },
    "Medical": {
        "Critical": ["a man is not breathing", "person is unconscious after a heart attack", "grandmother fainted and is unconscious",
                     "heavy bleeding and patient not responding", "child is choking and turning blue"],
        "High": ["severe chest pain and sweating", "woman in labour needs ambulance", "old man fell and has a broken leg",
                 "patient having difficulty breathing"],
        "Medium": ["high fever and vomiting since morning", "person feeling dizzy and weak", "deep cut on the hand", "slipped and cut his head",
                   "food poisoning with stomach pain"],
        "Low": ["mild headache need advice", "small scratch on the knee", "need transport for a routine checkup",
                "slight cold and cough"],
    },
    "Road Accident": {
        "Critical": ["truck crash and driver is trapped", "bus overturned with many injured people",
                     "biker hit by car and unconscious", "two cars collided and people are bleeding heavily"],
        "High": ["car accident with injured passengers", "motorcycle crash and rider has a broken arm",
                 "vehicle hit a pedestrian", "jeep rammed into a motorcycle", "bikes crashed and the rider is hurt", "people are injured in a crash", "van overturned on the highway"],
        "Medium": ["two cars collided and road is blocked", "rickshaw accident with minor injuries",
                   "bike slipped and rider has bruises", "broken down truck blocking traffic after a crash"],
        "Low": ["minor scratch on car after accident", "small bumper damage no one hurt", "parked car was touched by a bike",
                "side mirror broken in traffic"],
    },
    "Flood": {
        "Critical": ["people drowning in flood water", "child fell into the canal and is drowning", "family trapped on the roof as water rises",
                     "car swept away by water with people inside", "house collapsed due to flood and people buried"],
        "High": ["flood water entering houses", "water level rising very fast", "rain water is coming inside our home", "elderly people stuck in flooded area",
                 "canal wall broken and water flowing into homes"],
        "Medium": ["road is flooded and vehicles are stuck", "rain water standing in basement", "drain overflowing into the street",
                   "water logging near electric wires"],
        "Low": ["some rain water in the lane", "drain is slow and needs cleaning", "small puddle after rain",
                "leaking water pipe on the road"],
    },
    "Crime": {
        "Critical": ["man with a gun is shooting", "armed robbery going on with hostages", "someone has been stabbed and is bleeding",
                     "kidnapping of a child happening now"],
        "High": ["thieves breaking into a house", "men broke the window and entered the house", "a violent fight with sticks and knives", "snatchers took a phone at gunpoint",
                 "stranger attacking a woman", "someone stole a car just now", "a thief is running away after stealing"],
        "Medium": ["suspicious person roaming around houses", "motorbike has been stolen", "someone stole my motorcycle", "my bag was stolen yesterday", "loud argument between neighbours",
                   "shop lock found broken in the morning"],
        "Low": ["lost wallet need to report", "noise complaint from a party", "car parked wrongly at the gate",
                "missing documents complaint"],
    },
}

SERVICE_FOR_TYPE = {
    "Fire": "Fire station",
    "Medical": "Hospital",
    "Road Accident": "Hospital",
    "Flood": "Rescue centre",
    "Crime": "Police station",
}

CRITICAL_PHRASES = [
    "not breathing", "unconscious", "trapped", "heavy bleeding", "bleeding heavily", "explosion",
    "shooting", "gunshot", "drowning", "heart attack", "choking", "collapsed", "stabbed",
]

NODES = {
    "Green Town": (1, 1), "City School": (3, 1), "North Park": (5, 1), "Fire Station North": (7, 1), "Lake View": (9, 1),
    "West Hospital": (1, 3), "Main Market": (3, 3), "Central Square": (5, 3), "Bus Terminal": (7, 3), "East Colony": (9, 3),
    "Police Line": (1, 5), "Old Bazaar": (3, 5), "Railway Station": (5, 5), "City Hospital": (7, 5), "Industrial Area": (9, 5),
    "Rescue Centre": (1, 7), "River Side": (3, 7), "University": (5, 7), "Fire Station South": (7, 7), "Police Post East": (9, 7),
}

STATIONS = {
    "Fire station": ["Fire Station North", "Fire Station South"],
    "Hospital": ["West Hospital", "City Hospital"],
    "Police station": ["Police Line", "Police Post East"],
    "Rescue centre": ["Rescue Centre"],
}

ROADS = [
    ("Green Town", "City School", 1), ("City School", "North Park", 1), ("North Park", "Fire Station North", 1),
    ("Fire Station North", "Lake View", 1), ("West Hospital", "Main Market", 2), ("Main Market", "Central Square", 3),
    ("Central Square", "Bus Terminal", 2), ("Bus Terminal", "East Colony", 1), ("Police Line", "Old Bazaar", 2),
    ("Old Bazaar", "Railway Station", 2), ("Railway Station", "City Hospital", 1), ("City Hospital", "Industrial Area", 1),
    ("Rescue Centre", "River Side", 1), ("River Side", "University", 1), ("University", "Fire Station South", 1),
    ("Fire Station South", "Police Post East", 1), ("Green Town", "West Hospital", 1), ("West Hospital", "Police Line", 1),
    ("Police Line", "Rescue Centre", 1), ("City School", "Main Market", 1), ("Main Market", "Old Bazaar", 3),
    ("Old Bazaar", "River Side", 1), ("North Park", "Central Square", 1), ("Central Square", "Railway Station", 2),
    ("Railway Station", "University", 1), ("Fire Station North", "Bus Terminal", 1), ("Bus Terminal", "City Hospital", 2),
    ("City Hospital", "Fire Station South", 1), ("Lake View", "East Colony", 1), ("East Colony", "Industrial Area", 1),
    ("Industrial Area", "Police Post East", 1),
]
