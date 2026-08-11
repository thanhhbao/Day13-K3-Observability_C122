# Prompt versioning cơ bản

Mục tiêu của phần này là biết một request đã dùng prompt nào và có thể rollback an toàn. Đây không phải bài tối ưu prompt hoặc A/B testing.

## Prompt contract

Contract tái lập được nằm tại [`config/prompts.yaml`](../config/prompts.yaml). Tạo text prompt tên `day13-chat` trên Langfuse và luôn giữ ba biến `feature`, `docs`, `message`.

Version 1 dùng labels `baseline` và `production`:

```text
Feature={{feature}}
Docs={{docs}}
Question={{message}}
```

Version 2 dùng label `candidate`:

```text
Answer concisely in at most three bullet points using only the supplied docs.
Feature={{feature}}
Docs={{docs}}
Question={{message}}
```

App lấy prompt theo hai biến môi trường:

```dotenv
LANGFUSE_PROMPT_NAME=day13-chat
LANGFUSE_PROMPT_LABEL=production
```

Nếu Langfuse không khả dụng, app dùng template local và trace metadata ghi `prompt_source=local` hoặc `local-fallback` thay vì giả vờ đã lấy được prompt managed.

## Tạo project và prompt

1. Trên Langfuse, tạo project cho nhóm hoặc mở project do Lab Coach cấp.
2. Lấy public/secret key và điền vào `.env`; không chụp hoặc commit key.
3. Kiểm tra kế hoạch tạo prompt mà chưa ghi dữ liệu:

```powershell
python -m app.langfuse_setup
```

4. Chỉ chạy một lần sau khi xác nhận đang trỏ đúng project:

```powershell
python -m app.langfuse_setup --apply
```

Lệnh tạo hai version liên tiếp. Không chạy lại `--apply` tùy tiện vì mỗi lần tạo sẽ sinh version mới. Nếu project đã có prompt, tạo/đổi label trực tiếp trên UI thay vì chạy automation.

## Việc cần làm

1. Tạo version 1, gắn labels `baseline` và `production`.
2. Tạo version 2 với một thay đổi nhỏ về format hoặc độ dài câu trả lời, gắn label `candidate`.
3. Chạy cùng một input với `LANGFUSE_PROMPT_LABEL=baseline` và `candidate`.
4. Mở hai trace, kiểm tra `prompt_name`, `prompt_label`, `prompt_version` và prompt link.
5. Chuyển label `production` sang version 2, chạy lại một request.
6. Rollback `production` về version 1 và lưu ảnh evidence.

Sau mỗi lần đổi label, khởi động lại API hoặc chờ hơn 60 giây để prompt cache hết hạn. Trace hợp lệ phải có `prompt_source=langfuse`, không phải `local-fallback`.

Không chấm prompt nào “hay hơn”. Điểm nằm ở khả năng truy xuất version, đổi label và rollback có bằng chứng.

## Evidence

- Một ảnh danh sách hai prompt version.
- Hai trace ID chứng minh hai version/label khác nhau.
- Một ảnh trước/sau khi đổi label hoặc rollback `production`.
- Ghi các ID và đường dẫn ảnh vào `submission/REPORT.md`.
