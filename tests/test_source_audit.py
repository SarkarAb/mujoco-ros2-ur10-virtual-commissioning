import importlib.util
from pathlib import Path


def _get_auditor():
    path = Path(__file__).resolve().parents[1] / "scripts" / "audit_local_sources.py"
    spec = importlib.util.spec_from_file_location("audit_local_sources", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_audit_uses_ast_without_importing_uploaded_code(tmp_path):
    p = tmp_path / "sample.py"
    p.write_text("SCREW_TIME = 0.90\nROBOT_WORLD_BASE_Z=0.99\n"
                 "SCREW_POINTS_LOCAL = [[0, 0]] * 18\n"
                 "raise RuntimeError('must never execute')\n")
    report = _get_auditor().audit_python_source(p)
    assert report["screw_time_s"] == 0.9
    assert report["robot_base_z_m"] == 0.99
    assert report["matches_final_thesis_source_settings"] is False


def test_audit_literally_counts_points(tmp_path):
    p=tmp_path / "sample.py"
    p.write_text("SCREW_TIME=0.9\nROBOT_WORLD_BASE_Z=0.99\nSCREW_POINTS_LOCAL="
                 + repr([[i,0] for i in range(18)]))
    assert _get_auditor().audit_python_source(p)["matches_final_thesis_source_settings"]
