"""Entry for the make.fun bounty
"Corgi Astronaut Slurping Ramen in Zero Gravity".

The entry artwork is corgi-astronaut-ramen.jpg: an original digital
painting of a corgi astronaut in a bubble helmet and spacesuit,
slurping floating ramen noodles in zero gravity aboard a cozy space
station, with Earth visible through the window. No text, watermark,
logo, or brand appears in the image.
"""

ENTRY = {
    "title": "Corgi Astronaut Slurping Ramen in Zero Gravity",
    "bounty": "Corgi Astronaut Slurping Ramen in Zero Gravity",
    "artwork": "corgi-astronaut-ramen.jpg",
    "original": True,
    "text_or_watermark": False,
}


if __name__ == "__main__":
    for key, value in ENTRY.items():
        print(f"{key}: {value}")
