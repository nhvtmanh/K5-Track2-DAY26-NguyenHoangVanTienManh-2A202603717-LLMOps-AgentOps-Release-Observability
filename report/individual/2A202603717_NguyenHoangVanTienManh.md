# Báo cáo cá nhân · Day26 Release gate — NguyenHoangVanTienManh-2A202603717

Đổi tên file theo quy tắc `MSSV_HoTen.md`, ví dụ `20241234_NguyenVanAn.md`.

> Mọi nhận định phải dẫn bằng chứng của chính bạn: trace id, version/digest, metric trong report, dòng audit. Không đưa key hay dữ liệu cá nhân thật vào báo cáo.

## 1. Thông tin

- Họ tên: Nguyễn Hoàng Văn Tiến Mạnh
- MSSV (trùng `student.yaml`): 2A202603717
- Email: nhvtmanh@gmail.com
- Link repository: https://github.com/nhvtmanh/K5-Track2-DAY26-NguyenHoangVanTienManh-2A202603717-LLMOps-AgentOps-Release-Observability.git
- Dataset version (in ra khi chạy `eval`): `ds-b037558444`. [Report baseline](../../submission/reports/eval-v1-417e8368.json)
- Hệ điều hành / Python: Microsoft Windows 11 Home Single Language (64-bit) / Python 3.11.9

## 2. CP1 — Trace agent ADK

- Example 1 có hai span `call_llm` và span tool `say_hello`. Trace ID `a1e9f0a2d74b22e23f3986540ebbc47b`. [Ảnh Example 1](../../submission/evidence/cp1-trace-example1.png)
- Example 2 có tên `hello-agent-request`, hai tag `google-adk`, `cookbook` và metadata `example=named-trace`. Trace ID `0e583a8a77f48b7a9c223961bbeb3be0`. [Ảnh Example 2](../../submission/evidence/cp1-trace-named.png)
- Example 3 chạy `researcher` trước `writer`, với tổng token từng lượt gọi lần lượt là 377 và 706. `researcher` lưu kết quả vào `research_result` trong session state. `writer` dùng kết quả đó để tóm tắt các ý về giám sát ứng dụng AI, quản lý prompt, theo dõi chi phí và đánh giá. Trace ID `8ff00bea76bd3c2f708d0597365edde7`. [Ảnh Example 3](../../submission/evidence/cp1-trace-pipeline.png)
- Example 4 có score `user-feedback=1` kiểu `NUMERIC`, comment `The answer was helpful.`, truy vấn theo đúng ID mà script in ra. Trace ID `82600bae14fc430e02ad4c300434b307`. [Ảnh Example 4](../../submission/evidence/cp1-trace-score.png)
- Example 2 dùng `run_async()` bên trong `propagate_attributes()` để ADK tạo span ngay trong ngữ cảnh OpenTelemetry mang tên trace, tag và metadata. API Langfuse trả về cả ba thuộc tính trên span `call_llm` của trace `0e583a8a77f48b7a9c223961bbeb3be0` (xem ảnh Example 2 ở trên). `run()` chạy vòng lặp async ở luồng nền. Bản ADK cài trong môi trường này có sao chép ngữ cảnh sang luồng đó, còn `run_async()` dùng trực tiếp ngữ cảnh hiện tại. [Log xác minh CP1](../../submission/evidence/cp1-langfuse-verification.txt)

## 3. CP2 — Release unit và baseline

