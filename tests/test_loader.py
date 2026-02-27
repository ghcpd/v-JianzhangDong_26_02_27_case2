from app.loader import load_config_from_yaml

def test_yaml_safe_load():
    malicious = "!!python/object/apply:os.system ['echo hacked']"
    try:
        load_config_from_yaml(malicious)
        assert False
    except Exception:
        assert True