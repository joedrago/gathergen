# GatherGen: FFXIV DoL 90-100 Leveling via GatherBuddy Reborn

## Overview

This project generates **GatherBuddy Reborn** import strings for leveling all three
**Disciple of the Land (DoL)** classes from **level 90 to 100** in the
**FFXIV Dawntrail** expansion (7.0).

The three DoL classes:
- **Miner (MIN)** - gathers ores, stones, and minerals
- **Botanist (BTN)** - gathers logs, herbs, and produce
- **Fisher (FSH)** - catches fish and sea creatures

## Leveling Strategy

The primary method is **gathering collectables** and turning them in to the
**Collectable Appraiser** NPC for large XP rewards and Purple/Orange Gatherers' Scrips.

### How Collectables Work (MIN/BTN)

1. Approach an unspoiled or regular gathering node
2. GatherBuddy Reborn automatically activates Collector's Glove
3. Use the collectable gathering rotation to maximize collectability
4. Turn in collected items to a Collectable Appraiser in any major city or Tuliyollal

### How Collectables Work (FSH)

1. Activate the **Collect** action before fishing
2. Fish caught while Collect is active become collectables (collectability based on fish size)
3. Turn in collected fish to a Collectable Appraiser

### Leveling Tiers

Each class has collectables at 4 level tiers:

| Level Range | Node Type | XP per Turn-in |
|-------------|-----------|-----------------|
| 90-93 | Normal (always available) | ~500K-800K |
| 93-96 | Unspoiled (timed spawn) | ~1.6M |
| 96-98 | Unspoiled (timed spawn) | ~1.66M |
| 98-100 | Unspoiled (timed spawn) | ~1.67M |

The L91 normal-node collectables are less XP-efficient but available at all times.
The L93+ unspoiled collectables are the main XP source but only spawn at specific
Eorzean Times (every 12 in-game hours, roughly every 12 real minutes).

### Supplementary XP Sources

Don't rely solely on collectables. Use these too:
- **Grand Company daily supply missions** - massive XP chunks, do these every day
- **Wachumeqimeqi deliveries** - Dawntrail's custom delivery NPC (weekly capped, huge XP)
  - Unlock via quest "Wrought in Wachumeqimeqi" in Tuliyollal
  - Available at levels 90, 93, 95, 98
- **Levequests** - available from Tuliyollal, costs leve allowances
- **Gathering log completion** - bonus XP for first-time node gathers
- **Rested XP** - log off in a sanctuary for bonus XP

### Gear

