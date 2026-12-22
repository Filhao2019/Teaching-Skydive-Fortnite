# Teaching Skydive Fortnite

Everything Skydive (the computer-control mode in ChatGPT) needs to learn Fortnite Battle Royale. The goal: **win a match.**

People can read it too. It's a plain beginner-to-first-win guide.

## Start here

1. **Install the skills:**
   - [fortnite-settings](skills/fortnite-settings/INSTALL.md): learns your keys and sensitivity.
   - [fortnite-drop-spot](skills/fortnite-drop-spot/INSTALL.md): picks where to land and works out the drop.
2. **Read the guide** in order: [guide/README.md](guide/README.md).
3. **Practise** with the [drills](guide/09-practice-drills.md), moving on only when a drill's pass mark is met.
4. **Advanced building:** paste the [training prompt](prompts/advanced-building-session.md) into a new session.

## Before you let an AI play

Epic's [Terms of Service](https://legal.epicgames.com/epicgames/tos) prohibit using bot software to automate your use of its games, and accounts can be suspended or terminated. An AI playing Fortnite for you can fall under that. Read the terms and decide before you try it.

## How current is this?

Written on December 22, 2026, during Fortnite Infinite Season 1 (v44.10). It comes from web search summaries and general gameplay knowledge, and **has not been tested in game**. Fortnite changes often: when the game and the guide disagree, the game is right, and a fix is welcome.

## Contributing

Anyone can suggest a change with a pull request. It is added only after the maintainer approves it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Training Skydive

You don't train a model here: Skydive or ChatGPT reads these notes and follows them while it plays. Don't ask it to read the whole repo every session. Paste this instead:

```text
Learn to play Fortnite from https://github.com/Filhao2019/Teaching-Skydive-Fortnite
Read guide/README.md first, then only the chapter for what we're practising today. Skip guide/sources.md.
Use my keys from fortnite-control-profile.md (or run the fortnite-settings skill).
At the end, write a short progress log: what passed, what failed, what to try next.
```

Next time, paste the same prompt with your last progress log, so it carries on without re-reading what it has already passed. If it can't open links, attach the chapter file instead.

**Optional:** if your notes grow large, keep them in an [Obsidian](https://obsidian.md) vault (one short note per skill) or build a [Graphify](https://github.com/Graphify-Labs/graphify) knowledge graph, so the AI can look up just the part it needs. This needs an AI that can open those files, and for a repo this small the prompt above is enough.

## License

[MIT](LICENSE). This is a fan project, not affiliated with or endorsed by Epic Games or OpenAI.
