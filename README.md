# story-payload-check

A small checker for story payloads. It reads a story (a title and a list of slides) and returns a list of what is wrong with it.

If the list comes back empty, the story is valid.

## What it checks

- the title is present and not empty
- there is at least one slide
- every slide has a media_url

## How to run

pip install -r requirements.txt
python -m pytest

## Proof that the test catches a real break

Both tests passing:

test_check.py::test_good_story_has_no_errors PASSED
test_check.py::test_slide_without_media_url_is_reported PASSED
2 passed

Then I broke the media_url check on purpose, changing the condition to `if False:`. The test failed:

FAILED test_check.py::test_slide_without_media_url_is_reported
AssertionError: assert [] == ['slide 0: media_url is missing']
1 failed, 1 passed

The empty list is what the checker returned once it stopped checking media_url. The list on the right is what the test demanded. That gap is the point: the test noticed a check had gone silent.

I put the line back and both tests passed again.
