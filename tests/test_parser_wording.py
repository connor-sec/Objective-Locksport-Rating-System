"""Wording the LPU reader has to get right: negation, whole words, mixed rows (R29), open-ended counts (R20)."""
import pytest
import olrs

def pin(version='6 pin', notes='', features=(), mech='Pin-tumbler'):
    return olrs.build([dict(
        id='t', belt='Green', makeModels=[{'make': 'Acme', 'model': 'Test'}],
        version=version, lockingMechanisms=[mech], features=list(features), notes=notes,
    )])[0]

@pytest.mark.parametrize('notes', [
    'no spools', 'without spools', 'does not have any spools', "doesn't have spool drivers",
    'no serrated pins', 'no mushroom pins', 'no T-pins', 'no gin drivers', 'no barrel drivers',
    'no spools or serrated pins', 'no spools, mushrooms or serrated pins',
])
def test_a_negated_shape_is_not_a_shape(notes):
    out = pin('6 pin, standard pins', notes)
    assert (out['status'], out['_rows']) == ('SCORED', [(6, 'pin', 1)])

def test_a_negated_shape_leaves_no_shape_stated():
    out = pin(notes='no spools')
    assert out['status'] == 'UNSCORED'
    assert 'shape not stated' in out['missing_input']

def test_negation_does_not_reach_the_next_shape():
    assert pin(notes='no serrated pins, spool drivers')['_rows'] == [(6, 'pin', 3)]
    assert pin(notes='spools and no countermilling')['_rows'] == [(6, 'pin', 3)]

def test_negated_false_gates_on_a_lever_are_not_false_gates():
    out = pin('5 lever', 'does not have false gates', mech='Lever')
    assert out['status'] == 'UNSCORED'
    assert 'shape of lever row not stated' in out['missing_input']

@pytest.mark.parametrize('notes', ['original core', 'virgin key', 'imagining'])
def test_gin_inside_another_word_is_not_a_gin_driver(notes):
    assert pin(notes=notes, features=['Spool'])['_rows'] == [(6, 'pin', 3)]

@pytest.mark.parametrize('notes', ['gin drivers', 'barrel drivers', 'barrels'])
def test_real_gin_and_barrel_still_need_countermilling(notes):
    assert 'countermilling' in pin(notes=notes)['missing_input']
    assert pin(notes=notes + ', matched countermilling')['_rows'] == [(6, 'pin', 5)]

@pytest.mark.parametrize('notes', [
    'standard and spool drivers', 'spool and standard drivers', 'spools, regular pins',
    'all standard keypins, spool drivers', 'mostly standard keypins, spools',
    '1 standard, 5 spools', 'spools and serrated pins', 'serrated pins and T-pins',
    'spools and T-pins', 'gin drivers and spools, matched countermilling',
    'standard and serrated drivers',
])
def test_more_than_one_pin_rank_is_a_mixed_row(notes):
    out = pin(notes=notes)
    assert out['status'] == 'UNSCORED'
    assert 'mixed pin row (R29)' in out['missing_input']

def test_mixed_tags_are_a_mixed_row():
    assert 'R29' in pin(features=['Spool', 'Serrated'])['missing_input']

@pytest.mark.parametrize('notes, rank', [
    ('gin spool drivers, undercut milling', 5), ('barrel spools, matched countermilling', 5),
    ('T-spools', 4), ('spooled T-pins', 4), ('serrated spools', 3), ('serrated-spool drivers', 3),
    ('spools and mushrooms', 3),
])
def test_one_compound_shape_is_not_a_mixed_row(notes, rank):
    assert pin(notes=notes)['_rows'] == [(6, 'pin', rank)]

@pytest.mark.parametrize('notes', ['standard profile', 'standard cylinder', 'British Standard'])
def test_standard_about_something_else_is_not_a_pin_shape(notes):
    assert pin(notes=notes, features=['Spool'])['_rows'] == [(6, 'pin', 3)]
    assert pin(notes=notes)['status'] == 'UNSCORED'

@pytest.mark.parametrize('notes', ['shark-fin keypins', 'shark fin keypins', 'Shark-Fin'])
def test_shark_fin_is_unranked_with_or_without_a_hyphen(notes):
    assert 'shape not in rank table: shark fin' in pin(notes=notes, features=['Spool'])['missing_input']

@pytest.mark.parametrize('version', [
    'up to 6-7 pins', '6-7 or more pins', '6-7+ pins', '≥6-7 pins', 'usually 6-7 pins',
])
def test_an_open_ended_range_is_unscored(version):
    out = pin(version, features=['Spool'])
    assert out['status'] == 'UNSCORED'
    assert out['LDS'] == ''

def test_a_bounded_range_is_still_scored():
    out = pin('6-7 pins', features=['Spool'])
    assert (out['status'], out['LDS_low'], out['LDS_high']) == ('SCORED_RANGE', 12, 14)

def test_interactive_element_is_a_blocker_not_an_unranked_active_element():
    out = pin(features=['Spool', 'Interactive element'])
    assert (out['status'], out['blocker']) == ('SCORED', 'y')
    assert 'active element' in pin(features=['Spool'], notes='active elements')['missing_input']
