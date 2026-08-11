# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- Tên nhóm: C122
- Repository URL: https://github.com/thanhhbao/Day13-K3-Observability_C122
- Commit SHA cuối: cập nhật sau commit nộp bài cuối
- Thành viên và vai trò:
  - Thành Bảo — Thành viên A, phụ trách CP1 (Backend/Logging).
  - Văn Sinh — Thành viên B, phụ trách CP2 (SRE/Langfuse/SLO/Alerts).
  - Duy Thái — Thành viên C, phụ trách CP3 (QA/Dashboard/Incident/Report).

## 2. Kết quả kỹ thuật

- Điểm `validate_logs.py`: 100/100
- Tổng số traces: 12 trace mới có `correlation_id`; xem `submission/evidence/cp2/langfuse-traces.txt`
- Số PII leak còn lại: 0
- Link/đường dẫn dashboard: cần Thành viên C bổ sung

## 3. Logging và tracing

- Evidence correlation ID: `submission/evidence/member-a-cp1.txt`
- Evidence PII redaction: `submission/evidence/member-a-cp1.txt`
- Evidence trace waterfall: cần bổ sung tại `submission/evidence/cp2/trace-waterfall.png`
- Giải thích một span đáng chú ý: cần điền sau khi chọn trace evidence cuối

## 4. Prompt versioning

- Prompt name: `day13-chat`
- Version/label baseline: version 1 / `baseline`, `production`
- Version/label candidate: version 2 / `candidate`
- Trace ID của mỗi version: baseline `6b0ad235786b0b6569f30264f98dae55`; candidate `bf6ec7a9920a023117f0ce94a54e85c9`
- Bằng chứng đổi label hoặc rollback: cần bổ sung `submission/evidence/cp2/prompt-rollback.png`

## 5. Dashboard, SLO và alerts

- Kết quả `validate_dashboard.py`: `HỢP LỆ: 6/6 panel`; xem `submission/evidence/cp2/dashboard-validator.txt`
- Evidence dashboard: cần Thành viên C bổ sung `submission/evidence/cp2/dashboard-runtime.png`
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
| Thành Bảo | CP1: Correlation ID middleware, log enrichment, JSON logging và PII redaction | `981dfdd` | Contextvars truyền metadata xuyên suốt request; PII phải được scrub trước khi render và ghi JSON. |
| Văn Sinh | CP2: Langfuse, prompt versioning, SLO, alert rules và runbook | `f47c7b8` | SLO/alert phải dựa trên triệu chứng; prompt version và correlation ID giúp nối trace với log. |
| Duy Thái | CP3: Dashboard, load test, challenge và báo cáo | cần bổ sung | cần bổ sung sau CP3. |

## 8. Bonus

- Hạng mục: automation tạo prompt v1/v2 có dry-run và explicit `--apply`.
- Source: `app/langfuse_setup.py`, `config/prompts.yaml`.
- Evidence: `submission/evidence/bonus/langfuse-setup-dry-run.txt`; cần bổ sung ảnh prompt thật.
- Kết quả/giá trị mang lại: dry-run xác nhận đúng hai version/labels trước khi ghi lên Langfuse, giảm lỗi setup thủ công.
