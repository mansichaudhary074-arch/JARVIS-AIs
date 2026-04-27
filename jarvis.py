
def process_command(user_input):
    user_input = user_input.lower().strip()

    print("Processing:", user_input)

    if "search" in user_input:
        query = user_input.replace("search", "").strip()
        return {
            "response": f"Searching {query}",
            "action": "open_url",
            "url": f"https://www.google.com/search?q={query}"
        }

    elif "open" in user_input:
        site = user_input.replace("open", "").strip().replace(" ", "")
        return {
            "response": f"Opening {site}",
            "action": "open_url",
            "url": f"https://www.{site}.com"
        }

    elif "play" in user_input:
        song = user_input.replace("play", "").strip()

        return {
            "response": f"Playing {song}",
            "action": "open_url",
            "url": f"https://www.youtube.com/results?search_query={song}+official+song"
        }

    else:
        return {
            "response":"Command not recognized",
            "action": "none"
        }



