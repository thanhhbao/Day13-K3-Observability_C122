# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm:
- Repository URL:
- Commit SHA cuối:
- Thành viên và vai trò:

## 2. Kết quả kỹ thuật

- Điểm `validate_logs.py`:
- Tổng số traces:
- Số PII leak còn lại:
- Link/đường dẫn dashboard:

## 3. Logging và tracing

- Evidence correlation ID:
- Evidence PII redaction:
- Evidence trace waterfall:
- Giải thích một span đáng chú ý:

## 4. Prompt versioning

- Prompt name: `day13-chat`
- Version/label baseline: `<version-id>` / `baseline`, `production`
- Version/label candidate: `<version-id>` / `candidate`
- Trace ID của mỗi version: `<baseline-trace-id>`, `<candidate-trace-id>`
- Bằng chứng đổi label hoặc rollback: `submission/evidence/cp2/<file-rollback>.png`

## 5. Dashboard, SLO và alerts

- Kết quả `validate_dashboard.py`:
- Evidence dashboard:
- SLO đã chọn và lý do: P95 <= 3000 ms, error rate <= 2%, daily cost <= 2.5 USD và quality trung bình >= 0.75; xem `config/slo.yaml`.
- Alert rules và runbook: `config/alert_rules.yaml`, `docs/alerts.md`.

## 6. Điều tra challenge

- Challenge ID:
- Triệu chứng từ metrics:
- Trace ID liên quan:
- Log line/correlation ID liên quan:
- Root cause:
- Fix action:
- Preventive measure:

## 7. Đóng góp cá nhân

Với mỗi thành viên, ghi rõ nhiệm vụ và link commit/PR tương ứng.

| Thành viên | Phần việc | Commit/PR | Điều đã học |
|---|---|---|---|
| | | | |

## 8. Bonus

- Hạng mục: automation tạo prompt v1/v2 có dry-run và explicit `--apply`.
- Source: `app/langfuse_setup.py`, `config/prompts.yaml`.
- Evidence: `submission/evidence/bonus/<file-evidence>`.
- Kết quả/giá trị mang lại: `<điền sau khi chạy thật; không tự ước lượng điểm>`.
