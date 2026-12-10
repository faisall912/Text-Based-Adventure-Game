"""Scene descriptions for Blackout Protocol."""


SCENES = {
    "control_room": {
        "title": "Central Control Room",
        "description": (
            "Red emergency lights flash across the control panels. The Asterion Research "
            "Station has lost power, its network is locked down, and the emergency exits "
            "are sealed. A final evacuation signal is expected soon. You must find a way "
            "to reach the server vault and decide what should happen to the evidence."
        ),
    },
    "security_wing": {
        "title": "Security Wing",
        "description": (
            "The security monitors are still running on backup power. Chief Mara is "
            "near the access terminal. A locked door leads toward the server vault."
        ),
    },
    "maintenance_tunnel": {
        "title": "Maintenance Tunnel",
        "description": (
            "A damaged power line blocks the tunnel. Technician Leo is checking the "
            "backup panel. A spare fuse may be enough to restore the station's grid."
        ),
    },
    "research_lab": {
        "title": "Research Laboratory",
        "description": (
            "Glass cabinets are cracked and an alarm flashes above the lab door. "
            "Dr. Imani is injured but conscious. The research records may explain "
            "why the station's systems were shut down."
        ),
    },
    "server_vault": {
        "title": "Server Vault",
        "description": (
            "Rows of silent servers fill the secured vault. Unit-7, the station's "
            "maintenance AI, is waiting beside the archive terminal. The encrypted "
            "drive contains evidence of what happened here."
        ),
    },
    "rooftop": {
        "title": "Rooftop Evacuation Point",
        "description": (
            "Wind and smoke sweep across the rooftop. An emergency beacon can send "
            "a message outside, while a containment switch can seal the station. "
            "This is the final decision."
        ),
    },
}


STORY_PATHS = {
    "security": "Use the security wing, work with Chief Mara, solve the terminal puzzle, and obtain the access card.",
    "maintenance": "Visit the maintenance tunnel, work with Leo, solve the power-routing challenge, and restore the grid.",
    "research": "Investigate the research lab, help Dr. Imani, and protect the people connected to the station's evidence.",
}

ENDINGS = {
    "truth_released": "You broadcast the encrypted evidence and help the rescued researcher escape. The outside world learns the truth about Asterion.",
    "evidence_only": "The evidence reaches the outside world, but not everyone inside the station is rescued. The truth is exposed at a cost.",
    "silent_escape": "You escape without sending the archive. You survive, but the events at Asterion may remain hidden.",
    "authorized_escape": "Your security route and unlocked vault credentials open a protected evacuation channel. You escape with the station records, but do not broadcast them.",
    "contained": "After taking the maintenance route and restoring power, you activate the containment system. The threat is sealed inside the station.",
    "failed_containment": "The power grid is still down. The containment switch fails, and you escape as the station falls into darkness.",
}
