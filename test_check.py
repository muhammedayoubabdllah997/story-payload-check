from check import check_story


def test_good_story_has_no_errors():
    story = {
        "title": "Summer camp",
        "slides": [{"media_url": "https://example.com/1.jpg"}],
    }
    assert check_story(story) == []


def test_slide_without_media_url_is_reported():
    story = {
        "title": "Summer camp",
        "slides": [{}],
    }
    assert check_story(story) == ["slide 0: media_url is missing"]
