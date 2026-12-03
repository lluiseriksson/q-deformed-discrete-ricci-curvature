from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import verify_q_deformed_ricci as vq  # noqa: E402


def test_zero_float_verification_suite() -> None:
    vq.main()
    cert = json.loads((ROOT / "data" / "verification_certificate.json").read_text(encoding="utf-8"))
    assert cert["ast_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_audit"]["violations"] == 0
    assert cert["explicit_finite_graphs"]["Bil_2_2_2"]["K_BE"] == "4"
    assert cert["explicit_finite_graphs"]["DualPolar_C2_2"]["K_BE"] == "5/2"
    assert cert["explicit_finite_graphs"]["Her_4_2"]["unique_2S_eigs"] == ["2"]
    assert cert["explicit_finite_graphs"]["Grassmann_J2_4_2"]["K_BE"] == "13/2"
    assert cert["explicit_finite_graphs"]["Alt_2_4"]["K_BE"] == "11"
    assert cert["symbolic_erbar_maas_bochner"]["Bil_2_2_2_symbolic_split"]["exact_zero_symbolic_diff"] is True
    assert cert["lichnerowicz_chasm"]["b_eq_1_sharpness_verified"] is True
