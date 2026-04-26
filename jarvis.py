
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

    else:
        return {
            "response":"Command not recognized",
            "action": "none"
        }



