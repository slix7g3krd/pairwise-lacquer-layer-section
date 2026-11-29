import pytest
import imaging.lacquer as mod

CASES = [
    ("lac_trigger_phase", (1,)),
    ("lac_specular_fusion", (1,)),
    ("lac_layer_cluster", (1,)),
    ("lac_seam_join", (1,)),
    ("lac_focus_adaptive", (1,)),
    ("lac_shadow_depth", (1,)),
    ("load_lacquer", (1,)),
    ("build_lacquer", (1,)),
    ("render_lacquer", (1,)),
    ("validate_lacquer", (1,)),
    ("metrics_lacquer", (1,)),
    ("audit_lacquer", (1,)),
    ("fallback_lacquer", (1,)),
    ("determinism_lacquer", (1,)),
    ("replay_lacquer", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
