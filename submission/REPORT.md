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

### 7.1. Báo cáo cá nhân — Thành Bảo

#### Phạm vi thực hiện

- Hoàn thiện middleware để xóa context cũ, tiếp nhận hoặc sinh correlation ID và bind ID vào `structlog.contextvars`.
- Trả `x-request-id` và `x-response-time-ms` trong response để client có thể đối chiếu với log phía server.
- Enrich log API bằng `user_id_hash`, `session_id`, `feature`, `model` và `env`; không ghi `user_id` nguyên văn.
- Đăng ký PII processor trước bước render/ghi JSON và hỗ trợ scrub dữ liệu lồng trong dict, list hoặc tuple.
- Bổ sung test cho propagation, ID tự sinh, enrichment và nested PII redaction.

#### Bằng chứng đóng góp

- Commit triển khai và kiểm thử: `981dfdd`.
- Commit báo cáo/evidence: `f414c49`.
- Evidence runtime: `submission/evidence/member-a-cp1.txt`.
- Kết quả: 25 tests pass; `validate_logs.py` đạt 100/100; không phát hiện PII leak.

#### Quyết định kỹ thuật

Correlation ID được tạo ở middleware vì đây là điểm vào chung của mọi request. Context cũ được xóa trước khi bind ID mới để request đồng thời hoặc request kế tiếp không nhận nhầm metadata. Metadata nghiệp vụ chỉ được bind sau khi body `/chat` đã được parse, còn `user_id` được chuyển thành hash trước khi ghi log.

PII processor chạy trước `JSONRenderer` và `JsonlFileProcessor`. Nếu redaction diễn ra sau bước này, dữ liệu nhạy cảm đã có thể xuất hiện trong chuỗi JSON hoặc được ghi xuống file. Processor xử lý đệ quy để PII trong error detail hoặc cấu trúc payload lồng nhau không bị bỏ sót.

#### Câu hỏi tự kiểm tra

1. **Correlation ID khác trace ID thế nào?** Correlation ID là mã ứng dụng dùng để nối response và các log của cùng request. Trace ID thuộc hệ thống distributed tracing, dùng để nối trace và các span qua nhiều thành phần. Có thể lưu cả hai để đi từ log sang trace, nhưng chúng không mặc nhiên là cùng một ID.
2. **PII cần scrub trước hay sau khi render JSON?** Phải scrub trước khi render và trước khi ghi file. Scrub sau render làm tăng nguy cơ bỏ sót escape/nested data và dữ liệu thô có thể đã đi vào log sink.
3. **Vì sao cần xóa contextvars đầu request?** Worker có thể xử lý nhiều request trong cùng execution context. Không xóa context có thể khiến correlation ID hoặc metadata của request trước bị gắn vào request sau.
4. **Vì sao `validate_logs.py` đạt 100 chưa đồng nghĩa bài đạt 100?** Validator chỉ kiểm tra schema, correlation ID, enrichment và PII. Rubric còn chấm tracing, prompt versioning, dashboard, SLO/alerts, điều tra incident, demo và mức độ hiểu của từng thành viên.
