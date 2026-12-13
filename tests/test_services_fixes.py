import io

from PIL import Image

from backend.services import case_audit_service
from backend.services.encryption_service import EncryptionService
from backend.services.privacy_filter import filter_search_result, redact_client_names
from backend.services.skew_detector import estimate_skew


def test_encryption_round_trip():
    service = EncryptionService(master_key="test-master-key-for-unit-tests")
    plaintext = b"Confidential legal agreement content"

    encrypted = service.encrypt_data(plaintext)
    decrypted = service.decrypt_data(encrypted)

    assert encrypted != plaintext.decode()
    assert decrypted == plaintext


def test_skew_detector_handles_uniform_image():
    img = Image.new("L", (100, 100), color=255)
    # Draw a straight horizontal line (> 50 dark pixels) to exercise covariance math
    for x in range(10, 90):
        img.putpixel((x, 50), 0)
    buf = io.BytesIO()
    img.save(buf, format="PNG")

    result = estimate_skew(buf.getvalue())

    assert result["skew_angle"] == 0.0
    assert result["skew_detected"] is False


def test_privacy_filter_redacts_client_and_party_names():
    redacted = redact_client_names("Client: John Doe and Party: Jane Smith")
    assert "John Doe" not in redacted
    assert "Jane Smith" not in redacted
    assert "[CLIENT_NAME]" in redacted

    filtered = filter_search_result(
        "Client: Alice Kumar phone 555-123-4567 email alice@example.com"
    )
    assert "Alice Kumar" not in filtered
    assert "555-123-4567" not in filtered
    assert "alice@example.com" not in filtered


def test_case_audit_get_time_in_status(tmp_path):
    db_path = str(tmp_path / "audit.db")
    case_audit_service.init_case_audit_tables(db_path)

    assert case_audit_service.record_status_change(
        db_path,
        case_id="case-1",
        new_status="reviewed",
        previous_status="pending_review",
    )
    assert case_audit_service.record_status_change(
        db_path,
        case_id="case-1",
        new_status="approved",
        previous_status="reviewed",
    )

    duration = case_audit_service.get_time_in_status(db_path, "case-1", "reviewed")
    assert duration is not None
    assert duration["duration_days"] >= 0
