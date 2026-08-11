# Giải thích SLO và alert

## P95

P95 là giá trị mà 95% request có latency nhỏ hơn hoặc bằng nó; 5% request chậm nhất nằm phía trên. P95 phản ánh tail latency tốt hơn average. SLO của nhóm là P95 <= 3000 ms.

Ví dụ: với 100 request sắp theo latency tăng dần, P95 xấp xỉ request thứ 95. Nếu P95 là 3400 ms thì SLO latency đã bị vi phạm dù average có thể vẫn thấp.

## Duration

Duration là thời gian điều kiện phải đúng liên tục trước khi alert fire. `P95 > 3000 ms trong 5 phút` tránh báo động vì một spike ngắn và giảm alert flapping. Duration quá ngắn gây nhiễu; quá dài làm phát hiện chậm.

## Severity

- `critical`: người dùng không nhận được kết quả hoặc tác động diện rộng; cần xử lý ngay. Nhóm dùng cho error rate > 2%.
- `warning`: dịch vụ còn hoạt động nhưng latency hoặc cost đang vượt mục tiêu; cần điều tra sớm.

Severity phải dựa trên ảnh hưởng và urgency, không dựa trên tên exception.

## Symptom-based alert

Alert symptom-based đo triệu chứng người dùng thấy, ví dụ latency cao, request thất bại hoặc cost vượt ngân sách. Nó bền hơn cause-based alert như `rag_slow == true`, vì cùng một triệu chứng có thể do retrieval, model, network hoặc prompt.

Luồng xử lý chuẩn là Alert/SLO -> Dashboard metric -> Langfuse trace -> Log/correlation ID -> root cause.

## Câu trả lời demo ngắn

“Nhóm dùng P95 thay vì average để thấy 5% request chậm nhất. Điều kiện phải kéo dài 5 phút để tránh alert flapping. Error rate là critical vì người dùng không nhận kết quả; latency và cost là warning vì dịch vụ vẫn hoạt động. Alert dựa trên triệu chứng nên vẫn phát hiện được sự cố dù implementation hoặc root cause thay đổi.”
