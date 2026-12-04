# adventure.py
# A replayable command-line choose-your-own-adventure game.
# Run it with: python adventure.py


def read_choice(prompt, valid_choices):
    """Ask the player to choose, and keep asking until they enter a valid choice."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please enter one of:", ", ".join(valid_choices))


def introduction():
    """Print the opening of the game."""
    print("\n" + "=" * 55)
    print(" THE CLOCKWORK ISLE")
    print("=" * 55)
    print(
        "\nYou awaken on the shore of a mist-covered island. "
        "Above you towers a ruined observatory whose massive clock "
        "has been frozen on the midnight hour for a hundred years."
    )
    print(
        "Legend says that whoever wakes the clock can set its magic "
        "loose -- or finally set the isle free."
    )
    print("\nYou carry only a compass, a lantern, and a letter that")
    print("simply says: \"The key is somewhere on this island.\"")


def village_scene():
    """Scene 1: The player arrives in the village and chooses where to go next."""
    print("\n--- Scene 1: The Drowned Village ---")
    print("You follow a stone path to a village of shuttered houses.")
    print("A friendly elder, a whispering forest, and a travelling")
    print("market all wait for you.")
    choice = read_choice(
        "\nWhere do you go? (1) Talk to the elder, (2) Enter the forest, (3) Visit the market: ",
        ("1", "2", "3"),
    )
    if choice == "1":
        return elder_scene()
    if choice == "2":
        return forest_scene()
    return market_scene()


def elder_scene():
    """Scene 2: The elder shows the player three doors."""
    print("\n--- Scene 2: The Elder's Warning ---")
    print("The elder grips your arm. \"The clock is a heart, not a machine.\"")
    print("\"It listens. Choose a door, and it will remember.\"")
    print("\nThree doors stand behind the elder:")
    print("  (1) A carved oak door")
    print("  (2) A rusted iron door")
    print("  (3) A door made of light")
    choice = read_choice("\nWhich door do you open? (1/2/3): ", ("1", "2", "3"))
    if choice == "1":
        return guardian_scene()
    if choice == "2":
        return tunnel_scene()
    return fox_scene()


def forest_scene():
    """Scene 2: The player enters the whispering forest."""
    print("\n--- Scene 3: The Whispering Forest ---")
    print("The trees lean close, whispering your name.")
    print("A silver fox watches from a clearing. Somewhere nearby,")
    print("water drips in a hidden tunnel.")
    choice = read_choice(
        "\nDo you (1) follow the fox, (2) search for the tunnel, or (3) head back to the village? ",
        ("1", "2", "3"),
    )
    if choice == "1":
        return fox_scene()
    if choice == "2":
        return tunnel_scene()
    print("\nYou turn back towards the village.")
    return elder_scene()


def market_scene():
    """Scene 2: The player visits the travelling market."""
    print("\n--- Scene 2: The Travelling Market ---")
    print("The market sells maps, candles, and one last letter.")
    print("A merchant offers you a choice: trust the letter, or")
    print("trust a brass compass she claims was the clock's own.")
    choice = read_choice(
        "\nDo you (1) read the letter, (2) take the compass, or (3) leave the market? ",
        ("1", "2", "3"),
    )
    if choice == "1":
        return letter_scene()
    if choice == "2":
        return compass_scene()
    print("\nYou leave the market and follow the forest path.")
    return fox_scene()


def guardian_scene():
    """Scene 3: The stone guardian asks the player a question."""
    print("\n--- Scene 3: The Stone Guardian ---")
    print("A stone guardian blocks the observatory steps. Its eyes")
    print("glow as it asks: \"What wakes the clock?\"")
    choice = read_choice("\nAnswer (1) Courage, or (2) Kindness: ", ("1", "2"))
    if choice == "1":
        return "THE GUARDIAN'S PATH -- You answer with courage, and the guardian opens the gate. You climb to the clock, wake it gently, and the isle's mist lifts. You are its Keeper."
    return "THE GUARDIAN'S RIDDLE -- You answer with kindness, and the guardian smiles for the first time in a hundred years. It steps aside, and the isle's people return to a free village. You are a friend of the isle."


def tunnel_scene():
    """Scene 3: The player explores a hidden tunnel."""
    print("\n--- Scene 3: The Hidden Tunnel ---")
    print("You find a tunnel under the observatory. It is dark, and")
    print("two passages branch ahead: one smells of rain, the other")
    print("of warm candlelight.")
    choice = read_choice("\nTake (1) the rain passage, or (2) the candlelit passage: ", ("1", "2"))
    if choice == "1":
        return "THE RAIN PASSAGE -- You follow the rain passage and find the clock's missing gear, washed here by a flood. You carry it home, and the village celebrates you as the Gearfinder."
    return "THE CANDLELIT PASSAGE -- You follow the candlelight and find a tiny workshop where the clockmaker left a note: \"Thank you for looking.\" The clock wakes by itself, and you become its storyteller."


def fox_scene():
    """Scene 3: The silver fox leads the player to a bridge."""
    print("\n--- Scene 3: The Silver Fox ---")
    print("The fox leads you to a moonlit bridge. On the far side,")
    print("the observatory waits. The fox waits, watching you.")
    choice = read_choice("\nDo you (1) cross the bridge, or (2) stay with the fox? ", ("1", "2"))
    if choice == "1":
        return "THE MOONLIT BRIDGE -- You cross the bridge, wake the clock, and the island's stars return. The fox bows, and you become the Clockwaker."
    return "THE FOX'S FRIEND -- You stay with the fox and learn the island's secret paths. Together, you guard the isle, and its stories are never lost. You are the Foxfriend."


def bridge_scene():
    """Scene 3: The player crosses a rusted bridge."""
    print("\n--- Scene 3: The Rusted Bridge ---")
    print("A rusted bridge crosses a dark river. A ferryman waits")
    print("at the far end, holding a lantern.")
    choice = read_choice("\nDo you (1) cross the bridge, or (2) call out to the ferryman? ", ("1", "2"))
    if choice == "1":
        return "THE RUSTED BRIDGE -- You cross the rusted bridge carefully. On the far side, the observatory's door opens by itself, and the clock wakes. You are the Bridgekeeper."
    return "THE FERRYMAN'S LANTERN -- You call out, and the ferryman carries you across in his lantern-lit boat. He tells you the clock's secret, and you wake it with a single word. You are the Lanternbearer."


def letter_scene():
    """Scene 3: The player reads the last letter."""
    print("\n--- Scene 3: The Last Letter ---")
    print("The letter reads: \"The key is not metal. It is a memory.\"")
    print("You must choose a memory to give the clock.")
    choice = read_choice("\nOffer (1) a brave memory, or (2) a kind memory: ", ("1", "2"))
    if choice == "1":
        return "THE BRAVE MEMORY -- You offer a brave memory, and the clock ticks once, twice, then bursts into light. The isle wakes, and you are its Hero."
    return "THE KIND MEMORY -- You offer a kind memory, and the clock sings a soft song. The isle's people wake smiling, and you are its Heart."


def compass_scene():
    """Scene 3: The player follows the brass compass."""
    print("\n--- Scene 3: The Brass Compass ---")
    print("The compass spins wildly, then points at the observatory.")
    print("You must decide: follow it now, or wait for morning.")
    choice = read_choice("\nDo you (1) follow the compass now, or (2) wait for morning? ", ("1", "2"))
    if choice == "1":
        return "THE BRASS COMPASS -- You follow the compass through the night and wake the clock at dawn. The isle is free, and you are its Guide."
    return "THE MORNING WAIT -- You wait for morning, and the compass leads you to a quiet garden where the clock's key has been growing all along. You are the Gardener."


def play_game():
    """Play one full adventure, from the introduction to an ending."""
    introduction()
    ending = village_scene()
    print("\n" + "-" * 55)
    print(ending)
    print("-" * 55)


def main():
    """Run the game, and offer to play again after each ending."""
    while True:
        play_game()
        choice = read_choice(
            "\nWould you like to play again? (yes/no): ",
            ("yes", "y", "no", "n"),
        )
        if choice in ("no", "n"):
            print("\nThank you for playing The Clockwork Isle!")
            break


if __name__ == "__main__":
    main()
