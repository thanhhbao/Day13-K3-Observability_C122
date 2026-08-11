# Evidence index

Chỉ đặt evidence thật, không chứa API key, secret hoặc PII. Dẫn mọi file bằng đường dẫn tương đối trong `submission/REPORT.md`.

## CP1

- `member-a-cp1.txt` là evidence tổng hợp hiện có.
- `cp1/validate-logs.txt` đã tạo từ lần kiểm tra cuối.
- `cp1/correlation-log.jsonl` chứa request/response cùng correlation ID và metadata.
- `cp1/pii-redacted-log.jsonl` chứa email, phone và credit card đã redact.
- `cp1/correlation-id.png`
- `cp1/pii-redacted.png`

## CP2

- `cp2/langfuse-traces.txt` đã có 12 trace ID thật; vẫn cần ảnh danh sách trace trên UI.
- `cp2/trace-waterfall.png`
- `cp2/prompt-versions.png`
- `cp2/prompt-baseline-trace.png`
- `cp2/prompt-candidate-trace.png`
- `cp2/prompt-rollback.png`
- `cp2/dashboard-validator.txt` đã tạo từ validator cuối.
- `cp2/alert-rules-runbook.txt` đối chiếu ba alert với SLO/runbook.
- `cp2/dashboard-runtime.png`

## CP3

- `cp3/challenge-metrics.json` và `cp3/challenge-metric.png`
- `cp3/challenge-trace.png`
- `cp3/challenge-traces.txt`
- `cp3/challenge-log.jsonl` và ảnh log tương ứng.

## Bonus

- `bonus/langfuse-setup-dry-run.txt`
- `bonus/langfuse-created-prompts.png`
- `bonus/cost-before-after.md` nếu thực hiện cost optimization.

Ảnh dashboard phải thấy tên panel, time range, đơn vị và threshold. Ảnh trace phải thấy trace ID và metadata liên quan.
