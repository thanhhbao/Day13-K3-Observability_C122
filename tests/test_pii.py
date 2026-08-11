from app.pii import scrub_text
from app.logging_config import scrub_event


def test_scrub_email() -> None:
    out = scrub_text("Email me at student@vinuni.edu.vn")
    assert "student@" not in out
    assert "REDACTED_EMAIL" in out


def test_scrub_common_vietnamese_phone_formats() -> None:
    phone_numbers = (
        "0901234567",
        "090 123 4567",
        "090.123.4567",
        "090-123-4567",
        "+84 90 123 4567",
    )

    for phone_number in phone_numbers:
        out = scrub_text(f"Contact: {phone_number}")
        assert phone_number not in out
        assert "REDACTED_PHONE_VN" in out


<<<<<<< HEAD
def test_scrub_passport_and_address() -> None:
    out = scrub_text("Passport B1234567; Địa chỉ: 123 Nguyễn Trãi, Hà Nội")

    assert "B1234567" not in out
    assert "123 Nguyễn Trãi" not in out
    assert "REDACTED_PASSPORT" in out
    assert "REDACTED_ADDRESS" in out
=======
def test_log_processor_scrubs_nested_values() -> None:
    event = {
        "event": "request_failed",
        "payload": {
            "detail": "Contact student@vinuni.edu.vn",
            "items": ["Call 090 123 4567"],
        },
    }

    scrubbed = scrub_event(None, "error", event)

    assert "student@vinuni.edu.vn" not in str(scrubbed)
    assert "090 123 4567" not in str(scrubbed)
    assert scrubbed["payload"]["detail"] == "Contact [REDACTED_EMAIL]"
    assert scrubbed["payload"]["items"] == ["Call [REDACTED_PHONE_VN]"]
>>>>>>> abc0a7cad16451036fd37f51ced9a2b35a93f6a8
