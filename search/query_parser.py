def parse_query(query):

    query = query.lower()

    if "shelf a" in query:
        return {
            "type": "shelf",
            "value": "Shelf A"
        }

    if "shelf b" in query:
        return {
            "type": "shelf",
            "value": "Shelf B"
        }

    if "shelf c" in query:
        return {
            "type": "shelf",
            "value": "Shelf C"
        }

    if "shelf d" in query:
        return {
            "type": "shelf",
            "value": "Shelf D"
        }

    if "walkway" in query:
        return {
            "type": "shelf",
            "value": "Walkway"
        }

    return None