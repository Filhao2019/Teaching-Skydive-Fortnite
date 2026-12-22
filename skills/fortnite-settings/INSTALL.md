# Install the fortnite-settings skill

The skill reads your Fortnite keybinds and sensitivity from the game's Settings screens and saves a control profile.

## Before you use it

- **Account risk:** Epic's [Terms of Service](https://legal.epicgames.com/epicgames/tos) prohibit using bot software to automate your use of its games, and your account can be suspended or terminated. An AI pressing keys or moving the mouse in Fortnite can fall under that, including the camera measurement on a private island.
- **AI training:** Terms reported to take effect on January 21, 2027 bar using game content as AI training data, including prompts the AI trains on. In ChatGPT, turn off **Settings > Data controls > Improve the model for everyone** before using this skill.

## Install

Download or clone this repository, open a terminal in its folder, then run one of these.

macOS:

```sh
sh skills/fortnite-settings/install.sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File skills\fortnite-settings\install.ps1
```

This copies the skill to `.agents/skills/fortnite-settings` in your home folder, where Codex looks for personal skills.

**If ChatGPT does not list the skill:** zip the `skills/fortnite-settings` folder, then in ChatGPT open **Plugins > Skills > Add > Upload from your computer**. Skill upload may not be available on every plan.

We have not confirmed that Skydive loads installed skills, and this skill has not been run against the game. If Skydive ignores it, open `SKILL.md`, paste its contents and the profile template into the chat, and ask it to follow them.

## Use

Open Fortnite, stay in the lobby, and say: **"Use the fortnite-settings skill."**

Run it again whenever you change a keybind or a sensitivity setting.