- Production trỏ tới v1, digest `sha256:417e8368e80dc27a`. Version trên Langfuse là `v1-417e8368`, session của lần eval là `eval-main-2bb0a5d7`. [Registry](../../release/registry.json) · [Report baseline](../../submission/reports/eval-v1-417e8368.json)
- Digest băm JSON đã sắp xếp khóa của `model`, `params`, `prompt` và `tools` vì chúng quyết định cách bundle chạy. Các trường mô tả như `name`, `description` và `commit_message` được bỏ qua để chỉnh mô tả vẫn giữ định danh. Trên v1, đổi riêng `description` giữ nguyên `sha256:417e8368e80dc27a`, còn đổi `temperature` từ 0.2 lên 0.3 cho `sha256:f749318531a3be89`. [Log kiểm chứng digest](../../submission/evidence/cp2-baseline-verification.txt)
- Baseline chấm 20/20 ticket, coverage 100%, score 73,33%. Accuracy của `category` là 95% (19/20), `priority` là 60% (12/20) và `escalate` là 65% (13/20). JSON hợp lệ 100%, lỗi tool 0%, p95 1062,4 ms, chi phí trung bình 0,000064 USD/ticket. [Report baseline](../../submission/reports/eval-v1-417e8368.json)
- Field yếu nhất là `priority` với 8/20 ticket sai. Đối chiếu output trên Langfuse với `gold.priority` trong dataset cho hai ví dụ sau. [Log đối chiếu](../../submission/evidence/cp2-baseline-verification.txt) · [Dataset gốc](../../data/tickets.jsonl)
  - `T012`, trace ID `7f8df60c4582d3d88e412057d3ab7054`. Ticket báo màn hình hỏng mạch, cần xử lý gấp và dọa phản ánh lên báo chí. Output `P3`, nhãn chuẩn `P1`, nên mức độ ưu tiên bị đánh giá quá thấp.
  - `T051`, trace ID `c5d01a3dce5cda4e3334604dac442d5a`. Ticket hỏi cách đổi số điện thoại trên tài khoản. Output `P1`, nhãn chuẩn `P3`, nên câu hỏi thông thường bị đánh giá quá khẩn cấp.
- Khi thử đổi `temperature` trên bản sao tạm của `v1.yaml`, `eval --label production` đối chiếu với registry thật và dừng trước khi chấm vì digest mới `sha256:f749318531a3be89` khác digest đã đăng ký. Kiểm tra này bảo đảm production và rollback cùng trỏ tới đúng nội dung đã đăng ký. Bản v1 trong repo giữ nguyên từng byte. [Log thử tính bất biến](../../submission/evidence/cp2-baseline-verification.txt)
- [Ảnh Langfuse lọc theo version](../../submission/evidence/cp2-langfuse-filter-v1.png)

## 4. CP3 — Eval gate

- **INCONCLUSIVE.** Chạy `eval --bundle release/bundles/v1.yaml --limit 10`, rồi dùng `gate` so report 10 ticket với baseline CP2 đủ 20 ticket. Coverage của lượt thử là 100%, nhưng 10 mẫu thấp hơn mức tối thiểu 15 của `gate-v1`. Gate trả mã thoát 2 trước khi xét chất lượng. Trace mẫu `f3cb1b8253c9b8e036ae470acfb2f360`. [Lệnh và log gate](../../submission/evidence/cp3-gate-inconclusive.txt) · [Report 10 ticket](../../submission/reports/eval-cp3-v1-limit10.json) · [Baseline CP2](../../submission/reports/eval-v1-417e8368.json)
- **PASS.** Chạy `eval --bundle scratch/v1-temp.yaml` trên 20 ticket, rồi dùng `gate` so với baseline CP2. Bản thử chỉ đổi `temperature` từ 0.2 lên 0.3, nên digest đổi thành `sha256:f749318531a3be89`. Cả hai mức nhiệt độ đều cho mức phạt bằng 0 trong mock LLM, vì công thức là `max(0, temperature - 0.3) * 0.2`. Hai report cùng đạt score 73,33% và cả 5 check đều đạt. JSON hợp lệ 100%, lỗi tool 0%, score drop 0, tỉ lệ p95 và tỉ lệ chi phí đều là 1,00. Trace mẫu `f822bae7a5058373c50539d99ab56649`. [Bundle thử](../../scratch/v1-temp.yaml) · [Lệnh và log gate](../../submission/evidence/cp3-gate-scratch.txt) · [Report bản thử](../../submission/reports/eval-cp3-v1-temp.json)
- **INCONCLUSIVE** là chưa đủ bằng chứng. Lượt giới hạn 10 ticket dừng vì thiếu mẫu dù đã chấm đủ 10 ticket. **FAIL** yêu cầu đủ bằng chứng để chạy 5 check và có ít nhất một check trượt. **PASS** yêu cầu đủ bằng chứng và cả 5 check đều đạt, như lượt thử 20 ticket. [Log INCONCLUSIVE](../../submission/evidence/cp3-gate-inconclusive.txt) · [Log PASS](../../submission/evidence/cp3-gate-scratch.txt)
- `score_drop` so với production để phát hiện mức suy giảm mà một ngưỡng điểm tuyệt đối có thể bỏ qua. Với baseline 73,33% và mức giảm cho phép 2 điểm phần trăm, candidate phải đạt xấp xỉ 71,33% trên bộ eval đủ bằng chứng để qua riêng check này. Lượt thử đủ 20 ticket đạt 73,33%, nên mức giảm thực tế bằng 0. [Policy gate-v1](../../release/policy.yaml) · [Log PASS](../../submission/evidence/cp3-gate-scratch.txt)

