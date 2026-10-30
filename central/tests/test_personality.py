from ego.personality import load_personality


def test_personality_loads() -> None:
    text = load_personality()
    assert "Ego" in text
    assert "español llano" in text
