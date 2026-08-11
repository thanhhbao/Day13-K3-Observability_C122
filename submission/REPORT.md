# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm:
- Repository URL:
- Commit SHA cuối:
- Thành viên và vai trò:
  - Thành Bảo — Thành viên A, phụ trách CP1 (Backend/Logging).
  - Văn Sinh — Thành viên B, phụ trách CP2 (SRE/Langfuse/SLO/Alerts).
  - Duy Thái — Thành viên C, phụ trách CP3 (QA/Dashboard/Incident/Report).

## 2. Kết quả kỹ thuật

- Điểm `validate_logs.py`: 100/100
- Tổng số traces:
- Số PII leak còn lại: 0
- Link/đường dẫn dashboard:

## 3. Logging và tracing

- Evidence correlation ID: `submission/evidence/member-a-cp1.txt`
- Evidence PII redaction: `submission/evidence/member-a-cp1.txt`
- Evidence trace waterfall:
- Giải thích một span đáng chú ý:

## 4. Prompt versioning

- Prompt name:
- Version/label baseline:
- Version/label candidate:
- Trace ID của mỗi version:
- Bằng chứng đổi label hoặc rollback:

## 5. Dashboard, SLO và alerts

- Kết quả `validate_dashboard.py`:
- Evidence dashboard:
- SLO đã chọn và lý do:
- Alert rules và runbook:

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
| Thành Bảo | CP1: Correlation ID middleware, log enrichment, JSON logging và PII redaction | `981dfdd` | Contextvars giúp truyền metadata xuyên suốt request; PII phải được scrub trước khi render và ghi JSON. |
| Văn Sinh | CP2 | | |
| Duy Thái | CP3 | | |
