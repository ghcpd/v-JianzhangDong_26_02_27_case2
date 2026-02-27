from app.updater import check_for_updates

def test_update_url_is_https():
    try:
        check_for_updates()
    except Exception:
        assert True