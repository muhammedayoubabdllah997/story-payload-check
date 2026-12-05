```
def check_story(story):
    errors = []

    if "title" not in story or not story["title"]:
        errors.append("title is missing")

    if "slides" not in story or not story["slides"]:
        errors.append("slides is empty")
        return errors

    for index, slide in enumerate(story["slides"]):
        if "media_url" not in slide:
            errors.append("slide " + str(index) + ": media_url is missing")

    return errors
```
