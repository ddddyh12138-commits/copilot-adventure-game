# copilot-adventure-game

A command-line choose-your-own-adventure game in Python, built with GitHub Copilot.

You wake up on a mist-covered island, at the foot of a ruined observatory. Its massive clock has been frozen on the midnight hour for a hundred years — and it is about to wake. Every choice you make changes the story, and every playthrough can end differently.

## How to play

### Requirements

- Python 3 (no extra dependencies needed)

### Run the game

```bash
python adventure.py
```

### Controls

- Read the scene, then type the number of your choice and press Enter.
- For example, type `1`, `2`, or `3` when the game asks where to go.
- If you type something invalid, the game will simply ask again — it will not crash.
- After an ending, the game asks if you want to play again. Type `yes` (or `y`) to start a new adventure, or `no` (or `n`) to quit.

## The story

### Scene 1: The Drowned Village

You arrive in a village of shuttered houses and choose where to go first:

- Talk to the elder
- Enter the whispering forest
- Visit the travelling market

### Scene 2: Three paths

Depending on your first choice, you will face one of these scenes:

- **The Elder's Warning** — the elder shows you three doors: a carved oak door, a rusted iron door, and a door made of light.
- **The Whispering Forest** — follow the silver fox, search for a hidden tunnel, or head back to the village.
- **The Travelling Market** — read the last letter, take the brass compass, or leave the market.

### Scene 3: Six endings

Your second choice leads to one of six final scenes, each with two possible endings:

- **The Stone Guardian** — answer with courage or kindness.
- **The Hidden Tunnel** — take the rain passage or the candlelit passage.
- **The Silver Fox** — cross the moonlit bridge or stay with the fox.
- **The Rusted Bridge** — cross the bridge or call out to the ferryman.
- **The Last Letter** — offer a brave memory or a kind memory.
- **The Brass Compass** — follow the compass now or wait for morning.

## Endings

There are 12 different endings in total:

1. The Guardian's Path
2. The Guardian's Riddle
3. The Rain Passage
4. The Candlelit Passage
5. The Moonlit Bridge
6. The Fox's Friend
7. The Rusted Bridge
8. The Ferryman's Lantern
9. The Brave Memory
10. The Kind Memory
11. The Brass Compass
12. The Morning Wait

Play again to find them all!

## Files

- `adventure.py` — the complete game. Run it with `python adventure.py`.
- `README.md` — this file: how to play the game.
- `LICENSE` — MIT License.

## Built with GitHub Copilot

The game code and this README were generated with GitHub Copilot (Copilot Chat, free plan).
