# Báo cáo cá nhân · Day26 Release gate — NguyenHoangVanTienManh-2A202603717

Đổi tên file theo quy tắc `MSSV_HoTen.md`, ví dụ `20241234_NguyenVanAn.md`.

> Mọi nhận định phải dẫn bằng chứng của chính bạn: trace id, version/digest, metric trong report, dòng audit. Không đưa key hay dữ liệu cá nhân thật vào báo cáo.

## 1. Thông tin

- Họ tên: Nguyễn Hoàng Văn Tiến Mạnh
- MSSV (trùng `student.yaml`): 2A202603717
- Email: nhvtmanh@gmail.com
- Link repository: https://github.com/nhvtmanh/K5-Track2-DAY26-NguyenHoangVanTienManh-2A202603717-LLMOps-AgentOps-Release-Observability.git
- Dataset version (in ra khi chạy `eval`):
- Hệ điều hành / Python: Microsoft Windows 11 Home Single Language (64-bit) / Python 3.11.9

## 2. CP1 — Trace agent ADK

- Example 1 có hai span `call_llm` và span tool `say_hello`. Trace ID `a1e9f0a2d74b22e23f3986540ebbc47b`. [Ảnh Example 1](../../submission/evidence/cp1-trace-example1.png)
- Example 2 có tên `hello-agent-request`, hai tag `google-adk`, `cookbook` và metadata `example=named-trace`. Trace ID `0e583a8a77f48b7a9c223961bbeb3be0`. [Ảnh Example 2](../../submission/evidence/cp1-trace-named.png)
- Example 3 chạy `researcher` trước `writer`, với tổng token từng lượt gọi lần lượt là 377 và 706. `researcher` lưu kết quả vào `research_result` trong session state. `writer` dùng kết quả đó để tóm tắt các ý về giám sát ứng dụng AI, quản lý prompt, theo dõi chi phí và đánh giá. Trace ID `8ff00bea76bd3c2f708d0597365edde7`. [Ảnh Example 3](../../submission/evidence/cp1-trace-pipeline.png)
- Example 4 có score `user-feedback=1` kiểu `NUMERIC`, comment `The answer was helpful.`, truy vấn theo đúng ID mà script in ra. Trace ID `82600bae14fc430e02ad4c300434b307`. [Ảnh Example 4](../../submission/evidence/cp1-trace-score.png)
- Example 2 dùng `run_async()` bên trong `propagate_attributes()` để ADK tạo span ngay trong ngữ cảnh OpenTelemetry mang tên trace, tag và metadata. API Langfuse trả về cả ba thuộc tính trên span `call_llm` của trace `0e583a8a77f48b7a9c223961bbeb3be0` (xem ảnh Example 2 ở trên). `run()` chạy vòng lặp async ở luồng nền. Bản ADK cài trong môi trường này có sao chép ngữ cảnh sang luồng đó, còn `run_async()` dùng trực tiếp ngữ cảnh hiện tại. [Log xác minh CP1](../../submission/evidence/cp1-langfuse-verification.txt)

## 3. CP2 — Release unit và baseline

- Digest của v1:
- Trường nào nằm trong digest, trường nào không, vì sao:
- Metric baseline v1 (score và từng field, json_valid, tool_error, p95, cost):
- Field yếu nhất và 2 trace minh họa (trace id + ticket id + output sai ở đâu):
- Điều gì xảy ra khi sửa `v1.yaml` sau khi đã đăng ký, và vì sao như vậy là đúng:

## 4. CP3 — Eval gate

- Lần INCONCLUSIVE: lệnh, kết quả, lý do:
- Lần thử với bundle `scratch/`: lệnh, kết quả, check nào hỏng/đạt:
- INCONCLUSIVE khác FAIL thế nào, vì sao không được coi là PASS:
- Vì sao `score_drop` so với baseline:

## 5. CP4 — Candidate và phát hành

- Bạn sửa gì trong `v2.yaml`, nhắm vào điểm yếu nào ở CP2:
- Metric v1 → v2 (bảng):

| Metric                         | v1  | v2  |
| ------------------------------ | --- | --- |
| score                          |     |     |
| category / priority / escalate |     |     |
| p95 latency                    |     |     |
| cost / item                    |     |     |

- Đánh đổi cost/latency so với giới hạn trong policy:
- Release `paused` (judge-timeout) và `promoted`: release id, đường dẫn evidence:
- Link PR có check `eval-gate` xanh:
- So sánh trace v1 và v2 trên cùng một ticket (trace id):

## 6. CP5 — Báo cáo sự cố hotfix

- **Timeline** (giờ, sự kiện, release id): hotfix → gate chặn → override → phát hiện regression → rollback:
- **Thay đổi trong hotfix** (`diff` với v2):
- **Nguyên nhân gốc** và chuỗi bằng chứng: trường bị đổi → biểu hiện trong trace (≥ 2 trace id) → check gate hỏng (giá trị so với ngưỡng):
- **Nếu policy chỉ có ngưỡng tuyệt đối**, lỗi này có bị bắt không? (dẫn số):
- **Override:** reason, ticket. Override nên được kiểm soát thế nào:
- **Rollback:** lệnh, thời gian thực hiện, vì sao nhanh hơn rollback code:
- **Phòng ngừa:** bạn sẽ đổi gì trong policy/quy trình:
- Link PR có check `eval-gate` đỏ:

## 7. Bonus (bỏ trống nếu không làm)

- B1 — Canary: test bạn tự viết kiểm tra điều gì; vì sao hash ổn định theo session_id vẫn chưa đủ:
- B2 — Drift: PSI, mức cảnh báo, metric production trên dữ liệu cao điểm thay đổi thế nào, ngưỡng cảnh báo đề xuất:

## 8. Khó khăn và cách xử lý

- Lỗi đã gặp (log đã che key), nguyên nhân, cách xử lý:

## 9. Tự đánh giá

- Điểm tự chấm theo `RUBRIC.md` (C1–C6, bonus):
- Điều bạn học được nhiều nhất:

## 10. Tài liệu tham khảo

- Tài liệu đã dùng:
- Công cụ AI đã dùng, dùng cho phần nào:
