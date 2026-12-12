from lab.canary import StickyRouter


def test_ramp_up_only_changes_assignments_for_new_sessions():
    router = StickyRouter()
    router.set_percent(5)
    assert router.assign("ticket-21") == "canary"  # bucket 3
    assert router.assign("ticket-0") == "stable"  # bucket 17
    assert router.assign("ticket-9") == "stable"  # bucket 43

    router.set_percent(25)
    assert router.assign("ticket-0") == "stable"
    assert router.assign("ticket-1") == "canary"  # new session, bucket 19

    router.set_percent(50)
    assert router.assign("ticket-21") == "canary"
    assert router.assign("ticket-9") == "stable"
    assert router.assign("ticket-24") == "canary"  # new session, bucket 27


def test_abort_drains_existing_canaries_and_routes_new_sessions_to_stable():
    router = StickyRouter()
    router.set_percent(100)
    assert router.assign("z-session") == "canary"
    assert router.assign("a-session") == "canary"

    assert router.abort() == ["a-session", "z-session"]
    assert router.aborted
    assert router.canary_percent == 0
    assert router.assign("new-session") == "stable"
    assert router.assign("a-session") == "canary"

    router.end_session("a-session")
    router.set_percent(100)
    assert router.assign("a-session") == "stable"
    assert router.assign("later-session") == "stable"
    assert router.abort() == ["z-session"]
