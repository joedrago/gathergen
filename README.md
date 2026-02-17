# GatherGen: FFXIV DoL 90-100 Leveling Lists

Pre-built **GatherBuddy Reborn** auto-gather import strings for leveling **Miner**, **Botanist**, and **Fisher** from 90 to 100 in FFXIV Dawntrail (7.0).

The primary method is gathering **collectables** and turning them in to the **Collectable Appraiser** for large XP rewards.

## Quick Start

### 1. Import a list into GatherBuddy Reborn

1. Open the `*_import.txt` file for your class
2. Copy the **entire** base64 string to your clipboard
3. In FFXIV, open GatherBuddy Reborn (`/gbr`)
4. Go to the **Auto-Gather** tab
5. Click the **clipboard import** button (paste icon)
6. Enable the list and start auto-gathering

### 2. (Fisher only) Buy bait first

GatherBuddy auto-selects the correct bait, but you need it in your inventory. See `fisher_bait_shopping_list.txt` for the full list, or the summary below:

| Bait | Type | Qty Needed | Used For |
|------|------|------------|----------|
| Silkmoth Pupa | Consumable | ~300 | Zorlortor (Lv91) |
| Honeybee | Consumable | ~150 | Plattershell (Lv92) |
| Popper Lure | Lure (reusable) | 1 | Mirror Carp (Lv94), Toari Sucker (Lv98) |
| Versatile Lure | Lure (reusable) | 1 | Glittergill (Lv96) |

**Where to buy:** Dawntrail bait from the tackle vendor in Tuliyollal. The Versatile Lure is from an earlier expansion -- buy from tackle vendors in Ul'dah, Limsa Lominsa, or Gridania.

Miner and Botanist don't need bait -- they just need gathering gear.

## Files

| File | Description |
|------|-------------|
| `generate_import_strings.py` | Generates all output files. Edit item lists here. |
| `miner_90_100_import.txt` | GatherBuddy import string for Miner |
| `botanist_90_100_import.txt` | GatherBuddy import string for Botanist |
| `fisher_90_100_import.txt` | GatherBuddy import string for Fisher |
| `miner_90_100.json` | Miner item details (IDs, zones, quantities) |
| `botanist_90_100.json` | Botanist item details |
| `fisher_90_100.json` | Fisher item details (includes bait info) |
| `fisher_bait_shopping_list.txt` | Bait to buy before running the Fisher list |

## What's in Each List

### Miner (MIN) 90-100

| Item | Level | Zone | Time | Qty |
|------|-------|------|------|-----|
| Rarefied Raw Ihuykanite | 91 | Kozama'uka | Always | 99 |
| Rarefied Raw Dark Amber | 93 | Kozama'uka | 10:00 AM/PM | 50 |
| Rarefied Titanium Gold Ore | 96 | Shaaloani | 8:00 AM/PM | 40 |
| Rarefied White Gold Ore | 98 | Heritage Found | 4:00 AM/PM | 40 |

### Botanist (BTN) 90-100

| Item | Level | Zone | Time | Qty |
|------|-------|------|------|-----|
| Rarefied Kozama'uka Chamomile | 91 | Kozama'uka | Always | 99 |
| Rarefied Mountain Flax | 93 | Urqopacha | 12:00 AM/PM | 50 |
| Rarefied Sweet Kukuru Bean | 96 | Yak T'el | 2:00 AM/PM | 40 |
| Rarefied Acacia Bark | 98 | Shaaloani | 6:00 AM/PM | 40 |

### Fisher (FSH) 90-100

| Fish | Level | Location | Bait | Qty |
|------|-------|----------|------|-----|
| Zorlortor | 91 | Chirwagur Lake, Urqopacha | Silkmoth Pupa | 99 |
| Plattershell | 92 | Waters Hanu, Kozama'uka | Honeybee | 50 |
| Mirror Carp | 94 | Yak Awak Tsoly, Yak T'el | Popper Lure | 40 |
| Glittergill | 96 | Sapsweet Cenote, Yak T'el | Versatile Lure | 40 |
| Toari Sucker | 98 | Lake Toari, Shaaloani | Popper Lure | 40 |

## Supplementary XP Sources

Don't rely solely on collectables. These help a lot:

- **Grand Company daily supply missions** -- massive XP, do every day
- **Wachumeqimeqi deliveries** -- weekly custom deliveries, huge XP (unlock via "Wrought in Wachumeqimeqi" quest in Tuliyollal)
- **Levequests** -- available from Tuliyollal, costs leve allowances
- **Gathering log completion** -- bonus XP for first-time node gathers
- **Rested XP** -- log off in a sanctuary

## Gear

- **Level 90**: Afflatus gathering gear (Purple Gatherers' Scrips, Old Sharlayan)
- **Level 91+**: Dawntrail NQ/HQ vendor gear from Tuliyollal
- Meld **Gatherer's Guerdon X** materia, target **870+ GP** for optimal rotations

## Regenerating

Edit the item data in `generate_import_strings.py`, then:

```
python3 generate_import_strings.py
```

This regenerates all JSON, import string, and bait shopping list files.

## How the Import Format Works

The GatherBuddy Reborn import string is: JSON config -> UTF-8 bytes -> prepend version byte (5) -> gzip compress -> base64 encode. The config contains item IDs, quantities, and enabled flags. Bait is **not** part of the import format -- GatherBuddy has an internal fish database and selects bait automatically as long as it's in your inventory.
