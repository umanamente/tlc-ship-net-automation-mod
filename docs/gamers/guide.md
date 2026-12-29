# Using the winch automators

## Research and build

Research **Winch Automator Basic** at level 6 and **Winch Automator Advanced** at level 10. Both are free to research. Open the ordinary Build menu and aim the preview at the stock fishing winch. Basic mounts at the front and Advanced fits over the drawer. A green preview indicates a valid mount. Connect a live cable to **POWER IN** after fabrication.

| Materials | Basic | Advanced |
| --- | --- | --- |
| Alloy Frames | 2 | 4 |
| Conduit Wiring | 2 | 3 |
| Magnetic Coils | 1 | 2 |
| Logic Chips | 1 | 2 |
| Display Screen | 1 | 1 |
| Connector Ports | 1 | 1 |

## Run a fishing cycle

Aim at the display and press the game's **Interact** action. Use the on-screen switch to turn automation on or off. **Esc** exits the close view. The device saves its switch setting.

For a near-full haul, both versions wait for the catch to reach the current net capacity minus 1 kg, then wait three game seconds without a weight increase. Basic draws 500 W while powered and enabled. Its amber lamp flashes when the raised drawer has catch. Empty the stock drawer to let Basic lower the net.

Advanced draws 500 W while waiting and up to 4 kW during a cycle. It can also haul as soon as the catch weighs at least as much as the free space in its 50 kg cabinet and some catch fits. After unloading what fits, it lowers the net with any remaining catch if the net still has room to fish. If the net is full or within 1 kg of full and the cabinet cannot take more, make room in the cabinet to resume unloading. Open the cabinet by aiming at its casing. The LED gauge pulses red when the cabinet is almost full or none of the remaining catch will fit in the raised position.

You can haul at any weight using the stock lever. Advanced transfers what fits while it has power. If automation is off, the drawer stays raised after the manual haul.

## Change the cabinet capacity

The mod's settings open through [Caretaker Kit](https://www.nexusmods.com/thelastcaretaker/mods/491), a [required mod](installation.md). Open **Mod Settings → Ship Net Automation** and enable the **Cheats** filter at the bottom of the mod list. **Cabinet capacity** sets the weight limit of the Advanced cabinet from 50 to 3000 kg. Drag the slider to a common value, or click the number beside it and type an exact one. The default is 50 kg.

The change applies immediately to the mounted cabinet and is stored for your Windows user, so it covers all your saves. Lowering the limit keeps the contents, and automatic unloading waits until there is room. Unloading still runs at 5 kg/s, so 1500 kg takes about five minutes.

If Caretaker Kit is missing or disabled, the automators keep working with the last saved capacity, but you cannot change it in the game.

If you see **Install CaretakerKit**, select the mod name below it to see which mods use Kit. Select **×** to shrink the button or **«** to restore it. The game remembers your choice across restarts.
