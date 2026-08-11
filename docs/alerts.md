# Alert Runbook

Mỗi alert phải dựa trên triệu chứng người dùng hoặc SLO, không dựa trực tiếp vào tên implementation nội bộ.

## High latency P95

- Tên: `HighLatencyP95`
- Severity: warning
- SLI/SLO: P95 latency <= 3000 ms.
- Điều kiện: P95 của `response_sent.latency_ms` > 3000 ms trong 5 phút.
- Ảnh hưởng: người dùng chờ lâu hoặc request bị timeout.
- Kiểm tra: xác định feature và thời gian trên dashboard; mở trace chậm để so sánh retrieval/LLM span; tìm log bằng session hoặc correlation ID.
- Mitigation: giảm concurrency, bật fallback retrieval hoặc rollback thay đổi gần nhất. Với practice, tắt `rag_slow` sau khi lưu evidence.
- Xác nhận phục hồi: P95 <= 3000 ms liên tục 10 phút.
- Owner: Văn Sinh - SRE & Alerts Engineer.

## High error rate

- Tên: `HighErrorRate`
- Severity: critical
- SLI/SLO: error rate <= 2%.
- Điều kiện: `request_failed / request_received * 100` > 2% trong 5 phút.
- Ảnh hưởng: người dùng không nhận được câu trả lời.
- Kiểm tra: xem error breakdown; mở trace lỗi để tìm span đầu tiên thất bại; đối chiếu log `request_failed` và `error_type`.
- Mitigation: bật fallback/circuit breaker, cô lập dependency lỗi hoặc rollback thay đổi gần nhất.
- Xác nhận phục hồi: error rate <= 2% liên tục 10 phút và request thử thành công.
- Owner: Văn Sinh - SRE & Alerts Engineer.

## Daily cost budget exceeded

- Tên: `DailyCostBudgetExceeded`
- Severity: warning
- SLI/SLO: tổng cost rolling 24 giờ <= 2.5 USD.
- Điều kiện: tổng `response_sent.cost_usd` trong 24 giờ > 2.5 USD trong 10 phút.
- Ảnh hưởng: vượt ngân sách dù dịch vụ có thể vẫn hoạt động bình thường.
- Kiểm tra: xem cost/tokens panel; lọc trace có cost hoặc token cao; đối chiếu prompt version, feature và log cùng request.
- Mitigation: giới hạn output token, giảm request bất thường hoặc rollback prompt làm tăng token.
- Xác nhận phục hồi: tốc độ tăng cost trở lại baseline và nguyên nhân đã được kiểm soát.
- Owner: Văn Sinh - SRE & Alerts Engineer.
