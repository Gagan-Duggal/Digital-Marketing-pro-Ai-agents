import pytest

from marketing_agents.seo import analyze as legacy
from marketing_ai.seo import analyze
from marketing_ai import __version__

def test_shared_seo():
    html = '<title>Demo</title><img alt><img alt="">'
    assert legacy(html)["missing_alt"] == analyze(html)["missing_alt"] == 1

@pytest.mark.parametrize(("image", "missing"), [
    ("<img>", 1),
    ("<img alt>", 1),
    ('<img alt="">', 0),
    ("<img alt=''>", 0),
    ('<img alt="Bakery entrance">', 0),
])
def test_seo_alt_review_agrees_for_each_image(image, missing):
    html = '<title>Demo</title><meta name="description" content="Demo"><h1>Bakery</h1>' + image
    current = analyze(html)
    old = legacy(html)
    assert current["images"] == old["images"] == 1
    assert current["missing_alt"] == old["missing_alt"] == missing
    assert current["findings"] == (["Review images missing alt attributes."] if missing else [])
    assert old["issues"] == (["Review images missing alt attributes"] if missing else [])


def test_release_version():
    assert __version__ == "0.3.0"
