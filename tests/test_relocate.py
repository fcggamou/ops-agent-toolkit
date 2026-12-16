def test_target():
    from ops_toolkit.relocate import target
    assert target().startswith("0x")
