import json
from pathlib import Path
from ur10_transfer.task import export_demo_task, validate_demo_targets


def test_demo_contains_18_screws():
    config=json.loads(Path('examples/illustrative_geometry.json').read_text())
    data=export_demo_task(config)
    validate_demo_targets(data)
    assert len(data['screws'])==18
    assert len(data['screws'][0]['poses'])==3
    assert data['process_order'][1]['stage']=='tool_change_after_screw_9'
