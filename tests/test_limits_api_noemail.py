from app.limits_api import LimitsResponse, Credential


def test_credential_without_email_parses():
    data = {
        "credentials": [
            {
                "plan": "claude_max",
                "limits": {
                    "five_hour": None,
                    "seven_day": {"utilization_pct": 75, "remaining_pct": 25,
                                  "resets_at": "2026-12-03T01:00:00.306584Z"},
                },
                "quota": {"exceeded": False, "next_recover_at": None},
            }
        ]
    }
    resp = LimitsResponse.model_validate(data)
    assert resp.credentials[0].email == ""
    assert resp.credentials[0].limits.seven_day.utilization_pct == 75
    assert isinstance(resp.credentials[0], Credential)
