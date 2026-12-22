# Install the fortnite-drop-spot skill

The skill researches drop spots on the current map, picks one for each match's bus route and works out the jump.

**Account risk:** Epic's [Terms of Service](https://legal.epicgames.com/epicgames/tos) prohibit using bot software to automate your use of its games, and accounts can be suspended or terminated. An AI steering your drop in a match can fall under that. See also the AI training note in the [settings skill](../fortnite-settings/INSTALL.md).

## Install

From the repository folder:

macOS:

```sh
sh skills/fortnite-drop-spot/install.sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File skills\fortnite-drop-spot\install.ps1
```

If ChatGPT does not list the skill, zip the `skills/fortnite-drop-spot` folder and upload it under **Plugins > Skills > Add > Upload from your computer**.

The jump calculator needs Python 3. Without it, the skill uses a rule of thumb.

## Use

1. Before playing, say: **"Use the fortnite-drop-spot skill to research drop spots."**
2. Start a match yourself, then say: **"Pick my drop."**

Research takes a while, so do it before you queue.

## Not yet tested

The skill has not been run against Fortnite, fortnite.gg or Skydive. The drop speeds and heights are unofficial estimates until you measure your own.
