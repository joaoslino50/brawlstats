import inquirer

def get_answers():
    questions = [
        # Playstyle
        inquirer.List(
            "playstyle",
            message="What's your playstyle?",
            choices=["Aggressive", "Passive", "Balanced"]
        ),
        # Difficulty
        inquirer.List(
            "difficulty",
            message="What difficulty do you prefer for your brawlers?",
            choices=["Easy", "Medium", "Hard"]
        ),
        # Favorite game modes (multiple choice)
        inquirer.Checkbox(
            "fav_mode",
            message="Select your favorite game modes:",
            choices=["Showdown", "Knockout", "Basketbrawl", "Gem Grab"]
        ),
        # Favorite brawlers (multiple choice)
        inquirer.Checkbox(
            "fav_brawler",
            message="Select your favorite brawlers:",
            choices=["Shelly", "Colt", "Bull", "Brock", "Jessie", "Nita", "Leon"]
        )
    ]

    answers = inquirer.prompt(questions)
    return answers