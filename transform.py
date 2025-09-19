def transform_data(raw: dict) -> dict:
    try:
        data = raw["results"]
        transformed = []
        for user in data:
            transformed.append({
                "first_name": user["name"]["first"],
                "last_name": user["name"]["last"],
                "email": user["email"],
                "country": user["location"]["country"]
            })
        return transformed
    except (KeyError, ValueError, TypeError) as e:
        print(f"Error transforming data: {e}")
        return None