"""Rank adjustments and UNSCORED triggers, through the LPU reader."""
import json
import olrs

def entry(**kw):
    base = dict(
        id='t', belt='Green',
        makeModels=[{'make': 'Acme', 'model': 'Test'}],
        version='', lockingMechanisms=['Pin-tumbler'], features=[], notes='',
    )
    base.update(kw)
    return base

def test_lever_adjustment_adds_one_rank():
    out = olrs.generic(entry(version='5 lever', lockingMechanisms=['Lever'], features=['False gates']))
    assert out['status'] == 'SCORED'
    assert out['_rows'] == [(5, 'lever', 7)]

def test_disc_floor_and_disc_blocking_adjustment():
    plain = olrs.generic(entry(version='11 disc', lockingMechanisms=['Disc detainer'], features=['False gates']))
    assert plain['_rows'] == [(11, 'disc', 6)]
    assert plain['_blk'] is False
    protec = olrs.generic(entry(
        version='11 disc', lockingMechanisms=['Disc detainer'],
        features=['False gates', 'Disc blocker system', 'Disc controller'],
    ))
    assert protec['_rows'] == [(11, 'disc', 7)]
    assert protec['_blk'] is True

def test_dimple_keyway_adjustment_at_three_rows():
    out = olrs.generic(entry(version='18 pin, 3 rows all spools', lockingMechanisms=['Dimple']))
    assert out['status'] == 'SCORED'
    assert out['_rows'] == [(18, 'dimple', 4)]  # spool 3, then +1

def test_dimple_without_a_row_count_is_unscored():
    out = olrs.generic(entry(version='10 pin spool', lockingMechanisms=['Dimple'], features=['Spool']))
    # "spool" is in the version; the row count is not
    assert out['status'] == 'UNSCORED'
    assert 'row' in out['missing'].lower()

def test_missing_mechanism_is_unscored():
    out = olrs.generic(entry(lockingMechanisms=[]))
    assert out['status'] == 'UNSCORED'
    assert 'mechanism' in out['missing']

def test_unknown_mechanism_is_unscored():
    out = olrs.generic(entry(lockingMechanisms=['Sidebar']))
    assert out['status'] == 'UNSCORED'
    assert 'position count' in out['missing']

def test_pin_shape_must_be_stated():
    out = olrs.generic(entry(version='4 pin'))
    assert out['status'] == 'UNSCORED'
    assert 'shape' in out['missing']

def test_stated_standard_pins_score():
    out = olrs.generic(entry(version='4 pin standard pins'))
    assert out['status'] == 'SCORED'
    assert out['LDS'] == 2

def test_bounded_part_count_scores_both_ends():
    out = olrs.build([entry(id='range-pin', version='7-8 pin', features=['Spool'])])[0]
    assert out['status'] == 'SCORED_RANGE'
    assert out['LDS'] == out['LDS_low']
    assert out['LDS_high'] > out['LDS_low']

def test_open_ended_count_is_unscored():
    out = olrs.build([entry(id='open-pin', version='≥13 pins', features=['Spool'])])[0]
    assert out['status'] == 'UNSCORED'

def test_bounded_mastered_range_scores_both_ends():
    out = olrs.build([entry(id='range-m', version='8 sliders, 1-3 mastered', lockingMechanisms=['Slider'], features=['False gates'])])[0]
    assert out['status'] == 'SCORED_RANGE'
    assert out['provisional'] == 'no'

def test_multi_mechanism_without_per_row_counts_is_unscored():
    out = olrs.generic(entry(version='6 pin 4 slider', lockingMechanisms=['Pin-tumbler', 'Slider']))
    assert out['status'] == 'UNSCORED'
    assert 'per-row' in out['missing']

def test_gin_without_countermilling_is_unscored():
    out = olrs.generic(entry(version='6 pin', features=['Gin spool drivers']))
    assert out['status'] == 'UNSCORED'
    assert 'countermilling' in out['missing']

def test_unranked_shape_is_unscored():
    out = olrs.generic(entry(version='6 pin', features=['Torpedo']))
    assert out['status'] == 'UNSCORED'
    assert 'rank table' in out['missing']

def test_one_type_row_matches_the_weighted_formula():
    for n in range(1, 9):
        for kind, s in olrs.POS.items():
            for rank, f in olrs.F.items():
                assert olrs.prow(n, kind, rank) == olrs.prow_f(n, s, f)

def test_existing_scored_rows_keep_their_lds():
    entries = json.load(open(olrs.os.path.join(olrs.ROOT, 'data', 'lpu_snapshot.json'), encoding='utf-8'))
    br = [e for e in entries if e['belt'].startswith('Black') or e['belt'] == 'Red']
    ot = [e for e in entries if e['belt'] not in ('Black 1','Black 2','Black 3','Black 4','Black 5','Red','Unranked')]
    rows = olrs.append_product_splits(olrs.build(br)) + olrs.append_product_splits(olrs.build(ot))
    for row in rows:
        if not str(row['status']).startswith('SCORED') or row.get('_mixed'):
            continue
        bits, lds = olrs._score_rows([(n, olrs.POS[k], r) for n, k, r in row['_rows']], row['_blk'])
        assert row['LDS'] == lds
        assert row['bits'] == bits

def test_mushroom_is_rank_3():
    out = olrs.generic(entry(version='6 pin', features=['Mushroom']))
    assert out['status'] == 'SCORED'
    assert out['_rows'] == [(6, 'pin', 3)]

def test_mushroom_with_standard_stays_mixed():
    out = olrs.generic(entry(version='6 pin', notes='standard and mushroom drivers'))
    assert out['status'] == 'UNSCORED'
    assert 'mixed pin row' in out['missing']

def test_sprung_slider_false_gate_is_provisional():
    out = olrs.build([entry(
        id='sprung-test', version='12 sliders, 0 mastered', lockingMechanisms=['Slider'],
        features=['False gates', 'Sprung sliders', 'Active sidebar'],
    )])[0]
    assert out['status'] == 'SCORED'
    assert out['provisional'] == 'yes'
    assert out['_rows'] == [(12, 'slider', 6)]
