"""Shared fixtures. Loading the spaCy model is slow, so it's done once per test run."""
import pytest


@pytest.fixture(scope="session")
def nlp():
    from vcp.slots import build_nlp
    return build_nlp()


@pytest.fixture(scope="session")
def matcher(nlp):
    from vcp.slots import build_matcher
    return build_matcher(nlp)
