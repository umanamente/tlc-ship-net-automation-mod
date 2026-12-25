# 0014 · Cabinet capacity is a cheat setting in Caretaker Kit

**Status** — Accepted.

## Context

Players who enlarge the stock net with another mod asked for a larger Advanced cabinet. The cooked cabinet holds 50 kg. The mod had no player settings beyond the Debug switch.

## Decision

- Embed the Caretaker Kit SDK and publish the settings through it.
- List Caretaker Kit 1.6.0 or later as a required mod for players, because it draws the settings and its slider accepts typed values from that version. The Lua code does not enforce this. Without the host the automators and F4 keep working with the last saved capacity.
- Tag the capacity `cheat`. Kit hides it until the player enables the Cheats filter.
- Accept any whole number from 50 to 3000 kg. The slider has eight stops, 50, 100, 200, 300, 500, 1000, 1500 and 3000 kg, and a number field beside it takes an exact value. A linear slider over this range makes small values hard to pick. Kit prints captions for up to eight stops.
- Store the value in the SDK's per-user JSON file.
- Apply the value with the native `SetMaxWeightLimit` on the bound cabinet. The game does not mark `MaxWeightLimit` as saved, so apply it again after each binding.
- Leave the native limit alone while the setting has its default value and has not been changed since binding. Another mod may have raised it.

## Consequences

Haul decisions, the LED gauge and the storage window read the live limit and need no changes. Lowering the limit leaves the contents in place. The transfer rate from [ADR 0005](0005-paced-and-verified-cargo-transfer.md) stays at 5 kg/s, so filling a large cabinet takes minutes.

## Verification

Automated tests cover the saved value, an unreadable file, the native setter and reapplication after rebinding. [Settings tests](../../../tests/test_caretakerkit.py) · [Binding tests](../../../tests/test_fit.py)

The release build was run in the game with Caretaker Kit 1.6.0, and the cabinet setting changed as expected.

Not confirmed separately in the game. Fill the cabinet above 50 kg, save, restart and compare the contents. Lower the limit below the current weight and withdraw items. Check whether the number of slots limits a large cabinet.
