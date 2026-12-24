from marketing_agents.seo import analyze as legacy
from marketing_ai.seo import analyze
from marketing_ai import __version__

def test_shared_seo():
    html = '<title>Demo</title><img alt><img alt="">'
    assert legacy(html)["missing_alt"] == analyze(html)["missing_alt"] == 1

def test_release_version():
    from importlib.metadata import version
    assert __version__ == version("digital-marketing-pro-ai-agents")
