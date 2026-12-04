# The Clockwork Isle

A command-line choose-your-own-adventure game in Python, built with GitHub Copilot.

A storm has carried you to an island that does not appear on any map. At its center stands a dark observatory, its great clock silent for a hundred years. As lightning flashes offshore, the clock gives a single deep chime, a lantern lights itself in the drowned village below, and someone calls your name.

Every choice you make changes the story. Can you wake the clock and find all twelve endings?

## How to play

### Requirements

- Python 3
- No extra dependencies are needed — the game uses only the Python standard library.

### Run the game

```bash
python adventure.py
```

### Controls

1. Read the scene on the screen.
2. Type the number of your choice (`1`, `2`, or `3`) and press Enter.
3. If you type something invalid, the game simply asks again — it will not crash.
4. After an ending, the game asks if you want to play again. Type `yes` (or `y`) to start a new adventure, or `no` (or `n`) to quit.

## The story

### Scene 1 — The Drowned Village

Water fills the village lanes. Three paths rise above the flood:

1. **Seek the elder's warning.**
2. **Enter the whispering forest.**
3. **Visit the travelling market.**

### Scene 2 — Three paths

Your first choice leads to one of these scenes:

- **The Elder's Warning** — The elder studies the clock's reflection in a bowl of rainwater. Ask the stone guardian to test your resolve, or follow the elder's map into a hidden tunnel.
- **The Whispering Forest** — The trees whisper a name you have not yet earned. A silver fox watches from a clearing. Follow the fox, or look for the rusted bridge.
- **The Travelling Market** — A merchant holds out the clockmaker's last letter in one hand and a brass compass in the other. Read the letter, or take the compass.

### Scene 3 — Six final scenes

Your second choice leads to one of six final scenes, each with two possible endings:

- **The Stone Guardian** — Stand firm and promise to protect the island, or ask the guardian to explain its riddle.
- **The Hidden Tunnel** — Follow the rain passage, or follow the candlelit passage.
- **The Silver Fox** — Cross the moonlit bridge, or stay with the fox.
- **The Rusted Bridge** — Cross the rusted bridge, or call out to the ferryman.
- **The Last Letter** — The key is not metal. It is a memory. Offer a brave memory, or offer a kind memory.
- **The Brass Compass** — Follow the compass now, or wait for morning.

## Endings

There are **12 different endings** in total — two for each final scene:

1. Guardian's Path
2. Guardian's Riddle
3. Rain Passage
4. Candlelit Passage
5. Moonlit Bridge
6. Fox's Friend
7. Rusted Bridge
8. Ferryman's Lantern
9. Brave Memory
10. Kind Memory
11. Brass Compass
12. Morning Wait

Every ending is reachable. Play again to find them all!

## Files

- `adventure.py` — the complete game. Run it with `python adventure.py`.
- `README.md` — this file: how to play the game.
- `LICENSE` — MIT License.

## Built with GitHub Copilot

The game code and this README were generated with GitHub Copilot (Copilot Chat, free plan).
