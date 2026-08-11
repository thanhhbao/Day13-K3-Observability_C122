# Hướng dẫn bonus

Rubric cho tối đa 10 điểm bonus nhưng tổng điểm vẫn không vượt 100. Chỉ khai báo bonus có số liệu hoặc evidence kiểm chứng được.

## Khuyến nghị: automation tạo prompt

Repo có `python -m app.langfuse_setup` để kiểm tra contract và `--apply` để tạo prompt v1/v2. Evidence nên gồm:

- output dry-run;
- output tạo hai version, không lộ key;
- ảnh hai version trên Langfuse;
- commit chứa `app/langfuse_setup.py` và `config/prompts.yaml`;
- giải thích automation giảm thao tác sai label/template như thế nào.

Đây là “automation hữu ích”; không tự khẳng định được 10 điểm vì mức bonus do người chấm quyết định.

## Tùy chọn: cost optimization before/after

1. Chọn cùng 10 input, concurrency và prompt version.
2. Baseline: chạy load test, lưu tổng `tokens_out`, `cost_usd`, `quality_score`.
3. Thực hiện đúng một thay đổi, ví dụ giới hạn độ dài output hoặc rút gọn context.
4. Chạy lại cùng input và điều kiện.
5. Báo cáo:

```text
cost_reduction_pct = (before_cost - after_cost) / before_cost * 100
quality_delta = after_quality - before_quality
```

Chỉ kết luận tối ưu nếu cost/token giảm và quality không giảm đáng kể. Fake LLM có token ngẫu nhiên, vì vậy nên chạy nhiều vòng hoặc cố định seed trước khi so sánh; không dùng một request để tuyên bố cải thiện.

## Tùy chọn: audit log riêng

Có thể ghi các thao tác quản trị như enable/disable incident, đổi prompt label và rollback vào `data/audit.jsonl`. Mỗi record nên có `ts`, `actor_hash`, `action`, `target`, `correlation_id`, `result`; phải scrub PII và không chứa key. Cần nộp source, một đoạn audit đã redact và giải thích khác biệt giữa application log và audit log.
