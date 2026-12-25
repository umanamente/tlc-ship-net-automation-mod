# Installation

**Close the game** and install [UE4SS for The Last Caretaker](https://www.nexusmods.com/thelastcaretaker/mods/4?tab=files) for your game version. Then install [Caretaker Kit](https://www.nexusmods.com/thelastcaretaker/mods/491?tab=files) 1.6.0 or later, which provides the mod's settings in the game. Both Vortex and manual installs require these two mods.

- **Game 0.12.0** — Use the ZIP built for **0.12.0.656598** (Steam BuildID **27464364**). The older 0.3.0 package can crash this build before the main menu. Replace all three `ShipNetWinch_v07_P` files together, even though their names are unchanged.
- **Update 7.0** — Use [Ship Net Automation 0.3.0](https://github.com/umanamente/tlc-ship-net-automation-mod/releases/tag/v0.3.0) for game version **0.11.0.655540** (Steam BuildID **27024100**).
- **Update 6** — Use [Ship Net Automation 0.2.1](https://github.com/umanamente/tlc-ship-net-automation-mod/releases/tag/v0.2.1) and follow the instructions in that ZIP.

If you unpacked the whole ZIP under `Paks` or `Paks\~mods`, move the misplaced Ship Net Automation files out of the game folder before reinstalling. Leave the game's files and other mods in place.

## Vortex

**Recommended.** Vortex reads the file paths in the ZIP and puts all three parts of the mod in place automatically.

1. Set up *The Last Caretaker* in Vortex with the [game extension](https://www.nexusmods.com/site/mods/1624).
2. Select **Mod Manager Download** on the [Nexus Files tab](https://www.nexusmods.com/thelastcaretaker/mods/454?tab=files). If you already have the ZIP, use **Install From File** in Vortex and select the ZIP without extracting it.
3. Enable and deploy **Ship Net Automation** in Vortex.

## Manual installation

**Do not unpack the ZIP into `Paks`, `~mods` or a `Mods` folder.** Only three of the mod's files belong in `Paks`. The research catalogue and UE4SS scripts go elsewhere.

1. Download the mod ZIP from [Nexus Mods](https://www.nexusmods.com/thelastcaretaker/mods/454?tab=files) or choose `ShipNetAutomation-<version>.zip` under **Assets** on [GitHub Releases](https://github.com/umanamente/tlc-ship-net-automation-mod/releases). Skip the **Source code** downloads.
2. In your Steam Library, right-click *The Last Caretaker* and choose **Properties → Installed Files → Browse**.
3. Stay in the folder Steam opens. You should see a **Voyage** folder there. **Do not open it yet.**
4. Open the ZIP in File Explorer. Copy only its **Voyage** folder into the folder Steam opened and merge it with the existing **Voyage** folder. Leave `vortex_override_instructions.json` in the ZIP.

## Check the installation

In Steam, open **Properties → Installed Files → Browse**. Check that the files below are in place. If you see `Voyage\Voyage\Content`, you copied the folder one level too deep.

~~~text
Voyage\Content\Paks\
    ShipNetWinch_v07_P.pak
    ShipNetWinch_v07_P.ucas
    ShipNetWinch_v07_P.utoc
Voyage\Mods\ShipNetAutomationCatalogue\
    ShipNetAutomationCatalogue.uplugin
Voyage\Binaries\Win64\ue4ss\Mods\ShipNetAutomation\
    enabled.txt
    Scripts\main.lua
~~~

This list shows only the key files. Keep the entire **Voyage** folder from the ZIP.

Launch the game, load your save and open **Engineering**. The mod adds controllers for the existing fishing winch. Look for **Winch Automator Basic** (level 6) and **Winch Automator Advanced** (level 10). Both cost zero skill points starting with version 0.3.0. Research a controller to add it to the **Build** menu.

## Update or uninstall

Close the game before updating. Update in Vortex if you installed through Vortex. For a manual update, repeat the copy step and replace the existing mod files when prompted.

Before uninstalling, empty and dismantle the automators in-game and back up any save you want to keep using.
