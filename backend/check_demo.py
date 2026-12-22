"""Smoke test the running research workspace using the local demo account."""
import os
from pathlib import Path

import httpx


def main():
    runtime = Path(os.environ["LOCALAPPDATA"]) / "ResistMapDemo/ResistMap/postgresql18/runtime"
    base = "http://127.0.0.1:8000"
    with httpx.Client(base_url=base, trust_env=False, timeout=75, headers={"Origin": base}) as api:
        for path in ["/", "/api/v1/health/live", "/api/v1/health/ready"]:
            r = api.get(path).raise_for_status()
            if path == "/":
                assert 'id="root"' in r.text
            else:
                assert r.json()["status"] == "ok"
            print("OK", path)
        assert api.get("/api/v1/models").status_code == 401
        login = api.post("/api/v1/auth/login", json={
            "username": "demo-researcher",
            "password": (runtime / "demo-password.txt").read_text(encoding="ascii").strip(),
        }).raise_for_status().json()
        csrf = {"X-CSRF-Token": login["csrf_token"]}
        try:
            assert api.get("/api/v1/auth/me").raise_for_status().json()["user"] == login["user"]
            purpose = {"purpose": "engineering_demo"}
            releases = api.get("/api/v1/releases", params=purpose).raise_for_status().json()["items"]
            sizes = {"ast-v1": 12, "genome-v1": 4, "crosswalk-v1": 4}
            assert {r["snapshot_key"] for r in releases} == set(sizes)
            for release in releases:
                params = {**purpose, "release_id": release["id"]}
                records = api.get("/api/v1/records", params=params).raise_for_status().json()["items"]
                stats = api.get("/api/v1/analytics/overview", params=params).raise_for_status().json()
                assert len(records) == sizes[release["snapshot_key"]] == stats["source_row_count"]
                print("OK", release["snapshot_key"], len(records), "records")
            api.get("/api/v1/cases").raise_for_status()
            assert api.get("/api/v1/capabilities").raise_for_status().json()["ml"] == "available"
            models = api.get("/api/v1/models").raise_for_status().json()["items"]
            assert models and models[0]["status"] == "available"
            report = api.get("/api/v1/lab/model-evaluation").raise_for_status().json()
            assert report["sample_count"] > 0 and report["confusion_matrix"]
            for scenario in ("all_S", "all_R", "mixed"):
                result = api.post("/api/v1/lab/synthetic-predictions", headers=csrf,
                                  json={"scenario": scenario}).raise_for_status().json()
                assert result["synthetic_only"] and result["scenario"] == scenario
                assert abs(sum(result["scores"].values()) - 1) < 1e-6
                assert result["predicted_class"] == max(result["scores"], key=result["scores"].get)
                print("OK synthetic inference", scenario)
            # The researcher path used by AI Research Lab -> New Prediction.
            model = models[0]
            case = api.post("/api/v1/cases", headers=csrf, json={
                "title": "CHECK.cmd prediction test", "question": "Automated AI Lab check",
                "purpose": "engineering_demo"}).raise_for_status()
            case_id, etag = case.json()["id"], case.headers["etag"]
            features = {column: "R" for column in model["feature_columns"][:3]}
            made = api.post(f"/api/v1/cases/{case_id}/predictions", json={
                "model_version_id": model["id"], "input_origin": "user_asserted", "features": features,
            }, headers={**csrf, "If-Match": etag}).raise_for_status()
            prediction = made.json()
            assert prediction["predicted_class"] in ("S", "I", "R")
            assert abs(sum(prediction["scores"].values()) - 1) < 1e-4
            saved = api.get(f"/api/v1/cases/{case_id}/predictions").raise_for_status().json()["items"]
            assert [p["id"] for p in saved] == [prediction["id"]]
            api.patch(f"/api/v1/cases/{case_id}", json={"status": "archived"},
                      headers={**csrf, "If-Match": made.headers["etag"]}).raise_for_status()
            print("OK case prediction saved", prediction["predicted_class"])
        finally:
            api.post("/api/v1/auth/logout", headers=csrf).raise_for_status()
        assert api.get("/api/v1/auth/me").status_code == 401
    print("PASS - frontend, database, login, model, case prediction, evaluation and logout")


if __name__ == "__main__":
    main()