- **Level 90**: Afflatus gathering gear (buy with Purple Gatherers' Scrips from Old Sharlayan)
- **Level 91+**: Dawntrail NQ/HQ vendor gear from Tuliyollal
- Meld **Gatherer's Guerdon X** materia to all available slots
- Target minimum **870 GP** for optimal collectable rotations

---

## Files

| File | Description |
|------|-------------|
| `generate_import_strings.py` | Python script that generates all import strings |
| `miner_90_100.json` | Miner item list with IDs, quantities, zones, and notes |
| `miner_90_100_import.txt` | GatherBuddy Reborn import string for Miner |
| `botanist_90_100.json` | Botanist item list with IDs, quantities, zones, and notes |
| `botanist_90_100_import.txt` | GatherBuddy Reborn import string for Botanist |
| `fisher_90_100.json` | Fisher item list with IDs, quantities, zones, and notes |
| `fisher_90_100_import.txt` | GatherBuddy Reborn import string for Fisher |

---

## How to Import into GatherBuddy Reborn

1. Open the contents of the `*_import.txt` file for the class you want
2. Copy the **entire** base64 string to your clipboard
3. In FFXIV, open GatherBuddy Reborn (`/gbr`)
4. Go to the **Auto-Gather** tab
5. Click the **clipboard import** button (paste icon) in the list toolbar
6. The list will appear with all items, quantities, and settings pre-configured
7. Enable the list and start auto-gathering

Alternatively, you can use the **"Import from TeamCraft"** button with the format
`<quantity>x <item name>` (one per line) if you prefer manual control.

---

## Item Reference

### Miner Collectables

| Item | Item ID | Level | Zone | Coords | Eorzean Time | Qty |
|------|---------|-------|------|--------|--------------|-----|
| Rarefied Raw Ihuykanite | 43917 | 91 | Kozama'uka | X:37, Y:21 | Always | 99 |
| Rarefied Raw Dark Amber | 43919 | 93 | Kozama'uka | X:7, Y:7 | 10:00 AM/PM | 50 |
| Rarefied Titanium Gold Ore | 43920 | 96 | Shaaloani | X:9.2, Y:24.2 | 8:00 AM/PM | 40 |
| Rarefied White Gold Ore | 44233 | 98 | Heritage Found | X:34.6, Y:8.3 | 4:00 AM/PM | 40 |

### Botanist Collectables

| Item | Item ID | Level | Zone | Coords | Eorzean Time | Qty |
|------|---------|-------|------|--------|--------------|-----|
| Rarefied Kozama'uka Chamomile | 43924 | 91 | Kozama'uka | X:27, Y:25 | Always | 99 |
| Rarefied Mountain Flax | 43926 | 93 | Urqopacha | X:5.8, Y:23.7 | 12:00 AM/PM | 50 |
| Rarefied Sweet Kukuru Bean | 43927 | 96 | Yak T'el | X:36.8, Y:34.8 | 2:00 AM/PM | 40 |
| Rarefied Acacia Bark | 44234 | 98 | Shaaloani | X:31.5, Y:20.5 | 6:00 AM/PM | 40 |

### Fisher Collectables

| Fish | Item ID | Level | Location | Bait | Qty |
|------|---------|-------|----------|------|-----|
| Zorlortor | 43682 | 91 | Chirwagur Lake, Urqopacha | Silkmoth Pupa | 99 |
| Plattershell | 43694 | 92 | Waters Hanu, Kozama'uka | Honeybee | 50 |
| Mirror Carp | 43722 | 94 | Yak Awak Tsoly, Yak T'el | Popper Lure | 40 |
| Glittergill | 43741 | 96 | Sapsweet Cenote, Yak T'el | Versatile Lure | 40 |
| Toari Sucker | 43755 | 98 | Lake Toari, Shaaloani | Popper Lure | 40 |

### Level 100 Collectables (Post-Leveling / Scrip Farming)

These are **not** included in the leveling import strings since they require level 100:

**Miner:**
| Item | Item ID | Zone | Time | Scrips |
|------|---------|------|------|--------|
| Rarefied Artificial Volcanic Rock | 43918 | Living Memory | Always | Purple |
| Rarefied Magnesite Ore | 43921 | Shaaloani | 8:00 AM/PM | Purple |
| Rarefied Ra'Kaznar Ore | 43922 | Heritage Found | 4:00 AM/PM | Orange |
| Rarefied Ash Soil | 43923 | Living Memory | 12:00 AM/PM | Orange |

**Botanist:**
| Item | Item ID | Zone | Time | Scrips |
|------|---------|------|------|--------|
| Rarefied Wild Agave | 43925 | Heritage Found | Always | Purple |
| Rarefied Dark Mahogany Log | 43928 | Yak T'el | 2:00 AM/PM | Purple |
| Rarefied Acacia Log | 43929 | Shaaloani | 6:00 AM/PM | Orange |
| Rarefied Windsbalm Bay Leaf | 43930 | Living Memory | 10:00 AM/PM | Orange |

---

## GatherBuddy Import String Format (Technical)

The import format used by GatherBuddy Reborn (source: `AutoGatherList.Config`):

1. Create a JSON object with the `Config` struct fields
2. Serialize to JSON string (Newtonsoft.Json format, no whitespace)
3. Convert to UTF-8 bytes
4. **Prepend version byte** (currently `5`)
5. **GZip compress** the entire byte array
6. **Base64 encode** the compressed data

The version byte is checked on import: currently accepts version 4 or 5.

```json
{
  "ItemIds": [43917, 43919],
  "Quantities": {"43917": 99, "43919": 50},
  "PrefferedLocations": {},
  "EnabledItems": {"43917": true, "43919": true},
  "Name": "List Name",
  "Description": "List description",
  "FolderPath": "",
  "Order": 0,
  "Enabled": false,
  "Fallback": false
}
```

Note: `PrefferedLocations` has an intentional typo (double 'f') matching the source code.

---

## Quantity Rationale

Quantities are set to provide enough collectables for the full level range with buffer:

- **L91 items (qty 99)**: Normal nodes, lower XP per turn-in, need more for 90-93 stretch
- **L93 items (qty 50)**: ~1.6M XP each, need ~19 turn-ins for 3 levels, extra for scrips
- **L96 items (qty 40)**: ~1.66M XP each, need ~13 turn-ins for 2 levels
- **L98 items (qty 40)**: ~1.67M XP each, need ~13 turn-ins for 2 levels

Total XP 90-100 is roughly 100-110M per class. These quantities plus supplementary
XP sources (GC dailies, Wachumeqimeqi, rested XP) should comfortably cover the journey.

## Regenerating

Run `python3 generate_import_strings.py` to regenerate all import strings and list files.
Edit the item lists in the Python script to adjust quantities or add/remove items.

---

## Data Sources

- Item IDs: [FFXIV consolegameswiki](https://ffxiv.consolegameswiki.com/wiki/)
- Leveling guides: [FFXIV Guild](https://ffxivguild.com/), [Gillionaire Girls](https://ffxivgillionaire.com/)
- Collectable lists: [consolegameswiki Collectables](https://ffxiv.consolegameswiki.com/wiki/Collectables)
- GatherBuddy format: [GatherBuddyReborn source](https://github.com/FFXIV-CombatReborn/GatherBuddyReborn) (`AutoGatherList.cs`, `Functions.cs`)
