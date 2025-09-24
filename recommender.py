def recommend(answers, brawlers):

    scores = {}

    for brawler_name, brawler_data in brawlers.items():

        brawler_points = 0
        if answers.get("playstyle") and brawler_data["playstyle"] == answers["playstyle"]:
            brawler_points += 1
        if brawler_data["difficulty"] == answers["difficulty"]:
            brawler_points += 1
        

        common_modes = set(answers["fav_mode"]) & set(brawler_data["best_modes"])
        brawler_points += len(common_modes)

        is_favorite = brawler_name in set(answers["fav_brawler"])
        if is_favorite:
            brawler_points += 1

        scores[brawler_name] = brawler_points

    return(scores)
