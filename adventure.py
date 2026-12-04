# adventure.py
# The Clockwork Isle: a replayable, command-line choose-your-own-adventure.


def read_choice(prompt, valid_choices):
    """Keep asking until the player enters one of the listed choices."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print("Please enter one of:", ", ".join(valid_choices))


def introduction():
    """Set the scene and begin the adventure."""
    print("\n" + "=" * 58)
    print(" THE CLOCKWORK ISLE")
    print("=" * 58)
    print(
        "\nA storm has carried you to an island that does not appear "
        "on any map. At its center stands a dark observatory, its "
        "great clock silent for a hundred years."
    )
    print(
        "\nAs lightning flashes offshore, the clock gives a single "
        "deep chime. In the drowned village below, a lantern lights "
        "itself—and someone calls your name."
    )
    input("\nPress Enter to begin...")


def drowned_village():
    """Scene 1: Choose a path through the drowned village."""
    print("\n--- THE DROWNED VILLAGE ---")
    print(
        "Water fills the village lanes. Three paths rise above the "
        "flood: a path to the elder's house, a trail into the forest, "
        "and a covered market road."
    )
    print("\n1. Seek the elder's warning.")
    print("2. Enter the whispering forest.")
    print("3. Visit the travelling market.")
    choice = read_choice("Choose 1, 2, or 3: ", ("1", "2", "3"))
    if choice == "1":
        return elders_warning()
    if choice == "2":
        return whispering_forest()
    return travelling_market()


def elders_warning():
    """Scene 2: The elder offers a warning and two routes onward."""
    print("\n--- THE ELDER'S WARNING ---")
    print(
        "The elder studies the clock's reflection in a bowl of rainwater. "
        "The island, they say, remembers every choice made beneath its "
        "roof of gears."
    )
    print("\n1. Ask the stone guardian to test your resolve.")
    print("2. Follow the elder's map into a hidden tunnel.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        return stone_guardian()
    return hidden_tunnel()


def whispering_forest():
    """Scene 2: The whispering forest offers two routes onward."""
    print("\n--- THE WHISPERING FOREST ---")
    print(
        "The trees lean over the path and whisper the name you have not "
        "yet earned. A silver fox watches from a clearing. Somewhere "
        "below, water runs through a hidden tunnel."
    )
    print("\n1. Follow the silver fox.")
    print("2. Look for the rusted bridge.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        return silver_fox()
    return rusted_bridge()


def travelling_market():
    """Scene 2: The market offers a letter and a compass."""
    print("\n--- THE TRAVELLING MARKET ---")
    print(
        "A travelling market keeps its lanterns lit against the storm. A "
        "merchant holds out the clockmaker's last letter in one hand and "
        "a brass compass in the other."
    )
    print("\n1. Read the last letter.")
    print("2. Take the brass compass.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        return last_letter()
    return brass_compass()


def stone_guardian():
    """Scene 3: A stone guardian tests the player's resolve."""
    print("\n--- THE STONE GUARDIAN ---")
    print(
        "A stone figure blocks the observatory door. It asks whether "
        "you will protect the island even if no one remembers your name."
    )
    print("\n1. Stand firm and promise to protect the island.")
    print("2. Ask the guardian to explain the riddle behind its question.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nThe guardian steps aside. The observatory's first light "
            "returns, and the island greets the dawn in safety."
        )
        return "ENDING: Guardian's Path"
    print(
        "\nYou solve the guardian's riddle: a promise is strongest "
        "when it is freely chosen. The stone door opens."
    )
    return "ENDING: Guardian's Riddle"


def hidden_tunnel():
    """Scene 3: A hidden tunnel offers two passages."""
    print("\n--- THE HIDDEN TUNNEL ---")
    print(
        "A hidden tunnel runs beneath the observatory. One passage smells "
        "of rain, and the other glows with warm candlelight."
    )
    print("\n1. Follow the rain passage.")
    print("2. Follow the candlelit passage.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nYou find the clock's missing gear, washed here by an old "
            "flood. Carrying it home, you become the village's Gearfinder."
        )
        return "ENDING: Rain Passage"
    print(
        "\nYou find the clockmaker's workshop and a note that reads: "
        "'Thank you for looking.' The clock wakes by itself."
    )
    return "ENDING: Candlelit Passage"


def silver_fox():
    """Scene 3: A silver fox leads the player to a moonlit bridge."""
    print("\n--- THE SILVER FOX ---")
    print(
        "A silver fox leads you through the trees to a moonlit bridge. "
        "On the far side, the observatory waits. The fox watches you, "
        "waiting for your choice."
    )
    print("\n1. Cross the moonlit bridge.")
    print("2. Stay with the fox.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nYou cross the bridge and wake the clock. The island's "
            "stars return, and the fox bows to you."
        )
        return "ENDING: Moonlit Bridge"
    print(
        "\nYou stay with the fox and learn the island's secret paths. "
        "Together you guard it, and its stories are never lost."
    )
    return "ENDING: Fox's Friend"


def rusted_bridge():
    """Scene 3: A rusted bridge crosses a dark river."""
    print("\n--- THE RUSTED BRIDGE ---")
    print(
        "A rusted bridge crosses a dark river. A ferryman waits at the "
        "far end, holding a lantern that never goes out."
    )
    print("\n1. Cross the rusted bridge.")
    print("2. Call out to the ferryman.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nYou cross the bridge carefully. On the far side, the "
            "observatory door opens by itself, and the clock wakes."
        )
        return "ENDING: Rusted Bridge"
    print(
        "\nThe ferryman carries you across in his lantern-lit boat and "
        "tells you the clock's secret. You wake it with a single word."
    )
    return "ENDING: Ferryman's Lantern"


def last_letter():
    """Scene 3: The clockmaker's last letter asks for a memory."""
    print("\n--- THE LAST LETTER ---")
    print(
        "The clockmaker's last letter reads: 'The key is not metal. It "
        "is a memory.' You must choose a memory to give the clock."
    )
    print("\n1. Offer a brave memory.")
    print("2. Offer a kind memory.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nYou offer a brave memory. The clock ticks once, twice, and "
            "bursts into light. The island wakes, and you are its hero."
        )
        return "ENDING: Brave Memory"
    print(
        "\nYou offer a kind memory. The clock sings a soft song, and "
        "the island's people wake smiling."
    )
    return "ENDING: Kind Memory"


def brass_compass():
    """Scene 3: A brass compass points to the observatory."""
    print("\n--- THE BRASS COMPASS ---")
    print(
        "The brass compass spins wildly, then points straight at the "
        "observatory. You must decide: follow it now, or wait for morning."
    )
    print("\n1. Follow the compass now.")
    print("2. Wait for morning.")
    choice = read_choice("Choose 1 or 2: ", ("1", "2"))
    if choice == "1":
        print(
            "\nYou follow the compass through the night and wake the "
            "clock at dawn. The island is free, and you are its guide."
        )
        return "ENDING: Brass Compass"
    print(
        "\nYou wait for morning. The compass leads you to a quiet garden "
        "where the clock's key has been growing all along."
    )
    return "ENDING: Morning Wait"


def play_game():
    """Play one complete game, from the introduction to an ending."""
    introduction()
    ending = drowned_village()
    print("\n" + "=" * 58)
    print(ending)
    print("=" * 58)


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
