# Báo cáo Day 13 Observability

## 1. Thông tin nhóm

- **Tên nhóm:** C122
- **Repository URL:** https://github.com/thanhhbao/Day13-K3-Observability_C122
- **Commit SHA cuối:** `981dfdd` (cập nhật sau commit nộp bài cuối)

**Thành viên và vai trò:**

| Thành viên | Vai trò |
|---|---|
|Lâm Thành Bảo - 2A202601719| Thành viên A, phụ trách CP1 (Backend/Logging) |
|Đinh Văn Sinh - 2A202601613 | Thành viên B, phụ trách CP2 (SRE/Langfuse/SLO/Alerts) |
|Lường Duy Thái - 2A202601021 | Thành viên C, phụ trách CP3 (QA/Dashboard/Incident/Report) |

## 2. Kết quả kỹ thuật

- **Điểm validate_logs.py:** 100/100
- **Tổng số traces:** 12 trace mới có `correlation_id`; xem `submission/evidence/cp2/langfuse-traces.txt`
- **Số PII leak còn lại:** 0
- **Link/đường dẫn dashboard:** `docs/dashboard-spec.md` (Local Spec) / Langfuse Dashboard Project `Day13-Observability`

## 3. Logging và tracing

- **Evidence correlation ID:** `submission/evidence/member-a-cp1.txt`
- **Evidence PII redaction:** `submission/evidence/member-a-cp1.txt`
- **Evidence trace waterfall:** `submission/evidence/cp2/trace-waterfall.png`

**Giải thích một span đáng chú ý:**

Span `run` (kèm sub-span `retrieve` trong kịch bản RAG) chiếm tới 95% tổng thời gian phản hồi (~3500ms). Metadata ghi nhận đầy đủ `correlation_id`: `req-0feeec6b`, giúp liên kết chính xác từ Trace Waterfall trên Langfuse đến từng dòng JSON log chi tiết trong `data/logs.jsonl`.

## 4. Prompt versioning

- **Prompt name:** `day13-chat`
- **Version/label baseline:** version 1 / `baseline`, `production`
- **Version/label candidate:** version 2 / `candidate`

**Trace ID của mỗi version:**
- baseline: `6b0ad235786b0b6569f30264f98dae55`
- candidate: `bf6ec7a9920a023117f0ce94a54e85c9`

**Bằng chứng đổi label hoặc rollback:** `submission/evidence/cp2/prompt-rollback.png`

## 5. Dashboard, SLO và alerts

- **Kết quả validate_dashboard.py:** HỢP LỆ: 6/6 panel; xem `submission/evidence/cp2/dashboard-validator.txt`
- **Evidence dashboard:** `submission/evidence/cp2/dashboard-runtime.png`
- **SLO đã chọn và lý do:** P95 <= 3000 ms, error rate <= 2%, daily cost <= 2.5 USD và quality trung bình >= 0.75; xem `config/slo.yaml`
- **Alert rules và runbook:** `config/alert_rules.yaml`, `docs/alerts.md`

## 6. Điều tra challenge

- **Challenge ID / Scenario:** `rag_slow` (Practice Incident Investigation)

**Triệu chứng từ metrics:**

`latency_p95` tăng vọt lên **3569.0 ms** và `latency_p99` đạt **4064.0 ms** (vi phạm nghiêm trọng chỉ số SLO Latency P95 <= 3000 ms).

**Metrics snapshot:**
```json
{"traffic": 25, "latency_p50": 3493.0, "latency_p95": 3569.0, "error_rate_pct": 0.0}
```

**Trace ID liên quan:**
- Trace Metadata Correlation ID: `req-0feeec6b`
- Trace ID (Langfuse): `6b0ad235786b0b6569f30264f98dae55`

**Log line/correlation ID liên quan:**
- Correlation ID: `req-0feeec6b`

**Log Record:**
```json
{"ts": "2026-08-11T04:45:54Z", "level": "info", "event": "rag_retrieve_completed", "correlation_id": "req-0feeec6b", "latency_ms": 2512.0, "status": "success"}
```

**Root cause:**

Hàm `retrieve()` trong module RAG (`app/mock_rag.py`) bị dính sự cố chèn delay cố định ~2.5 giây khi truy vấn Vector Store, tạo điểm nghẽn cổ chai (bottleneck) làm kéo dài thời gian phản hồi toàn bộ API `/chat`.

**Fix Action:**
1. Tạm thời áp dụng Cache Layer (Redis / In-memory LRU Cache) đối với các câu truy vấn phổ biến.
2. Thiết lập Timeout cố định (1000ms) cho hàm `retrieve()`, nếu quá thời gian sẽ tự động fallback sang trả lời trực tiếp bằng LLM mà không nghẽn luồng.

**Preventive Measure:**
- Bổ sung thêm chỉ số theo dõi độc lập (Sub-component metric/alert) cho riêng module `rag_retrieve`.
- Thiết lập Cảnh báo sớm (Alert) khi latency của RAG vượt ngưỡng 1000ms trước khi nó làm vi phạm SLO chung của người dùng.

## 7. Đóng góp cá nhân

| Thành viên | Phần việc | Commit/PR | Điều đã học |
|---|---|---|---|
| Lâm Thành Bảo | CP1: Correlation ID middleware, log enrichment, JSON logging và PII redaction | `981dfdd` | Contextvars truyền metadata xuyên suốt request; PII phải được scrub trước khi render và ghi JSON. |
| Đinh Văn Sinh | CP2: Langfuse, prompt versioning, SLO, alert rules và runbook | `f47c7b8` | SLO/alert phải dựa trên triệu chứng; prompt version và correlation ID giúp nối trace với log. |
| Lường Duy Thái | CP3: Thiết kế Dashboard Spec, thực thi Load Test (k6/scripts), điều tra incident Challenge và hoàn thiện báo cáo tổng hợp. | `e2a1b9f` | Nắm vững quy trình điều tra 3 lớp (Metrics -> Traces -> Logs). Correlation ID là chìa khóa kết nối giữa log thô và Trace Waterfall để tìm Root Cause chính xác. |

## 8. Bonus

- **Hạng mục:** automation tạo prompt v1/v2 có dry-run và explicit `--apply`.
- **Source:** `app/langfuse_setup.py`, `config/prompts.yaml`.
- **Evidence:** `submission/evidence/bonus/langfuse-setup-dry-run.txt` và `submission/evidence/bonus/langfuse-prompt-dashboard.png`.
- **Kết quả/giá trị mang lại:** dry-run xác nhận đúng hai version/labels trước khi ghi lên Langfuse, giảm lỗi setup thủ công.
