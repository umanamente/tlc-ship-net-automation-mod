# Ship Net Automation

![Ship Net Automation for The Last Caretaker](artwork/branding/github/readme-banner.png)

**[<img src="artwork/branding/github/nexus-mods-icon.png" width="20" height="20" alt=""> View on Nexus Mods](https://www.nexusmods.com/thelastcaretaker/mods/454)**

Ship Net Automation adds two buildable winch controllers to *The Last Caretaker*. Both attach to the stock fishing winch and use the ship's electrical network.

## Winch controllers

| Winch Automator Basic | Winch Automator Advanced |
| :---: | :---: |
| <a href="artwork/models/basic-winch-automator-v01.png"><img src="artwork/models/basic-winch-automator-v01.png" height="150" alt="Standalone 3D render of the Basic controller"></a> | <a href="artwork/models/rail-controller-v05.png"><img src="artwork/models/rail-controller-v05.png" height="150" alt="Standalone 3D render of the Advanced controller"></a> |
| **Engineering level 6 · 0 skill points**<br>Raises the net and flashes an amber lamp. Empty the stock drawer to resume fishing. | **Engineering level 10 · 0 skill points**<br>Moves catch into a 50 kg cabinet, then lowers the net when the drawer is empty. |
| <img src="artwork/branding/github/basic-installed.jpg" width="380" alt="Basic controller mounted across the front of the blue fishing winch"> | <img src="artwork/branding/github/advanced-installed.jpg" width="380" alt="Advanced cabinet mounted next to the blue fishing winch"> |

Build the researched controller on the winch, connect **POWER IN**, then interact with the onboard display to switch automation on or off. The display shows catch weight, net capacity and electrical draw.

## Installation

Close the game and install [UE4SS for The Last Caretaker](https://www.nexusmods.com/thelastcaretaker/mods/4?tab=files) and [Caretaker Kit](https://www.nexusmods.com/thelastcaretaker/mods/491?tab=files) 1.6.0 or later first. Both installation methods require them.

- **[Vortex](docs/gamers/installation.md#vortex) (recommended).** Choose **Mod Manager Download** on [Nexus Mods](https://www.nexusmods.com/thelastcaretaker/mods/454?tab=files), then enable and deploy the mod. Vortex places the files in all three folders automatically.
- **[Manual installation](docs/gamers/installation.md#manual-installation).** Open the release ZIP from Nexus or [GitHub Releases](https://github.com/umanamente/tlc-ship-net-automation-mod/releases). Copy its **Voyage** folder into the folder Steam opens under **Properties → Installed Files → Browse**. Merge the two **Voyage** folders. **Do not unpack the ZIP into `Paks` or `Paks\~mods`.**

Look for **Winch Automator Basic** and **Winch Automator Advanced** in **Engineering**. If they are missing, [check the installed files](docs/gamers/installation.md#check-the-installation).

See the [player guide](docs/gamers/guide.md) for research and operation, or [troubleshooting](docs/gamers/troubleshooting.md) for common issues. Each release, the ZIP's `BUILDINFO.json` and the [changelog](CHANGELOG.md) list the game versions and Steam BuildIDs used for building and testing.

For contributions, see [local development setup](docs/maintainers/development.md), the [asset pipeline](docs/maintainers/asset-pipeline.md) and [architecture decisions](docs/maintainers/adr/README.md). AI agents start with [AGENTS.md](AGENTS.md).
