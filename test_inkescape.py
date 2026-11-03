from inkescape import Action, Actions


def test_select_by_class() -> None:
    assert str(Action.select_by_class('foo')) == 'select-by-class:foo'
    assert str(Actions().select_by_class('foo')) == 'select-by-class:foo'
