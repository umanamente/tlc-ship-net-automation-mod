# Troubleshooting

## Crash before the main menu after updating to 0.12

If the crash report mentions `DA_Item_Module_WinchAutomator` and `Bad name index`, check the **built_against** entry in `Voyage\Binaries\Win64\ue4ss\Mods\ShipNetAutomation\BUILDINFO.json`. Game 0.12 needs the [package built for 0.12](installation.md). Close the game and update the entire mod, including the three files under `Voyage\Content\Paks`. Check for leftover copies under `Paks\~mods`. This error occurs while loading the recipe, before the game reads a world save.

## Missing from Engineering

Look for **Winch Automator Basic** and **Winch Automator Advanced**. The mod adds controllers for the ship's existing fishing winch, so searching for a new net can miss both entries.

1. [Check all three installation folders](installation.md#check-the-installation). If you unpacked the entire ZIP under `Paks\~mods`, [reinstall the mod](installation.md) from the original ZIP.
2. Launch the game, load your save and open `Voyage\Binaries\Win64\ue4ss\UE4SS.log`. Search for `[ShipNetAutomation]`.
   - **No line showing the mod version followed by `loaded`.** Check that UE4SS is installed for your game version and that `enabled.txt` and `Scripts\main.lua` are in the ShipNetAutomation mod folder.
   - **`research or item is missing from the game asset registry`.** The script loaded, but the game could not find the research or recipe. Check the three `ShipNetWinch_v07_P` files in `Voyage\Content\Paks` and the `.uplugin` in `Voyage\Mods\ShipNetAutomationCatalogue`.
3. If the entries are still missing, include your game, mod and UE4SS versions, installation method and relevant log lines in your report.

## Missing from the Build menu

Research the controller in **Engineering** first. Basic requires level 6 and Advanced requires level 10. Both are free to research from version 0.3.0 onward.

## Settings are missing from Mod Settings

Install or update [Caretaker Kit](https://www.nexusmods.com/thelastcaretaker/mods/491?tab=files) to 1.6.0 or later, then restart the game. If **Cabinet capacity** is missing from the Ship Net Automation page, enable the **Cheats** filter at the bottom of the mod list. An older Caretaker Kit shows a number field without the slider.

## Placement and operation

- **Red preview.** Check that the preview is aimed at the right area of the winch and that the mount is clear of cables, obstructions and an existing automator.
- **Lightning icon on the whole display.** The receiver has no stored electricity. Attach a live cable and let it recharge. The switch returns when the receiver has charge.
- **Raised drawer stays up.** Empty the Basic drawer. For Advanced, check power, cabinet space and the saved automation setting.
- **Diagnostic information.** Open **F4 → Settings** and enable the Debug tab. The UE4SS log reports the shortcut if F4 is already in use. The mod records the active game identity in **ShipNetAutomation/Logs/game-version.json**.