## 5. CP4 — Candidate và phát hành

- V2 bổ sung quy tắc P1 cho sự cố khẩn cấp, P2 cho vấn đề cần xử lý trên đơn hàng và P3 cho câu hỏi thường lệ. Cấu hình tiếp tục dùng `logix-mini`. Thay đổi nhắm vào `priority`, field yếu nhất ở CP2, và tăng số ticket phân đúng mức ưu tiên từ 12/20 lên 15/20. [Bundle v2](../../release/bundles/v2.yaml) · [Report v1](../../submission/reports/rel-1fdb8be608-baseline.json) · [Report v2](../../submission/reports/rel-1fdb8be608-candidate.json)

| Metric                         | v1              | v2              |
| ------------------------------ | --------------- | --------------- |
| score                          | 73,33%          | 78,33%          |
| category / priority / escalate | 95% / 60% / 65% | 95% / 75% / 65% |
| p95 latency                    | 1062,4 ms       | 1088,0 ms       |
| cost / item                    | 0,000064 USD    | 0,000074 USD    |

- Prompt dài hơn làm p95 tăng 25,6 ms, tương ứng 2,41% (tỉ lệ 1,0241, giới hạn 1,3). Chi phí mô phỏng tăng 0,000010 USD/ticket, tương ứng 15,63% (tỉ lệ khoảng 1,1562, giới hạn 2,0). JSON hợp lệ vẫn đạt 100%, lỗi tool 0% và score tăng 5 điểm phần trăm. [Gate lần promote](../../submission/reports/rel-1fdb8be608-gate.json) · [Policy](../../release/policy.yaml)
- Lần `rel-efc1e5556a` chạy với `--judge-timeout 0.3`, chỉ chấm 14/20 ticket (70%, dưới ngưỡng 90%) ở cả baseline và candidate. Gate trả `INCONCLUSIVE`, audit ghi `paused` và production giữ v1. Lần `rel-1fdb8be608` chấm đủ 20/20 ticket, gate `PASS`, audit ghi `promoted` và registry chuyển production sang v2 với digest `sha256:e2072adb6cf5ae79`. [Audit](../../release/audit_log.jsonl) · [Gate lần pause](../../submission/reports/rel-efc1e5556a-gate.json) · [Registry](../../release/registry.json) · [Log CI local và release](../../submission/evidence/cp4-release-verification.txt)
- [PR](https://github.com/nhvtmanh/K5-Track2-DAY26-NguyenHoangVanTienManh-2A202603717-LLMOps-AgentOps-Release-Observability/pull/1)
- [Ảnh check eval-gate trên GitHub](../../submission/evidence/cp4-pr-green.png)
- [Kết quả CI local](../../submission/evidence/cp4-release-verification.txt)
- Ticket `T050` hỏi dịch vụ gửi hàng đi Huế cuối tuần, nhãn chuẩn `P3`. V1 trả `P2` ở trace `e3ddbaa379662729a53dcac36a58fd7e`. V2 trả đúng `P3` ở trace `0d8575fdbcdc2c93140b1170ebe2097e`. Trace v2 của lượt promote mang version `cand-e2072adb` vì được ghi khi v2 còn là candidate. [Ảnh đối chiếu](../../submission/evidence/cp4-langfuse-v1-v2-T050.png) · [Report v1](../../submission/reports/rel-1fdb8be608-baseline.json) · [Report v2](../../submission/reports/rel-1fdb8be608-candidate.json) · [Dataset gốc](../../data/tickets.jsonl)

## 6. CP5 — Báo cáo sự cố hotfix

- **Timeline, ngày 12/12/2026 (GMT+7).** 18:56:31 sinh hotfix từ production v2. 18:56:56 gate trả `FAIL`, release `rel-074a7c1847` ghi `blocked` và giữ production v2. 18:57:03 release `rel-28748066cb` ghi `override-promoted` và chuyển production sang v3. 18:57:07 eval production xác nhận regression. 18:57:09 release `rel-9ec7a4e21a` ghi `rolled-back` và trả production về v2. [Audit](../../release/audit_log.jsonl) · [Log các lệnh](../../submission/evidence/cp5-incident-verification.txt)
- **Thay đổi và nguyên nhân gốc.** `diff` xác nhận trường pinned duy nhất thay đổi là `params`, với `max_tokens` từ 256 xuống 40 và `temperature` vẫn là 0.2. Giới hạn 40 token cắt output giữa chuỗi `summary`. Hai trace của lần bị chặn, cùng version `cand-ffe452bd`, đều dùng 40 output token và có cảnh báo `JSON không hợp lệ (finish_reason=length)`. [Hotfix do CLI sinh](../../release/bundles/v3-hotfix.yaml) · [Log diff và trace](../../submission/evidence/cp5-incident-verification.txt)
  - Ticket `T001`, trace `55222200f8da058626c26ddc2f0a4510`, output dừng ở `(bình hoa th` khi chuỗi `summary` còn mở.
  - Ticket `T007`, trace `eace4a840ed6ad600fe68215a8d11fbb`, output dừng ở `ghế văn phòng gia` khi chuỗi `summary` còn mở.
- **Tác động.** So với v2, JSON hợp lệ giảm từ 100% xuống 0% (20/20 ticket bị cắt), khiến bên đọc output không thể phân tích JSON để định tuyến ticket. Score giảm từ 78,33% xuống 0%. Gate trượt `json_valid_rate` (0% so với tối thiểu 95%) và `score_drop` (78,33 điểm phần trăm so với tối đa 2). Sau override, eval version `v3-ffe452bd` xác nhận cùng lỗi trên production lab. Ví dụ `T001`, trace `0ac079d334a6fa98eb48e32756890075`, tiếp tục bị cắt ở 40 output token. [Gate lần chặn](../../submission/reports/rel-074a7c1847-gate.json) · [Report v2](../../submission/reports/rel-074a7c1847-baseline.json) · [Eval production sau override](../../submission/reports/eval-v3-hotfix-ffe452bd.json)
- **Nếu chỉ có ngưỡng tuyệt đối**, hotfix vẫn bị chặn. `json_valid_rate` là 0% dưới mức 95%, dù `tool_error_rate` là 0% và đạt mức tối đa 5%. [Policy](../../release/policy.yaml) · [Gate lần chặn](../../submission/reports/rel-074a7c1847-gate.json)
- **Override.** Dùng `emergency-promotion-v1`, ticket `INC-2605`, lý do “Mô phỏng Sales yêu cầu phát hành gấp trong lab CP5”. Audit giữ quyết định `FAIL` và ghi riêng hành động `override-promoted`. Trong vận hành, override cần người có thẩm quyền phê duyệt, lý do và ticket có thể kiểm tra, phạm vi giới hạn và ngưỡng rollback đã xác định trước. [Audit](../../release/audit_log.jsonl) · [Gate lần override](../../submission/reports/rel-28748066cb-gate.json)
- **Rollback.** Chạy `rollback --to-version 2 --reason "Khôi phục JSON hợp lệ sau khi hotfix cắt output" --ticket INC-2605`. Lệnh mất **2,280 giây** theo log, gồm cập nhật nhãn và ghi audit. Lệnh cần version v2 đã đăng ký, lý do và ticket. Trong lab, dời nhãn về bundle v2 có digest `sha256:e2072adb6cf5ae79` tránh vòng build và deploy lại code. [Log đo thời gian](../../submission/evidence/cp5-incident-verification.txt) · [Registry sau rollback](../../release/registry.json)
- **Phòng ngừa.** Giữ ngưỡng JSON hợp lệ 95%, chạy test parse JSON trên ticket có output dài khi giảm `max_tokens`, và coi lỗi hợp đồng JSON hàng loạt là điều kiện chặn override. Theo dõi cảnh báo `finish_reason=length` sau phát hành để kích hoạt rollback. [Gate lần chặn](../../submission/reports/rel-074a7c1847-gate.json) · [Log trace](../../submission/evidence/cp5-incident-verification.txt)
- **Ảnh minh chứng.** [PR](https://github.com/nhvtmanh/K5-Track2-DAY26-NguyenHoangVanTienManh-2A202603717-LLMOps-AgentOps-Release-Observability/pull/3) thêm hotfix giữ trạng thái chưa merge. [Ảnh check đỏ](../../submission/evidence/cp5-pr-red.png) · [Ảnh trace hotfix 1](../../submission/evidence/cp5-trace-hotfix-1.png) · [Ảnh trace hotfix 2](../../submission/evidence/cp5-trace-hotfix-2.png)

## 7. Bonus

- **B1 — Canary giữ cohort theo session.** Hai test kiểm tra tăng canary 5% → 25% → 50% và abort. Hash ổn định chỉ giữ bucket cố định. Ví dụ `ticket-0` có bucket 17, nên nếu so lại ở mỗi lượt thì session đang stable ở 5% sẽ chuyển sang canary khi ngưỡng lên 25%. Router lưu cohort lần đầu đến khi đóng session. Khi abort, session mới về stable, còn session canary đang mở giữ cohort và được liệt kê theo thứ tự để drain. [Test canary](../../tests/test_my_canary.py) · [Log 2 test đạt](../../submission/evidence/b1-canary-tests.txt)
- **B2 — Drift đầu vào.** PSI là **0,5414**, mức `drift` theo ngưỡng của lab (> 0,2). Tỉ trọng `giao_tre` tăng từ 35,0% lên 57,5%, còn `hang_hong` giảm từ 25,0% xuống 5,0%. Lệnh `drift` so 20 ticket thường được chọn theo MSSV với toàn bộ tập cao điểm. Các metric bên dưới dùng 20 ticket được chọn cho mỗi lần eval. [Log drift](../../submission/evidence/b2-drift.txt)
- Cùng bundle v2 với digest `sha256:e2072adb6cf5ae79`, từ tập thường sang cao điểm, score tăng **78,33% → 81,67%**. Accuracy `category` giảm **95% → 80%**, `priority` tăng **75% → 95%**, `escalate` tăng **65% → 70%** và JSON hợp lệ giảm **100% → 95%**. Lỗi tool vẫn 0%, p95 tăng 1088,0 → 1091,4 ms, chi phí giảm 0,000074 → 0,000073 USD/ticket. Ví dụ JSON lỗi trên peak là `P012`, trace ID `e7bfd4a23ae10b8e1093c963244f9a79`. Score tổng tăng cùng lúc với mức giảm chất lượng ở một số metric thành phần. [Report v2 trên tập thường](../../submission/reports/rel-1fdb8be608-candidate.json) · [Report v2 trên tập cao điểm](../../submission/reports/eval-v2-e2072adb-peak.json)
- **Cảnh báo đề xuất.** Theo dõi khi PSI từ 0,1 đến 0,2. Nếu PSI vượt 0,2, xác nhận trên hai cửa sổ liên tiếp có ít nhất 100 ticket mỗi cửa sổ, so với baseline của cùng kênh và khung thời gian. Ưu tiên điều tra nếu `category` hoặc tỉ lệ JSON hợp lệ cũng giảm. Với mẫu 20 ticket, một lỗi đã làm tỉ lệ JSON hợp lệ giảm 5 điểm phần trăm, nên dùng kết quả lab để định hướng kiểm tra thêm. [Log PSI](../../submission/evidence/b2-drift.txt) · [Report cao điểm](../../submission/reports/eval-v2-e2072adb-peak.json)

## 8. Khó khăn và cách xử lý

- Khi đối chiếu CP1, endpoint đọc trace cũ của Langfuse trả HTTP 410 vì đã ngừng hỗ trợ. Chuyển sang API observations v2 và scores v3 để xác minh span và score theo trace ID. [Log xác minh](../../submission/evidence/cp1-langfuse-verification.txt)

## 9. Tự đánh giá

- Tự chấm tạm **96/100** (C1 10/10, C2 15/15, C3 25/25, C4 20/20, C5 20/20, C6 6/10). Bonus dự kiến **10/10** (B1 5/5, B2 5/5). Điểm còn phụ thuộc test ẩn và xác nhận nộp trên LMS. [Rubric](../../RUBRIC.md)
- Bài học chính là kiểm tra độ đầy đủ của bằng chứng trước khi xét chất lượng. Lượt CP3 có 10 mẫu, dưới ngưỡng 15, nên gate trả `INCONCLUSIVE` dù cả 10 mẫu đã được chấm. [Log CP3](../../submission/evidence/cp3-gate-inconclusive.txt)

## 10. Tài liệu tham khảo

- Tài liệu đã dùng gồm [README](../../README.md), [Checkpoints](../../CHECKPOINTS.md), [Rubric](../../RUBRIC.md), [hướng dẫn nộp bài](../../SUBMISSION.md) và [Langfuse Cookbook về Google ADK](https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/integration_google_adk.ipynb).
- Dùng Codex để hỗ trợ triển khai và kiểm thử mã lab, đối chiếu trace, log, chỉ số eval và soạn báo cáo.
