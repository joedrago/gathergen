#!/usr/bin/env python3
"""
Generate GatherBuddy Reborn import strings for DoL 90-100 leveling.

Format (from GatherBuddyReborn source - AutoGatherList.Config):
  1. Serialize Config to JSON (Newtonsoft.Json compatible)
  2. Convert to UTF-8 bytes
  3. Prepend version byte (currently 5)
  4. GZip compress
  5. Base64 encode

Config fields:
  - ItemIds: uint[]
  - Quantities: Dict<uint, uint>  (JSON: string keys)
  - PrefferedLocations: Dict<uint, uint>  (note: typo "Preffered" is intentional, matches source)
  - EnabledItems: Dict<uint, bool>
  - Name: string
  - Description: string
  - FolderPath: string
  - Order: int
  - Enabled: bool
  - Fallback: bool
"""

import json
import gzip
import base64
import os

CURRENT_VERSION = 5
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))


def create_import_string(name: str, description: str, items: list[dict]) -> str:
    item_ids = [item["id"] for item in items]
    quantities = {str(item["id"]): item["quantity"] for item in items}
    enabled_items = {str(item["id"]): True for item in items}

    config = {
        "ItemIds": item_ids,
        "Quantities": quantities,
        "PrefferedLocations": {},
        "EnabledItems": enabled_items,
        "Name": name,
        "Description": description,
        "FolderPath": "",
        "Order": 0,
        "Enabled": False,
        "Fallback": False,
    }

    json_str = json.dumps(config, separators=(",", ":"))
    json_bytes = json_str.encode("utf-8")
    versioned_bytes = bytes([CURRENT_VERSION]) + json_bytes
    compressed = gzip.compress(versioned_bytes)
    return base64.b64encode(compressed).decode("ascii")


# === MINER 90-100 ===
miner_items = [
    {
        "id": 43917,
        "name": "Rarefied Raw Ihuykanite",
        "level": 91,
        "quantity": 99,
        "zone": "Kozama'uka",
        "coords": "X:37, Y:21",
        "type": "Normal Node",
        "note": "For levels 90-93. Less efficient than unspoiled collectables but available anytime.",
    },
    {
        "id": 43919,
        "name": "Rarefied Raw Dark Amber",
        "level": 93,
        "quantity": 50,
        "zone": "Kozama'uka",
        "coords": "X:7, Y:7",
        "time": "10:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 93-96. ~1.6M XP per turn-in.",
    },
    {
        "id": 43920,
        "name": "Rarefied Titanium Gold Ore",
        "level": 96,
        "quantity": 40,
        "zone": "Shaaloani",
        "coords": "X:9.2, Y:24.2",
        "time": "8:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 96-98. ~1.66M XP per turn-in.",
    },
    {
        "id": 44233,
        "name": "Rarefied White Gold Ore",
        "level": 98,
        "quantity": 40,
        "zone": "Heritage Found",
        "coords": "X:34.6, Y:8.3",
        "time": "4:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 98-100. ~1.67M XP per turn-in.",
    },
]

# === BOTANIST 90-100 ===
botanist_items = [
    {
        "id": 43924,
        "name": "Rarefied Kozama'uka Chamomile",
        "level": 91,
        "quantity": 99,
        "zone": "Kozama'uka",
        "coords": "X:27, Y:25",
        "type": "Normal Node",
        "note": "For levels 90-93. Less efficient than unspoiled collectables but available anytime.",
    },
    {
        "id": 43926,
        "name": "Rarefied Mountain Flax",
        "level": 93,
        "quantity": 50,
        "zone": "Urqopacha",
        "coords": "X:5.8, Y:23.7",
        "time": "12:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 93-96. ~1.6M XP per turn-in.",
    },
    {
        "id": 43927,
        "name": "Rarefied Sweet Kukuru Bean",
        "level": 96,
        "quantity": 40,
        "zone": "Yak T'el",
        "coords": "X:36.8, Y:34.8",
        "time": "2:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 96-98. ~1.66M XP per turn-in.",
    },
    {
        "id": 44234,
        "name": "Rarefied Acacia Bark",
        "level": 98,
        "quantity": 40,
        "zone": "Shaaloani",
        "coords": "X:31.5, Y:20.5",
        "time": "6:00 AM/PM ET",
        "type": "Unspoiled Node",
        "note": "Primary collectable for levels 98-100. ~1.67M XP per turn-in.",
    },
]

# === FISHER 90-100 ===
fisher_items = [
    {
        "id": 43682,
        "name": "Zorlortor",
        "level": 91,
        "quantity": 99,
        "zone": "Chirwagur Lake, Urqopacha",
        "coords": "X:21.1, Y:36.7",
        "bait": "Silkmoth Pupa",
        "bait_id": 43851,
        "bait_type": "consumable",
        "type": "Purple Scrip Collectable",
        "note": "For levels 90-92. Catch with Collect active.",
    },
    {
        "id": 43694,
        "name": "Plattershell",
        "level": 92,
        "quantity": 50,
        "zone": "Waters Hanu, Kozama'uka",
        "bait": "Honeybee",
        "bait_id": 43852,
        "bait_type": "consumable",
        "type": "Purple Scrip Collectable",
        "note": "For levels 92-94.",
    },
    {
        "id": 43722,
        "name": "Mirror Carp",
        "level": 94,
        "quantity": 40,
        "zone": "Yak Awak Tsoly, Yak T'el",
        "coords": "X:19.1, Y:9.1",
        "bait": "Popper Lure",
        "bait_id": 43855,
        "bait_type": "lure",
        "type": "Purple Scrip Collectable",
        "note": "For levels 94-96.",
    },
    {
        "id": 43741,
        "name": "Glittergill",
        "level": 96,
        "quantity": 40,
        "zone": "Sapsweet Cenote, Yak T'el",
        "bait": "Versatile Lure",
        "bait_id": 29717,
        "bait_type": "lure",
        "type": "Purple Scrip Collectable",
        "note": "For levels 96-98. Low collectability threshold (56+) makes it easy.",
    },
    {
        "id": 43755,
        "name": "Toari Sucker",
        "level": 98,
        "quantity": 40,
        "zone": "Lake Toari, Shaaloani",
        "coords": "X:31, Y:13",
        "bait": "Popper Lure",
        "bait_id": 43855,
        "bait_type": "lure",
        "type": "Purple Scrip Collectable",
        "note": "For levels 98-100.",
    },
]


def write_list_file(filename: str, class_name: str, items: list[dict]):
    path = os.path.join(OUTPUT_DIR, filename)
    output = {
        "class": class_name,
        "level_range": "90-100",
        "expansion": "Dawntrail (7.0)",
        "method": "Collectable turn-ins to Collectable Appraiser",
        "items": items,
    }
    with open(path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"  Written: {path}")


def write_import_string(filename: str, import_str: str):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w") as f:
        f.write(import_str)
    print(f"  Written: {path}")


def write_bait_shopping_list(filename: str, items: list[dict]):
    """Generate a bait shopping list for fisher collectables."""
    path = os.path.join(OUTPUT_DIR, filename)
    consumable_baits = {}
    lure_baits = {}

    for item in items:
        bait_name = item["bait"]
        bait_id = item.get("bait_id", "???")
        bait_type = item.get("bait_type", "unknown")
        fish_name = item["name"]
        fish_qty = item["quantity"]

        if bait_type == "lure":
            if bait_name not in lure_baits:
                lure_baits[bait_name] = {"id": bait_id, "fish": []}
            lure_baits[bait_name]["fish"].append(f"{fish_name} (x{fish_qty})")
        else:
            if bait_name not in consumable_baits:
                consumable_baits[bait_name] = {"id": bait_id, "fish": [], "total_fish_qty": 0}
            consumable_baits[bait_name]["fish"].append(f"{fish_name} (x{fish_qty})")
            consumable_baits[bait_name]["total_fish_qty"] += fish_qty

    lines = []
    lines.append("Fisher Bait Shopping List")
    lines.append("=" * 40)
    lines.append("")
    lines.append("Buy these BEFORE starting the fisher auto-gather list.")
    lines.append("GatherBuddy Reborn selects the correct bait automatically,")
    lines.append("but you must have it in your inventory.")
    lines.append("")

    if consumable_baits:
        lines.append("--- CONSUMABLE BAIT (used up per cast) ---")
        lines.append("")
        for name, info in consumable_baits.items():
            # Recommend ~3x fish quantity to account for non-target catches
            recommended = info["total_fish_qty"] * 3
            lines.append(f"  {name} (Item ID: {info['id']})")
            lines.append(f"    Recommended qty: {recommended}+")
            lines.append(f"    Used for: {', '.join(info['fish'])}")
            lines.append(f"    Note: Consumed on each cast. Not every cast will hook")
            lines.append(f"          your target fish, so buy extra. 3x fish qty is safe.")
            lines.append("")

    if lure_baits:
        lines.append("--- LURES (reusable, buy 1 each) ---")
        lines.append("")
        for name, info in lure_baits.items():
            lines.append(f"  {name} (Item ID: {info['id']})")
            lines.append(f"    Recommended qty: 1")
            lines.append(f"    Used for: {', '.join(info['fish'])}")
            lines.append("")

    lines.append("--- WHERE TO BUY ---")
    lines.append("")
    lines.append("  All Dawntrail bait/lures can be purchased from:")
    lines.append("  - Jig vendor in Tuliyollal (main hub)")
    lines.append("  - Tackle vendors in major cities")
    lines.append("  The Versatile Lure is from an earlier expansion and is")
    lines.append("  sold by tackle vendors in Ul'dah, Limsa Lominsa, etc.")
    lines.append("")

    with open(path, "w") as f:
        f.write("\n".join(lines))
    print(f"  Written: {path}")


def main():
    print("=== GatherBuddy Reborn Import String Generator ===\n")

    # Miner
    print("Miner (MIN) 90-100:")
    write_list_file("miner_90_100.json", "Miner (MIN)", miner_items)
    miner_str = create_import_string(
        "MIN 90-100 Leveling",
        "Miner collectables for leveling 90-100. Gather and turn in to Collectable Appraiser.",
        miner_items,
    )
    write_import_string("miner_90_100_import.txt", miner_str)

    # Botanist
    print("\nBotanist (BTN) 90-100:")
    write_list_file("botanist_90_100.json", "Botanist (BTN)", botanist_items)
    botanist_str = create_import_string(
        "BTN 90-100 Leveling",
        "Botanist collectables for leveling 90-100. Gather and turn in to Collectable Appraiser.",
        botanist_items,
    )
    write_import_string("botanist_90_100_import.txt", botanist_str)

    # Fisher
    print("\nFisher (FSH) 90-100:")
    write_list_file("fisher_90_100.json", "Fisher (FSH)", fisher_items)
    fisher_str = create_import_string(
        "FSH 90-100 Leveling",
        "Fisher collectables for leveling 90-100. Catch with Collect active, turn in to Collectable Appraiser.",
        fisher_items,
    )
    write_import_string("fisher_90_100_import.txt", fisher_str)
    write_bait_shopping_list("fisher_bait_shopping_list.txt", fisher_items)

    print("\nDone! Import the .txt files into GatherBuddy Reborn via clipboard.")
    print("(Copy file contents -> In-game: Auto-Gather tab -> Copy button imports from clipboard)")


if __name__ == "__main__":
    main()
