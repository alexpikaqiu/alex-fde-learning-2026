"""冒烟测试：验证 / 和 /healthz 端点是否符合预期"""
import httpx

BASE = "http://127.0.0.1:8000"

def test_root():
    r = httpx.get(f"{BASE}/", timeout=5.0)
    r.raise_for_status()
    data = r.json()
    assert data["status"] == "ok", f"根路径 status 字段异常: {data}"
    assert "FastAPI" in data["message"], "根路径 message 没提到 FastAPI"
    print(f"[OK] /  -> {data}")

def test_healthz():
    r = httpx.get(f"{BASE}/healthz", timeout=5.0)
    r.raise_for_status()
    data = r.json()
    assert data["status"] == "healthy", f"健康检查异常: {data}"
    print(f"[OK] /healthz -> {data}")

if __name__ == "__main__":
    try:
        test_root()
        test_healthz()
        print("\n[SUCCESS] 所有冒烟测试通过")
    except Exception as e:
        print(f"\n[FAIL] {type(e).__name__}: {e}")
        raise SystemExit(1)
