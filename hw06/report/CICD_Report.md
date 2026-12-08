# HW06 — CI/CD Report

| Nội dung | Giá trị |
| --- | --- |
| MSSV / Họ tên | 23120409 — Nguyễn Khắc Vượng |
| Repository | [vinny2707/eshop-sut-hw06](https://github.com/vinny2707/eshop-sut-hw06) |
| Workflow file | [`.github/workflows/api-tests.yml`](../../.github/workflows/api-tests.yml) |
| Nền tảng | GitHub Actions |

## 1. Cấu hình pipeline

| Bước | Mô tả |
| --- | --- |
| Trigger | `push` và `pull_request` vào `main`; `workflow_dispatch` để chạy tay |
| Runner | `ubuntu-latest`, timeout 15 phút |
| Cài đặt | Node.js 24 (`actions/setup-node@v7`, `node-version: 24`, trùng phiên bản Node ở máy local; cache npm theo `backend/package-lock.json`); `npm ci` trong `backend/`; `npm install -g newman@6.2.3 newman-reporter-htmlextra@1.23.1` (cùng phiên bản đang dùng ở máy local). Các action dùng bản major mới nhất chạy trên Node 24: `actions/checkout@v7`, `actions/setup-node@v7`, `actions/upload-artifact@v7` |
| Dữ liệu | `backend/database.sqlite` đã commit (bản seed gốc); workflow không sửa, không commit file này. Mỗi run là một máy mới nên dữ liệu luôn bắt đầu từ seed |
| Khởi động SUT | `node server.js` trong `backend/` chạy nền (log ghi vào `hw06/newman/reports/backend_ci.log`); vòng chờ gọi `GET http://localhost:3000/api/products` mỗi giây, quá 60 giây thì in log backend và fail job |
| Chạy test | Dùng lại `hw06/newman/run_newman.ps1` qua `pwsh` (có sẵn trên runner): `./hw06/newman/run_newman.ps1 -ListFile <mọi hw06/ci/regression_*.txt> -Label ci`. Script chạy `newman run` với collection `23120409_HW06_API_Testing.postman_collection.json`, environment `23120409_HW06_local.postman_environment.json`, reporter `cli,htmlextra,json`; `00 Setup` luôn chạy đầu tiên, sau đó là các request có tên trong file danh sách |
| Điều kiện fail | Newman trả mã thoát khác 0 khi có assertion fail; `run_newman.ps1` trả lại mã này nên job fail |
| Artifact | `newman-report-<run_number>`: thư mục `hw06/newman/reports/<thời điểm>_ci/` (`report.html`, `results.json`, `cli.txt`, `environment.json`) và `backend_ci.log`; upload với `if: always()` nên vẫn có report khi bước test fail |

### 1.1. Vì sao CI chạy regression subset

SUT có bug thật (Bug Report: 15 bug — BUG-FR01-01 → 08, BUG-FR09-01 → 04, BUG-FR17-01 → 03), nên chạy toàn bộ folder FR thì run không bao giờ pass hết, trong khi đề yêu cầu một run pass toàn bộ. CI vì vậy chỉ chạy `00 Setup` và các test **đang pass** ở lần chạy Newman đã duyệt, kèm request PRE và `[kiểm tra sau]` của chúng. Đây là bộ regression: nó bảo vệ các hành vi đúng hiện có. Test đang fail đã được báo cáo trong Bug Report và vẫn nằm trong collection để chạy local đầy đủ bằng `run_newman.ps1 -Folder "<FR folder>"`.

Cách chọn test không đổi cấu trúc collection:

- Mỗi FR có một file `hw06/ci/regression_FRxx.txt` (`FR01`, `FR09`, `FR17`), mỗi dòng là **tên nguyên văn** một request; dòng `#` là chú thích (ghi lý do loại hoặc giữ test).
- `run_newman.ps1 -ListFile` đọc các file này và truyền mỗi tên thành một `--folder`. Newman (postman-runtime, chiến lược `multipleIdOrName`) chấp nhận cả tên folder lẫn tên request. Request được chạy **theo thứ tự trong collection**, không theo thứ tự trong file, nên PRE luôn chạy trước test của nó. Tên không tồn tại thì Newman báo `Invalid entrypoint` và dừng, nên danh sách gõ sai không thể âm thầm chạy thiếu.
- Không nhân bản request, không đổi request hay assertion; collection dùng chung cho chạy local và CI.
- Workflow đọc mọi `hw06/ci/regression_*.txt`, nên khi thêm FR-09, FR-17 chỉ cần thêm file danh sách, không sửa workflow. Thực tế FR-09 (commit `833f9bb`) và FR-17 (commit `0a3ff36`) đều được thêm mà không đổi workflow.
- Test quan sát (không có kỳ vọng cứng) cũng bị loại, vì chúng pass với mọi hành vi của server nên không bảo vệ được hành vi nào.
- Danh sách do skill `api-test-generator` đề xuất ở bước cuối giai đoạn 8. Sinh viên duyệt rồi mới ghi file.

Kiểm chứng thứ tự: chạy thử bộ chọn FR-01 với `baseUrl` trỏ tới cổng không có server. Newman thực thi `SETUP-01`, `SETUP-02`, rồi từng PRE đứng ngay trước test của nó (ví dụ `PRE TC-FR01-034` → `TC-FR01-034`, `TC-FR01-041` → `TC-FR01-041 [kiểm tra sau]`).

### 1.2. API trong CI

| FR | API | File danh sách | Test trong CI | Request trong CI | Run kiểm chứng | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| FR-01 | `POST /api/register` | `hw06/ci/regression_FR01.txt` | 23 / 56 (50 AI + 6 EXT) | 32 + 2 request `00 Setup` | [run #3](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48011871711) (commit `833f9bb`, Node v24.22.3): 75 request, 265 assertion, 0 fail (chạy chung FR-01 + FR-09); FR-01 vẫn pass khi thêm FR-09 | Nguồn: run `20261208-093537_fr01`. Loại 32 test fail (có trong Bug Report) và TC-FR01-031 (pass nhưng không kết luận). [Run #1](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/47990377409) (commit `3bd71d0`): 34 request, 134 assertion, 0 fail; `X-Student-Id` có ở mọi request; chạy Node 26 do workflow dùng `node-version: lts/*`, đã chốt Node 24 ở commit sau. [Run #2](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/47996852102) (commit `cf356c3`, Node v24.22.3, action v7): 34 request, 134 assertion, 0 fail; không còn cảnh báo Node 20 |
| FR-09 | `POST /api/apply-coupon` | `hw06/ci/regression_FR09.txt` | 18 / 45 (39 AI + 6 EXT) | 42 + 2 request `00 Setup` | [run #3](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48011871711) (commit `833f9bb`, Node v24.22.3): 75 request, 265 assertion, 0 fail (chạy chung FR-01 + FR-09); 41 request FR-09 chạy, 1 PRE dự phòng của TC-FR09-025 tự bỏ qua | Nguồn: run `20261208-141833_fr09` (lần chạy 2, sau khi sửa 010, 017, 027 trong bản audit). Loại 25 test fail (B9-1 → B9-4, BUG-FR01-08, phụ thuộc DG-04, tiền điều kiện không đạt) và TC-FR09-012, 026 (test quan sát, không có kỳ vọng cứng). 013, 021 → 025 dựng coupon qua API admin FR-17. Chạy thử cục bộ FR-01 + FR-09 (`20261208-143046_ci-local`): 75 request, 265 assertion, 0 fail; `X-Student-Id` có ở mọi request |
| FR-17 | `POST /api/admin/coupons`, `DELETE /api/admin/coupons/:id`, `GET /api/coupons` | `hw06/ci/regression_FR17.txt` | 21 / 57 (51 AI + 6 EXT) | 52 + 2 request `00 Setup` | [run #10](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48099743635) (commit `0a3ff36`, artifact `newman-report-10`): 120 request, 429 assertion, 0 fail (chạy chung FR-01 + FR-09 + FR-17: Setup 2, FR-01 32, FR-09 41, FR-17 45). 45 request FR-17 chạy thật; 7 PRE dự phòng "lấy `id` qua `GET /api/coupons`" tự bỏ qua vì bước tạo coupon đã trả `id`. FR-01, FR-09 vẫn pass sau khi thêm FR-17 | Nguồn: run `20261208-222738_fr17` (lần chạy 2, sau khi export lại 039, 042, EXT-05 và sửa 048). Loại 30 test fail (BUG-FR17-01 → 03, BUG-FR01-07, BUG-FR01-08) và 6 test quan sát 008, 014, 021, 029, 033, 034 (không có kỳ vọng cứng). Không test nào xóa hay gửi `id` của 4 mã mẫu, nên bộ FR-09 (dùng `SAVE10`, `BIGBUY`, `VIP100`) không bị ảnh hưởng dù FR-17 chạy chung. Chạy thử cục bộ cả 3 file (`20261208-225414_ci-local`): 120 request, 429 assertion, 0 fail; `X-Student-Id` có ở mọi request |

### 1.3. Workflow

```yaml
name: HW06 API Tests (Newman)

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

jobs:
  api-tests:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout
        uses: actions/checkout@v7

      - name: Setup Node.js (LTS)
        uses: actions/setup-node@v7
        with:
          node-version: 24
          cache: npm
          cache-dependency-path: backend/package-lock.json

      - name: Install backend dependencies
        working-directory: backend
        run: npm ci

      - name: Install Newman and htmlextra reporter
        run: npm install -g newman@6.2.3 newman-reporter-htmlextra@1.23.1

      - name: Start backend (SUT) in background
        working-directory: backend
        run: |
          mkdir -p "$GITHUB_WORKSPACE/hw06/newman/reports"
          nohup node server.js > "$GITHUB_WORKSPACE/hw06/newman/reports/backend_ci.log" 2>&1 &

      - name: Wait for port 3000 (timeout 60 s)
        run: |
          for i in $(seq 1 60); do
            if curl -s -o /dev/null http://localhost:3000/api/products; then
              echo "Backend ready after ${i}s"; exit 0
            fi
            sleep 1
          done
          echo "Backend did not start within 60 s"; cat hw06/newman/reports/backend_ci.log; exit 1

      - name: Run regression subset (00 Setup + hw06/ci/regression_*.txt)
        shell: pwsh
        run: |
          $lists = @(Get-ChildItem hw06/ci/regression_*.txt | Sort-Object Name | ForEach-Object FullName)
          if ($lists.Count -eq 0) { throw "No hw06/ci/regression_*.txt found" }
          Write-Host "Regression lists: $($lists -join ', ')"
          ./hw06/newman/run_newman.ps1 -ListFile $lists -Label ci

      - name: Upload Newman reports (HTML + JSON)
        if: always()
        uses: actions/upload-artifact@v7
        with:
          name: newman-report-${{ github.run_number }}
          path: |
            hw06/newman/reports/*_ci/
            hw06/newman/reports/backend_ci.log
          if-no-files-found: warn
```

## 2. Hai lần chạy mẫu

| Run | Commit | Mục đích | Kết quả | Link run | Ảnh |
| --- | --- | --- | --- | --- | --- |
| Run 1 | `0a3ff36` | Tất cả API test case pass | Success, 35 s; 120 request, 429 assertion, 0 fail | [#10](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48099743635) | `evidence/cicd/run-pass.png` |
| Run 2 | `6317735` | Đúng 1 test case fail | Failure, 30 s; 121 request, 433 assertion, 1 fail (TC-FR17-025) | [#12](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48105444704) | `evidence/cicd/run-fail.png` |
| (Khôi phục) | `23559b0` (gồm revert `9935543`) | Gỡ thay đổi của Run 2 | Success; 120 request, 429 assertion, 0 fail | [#13](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48106403285) | — |

### 2.1. Run 1 — tất cả pass

- Run [#10](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48099743635): trigger `push` vào `main`, commit `0a3ff36` ("ci(hw06): add FR-17 regression subset (21 tests) and local verification run"). Status Success, tổng thời gian 35 s, job `api-tests` 29 s.
- Phạm vi: `00 Setup` và cả 3 file regression (FR-01 23 test, FR-09 18 test, FR-17 21 test), tổng 62 test case.
- Kết quả: 120 request (Setup 2, FR-01 32, FR-09 41, FR-17 45), 429 assertion, 0 fail. Mọi request mang `X-Student-Id: 23120409`.
- Artifact: `newman-report-10` (279 KB), gồm `report.html`, `results.json`, `cli.txt`, `environment.json` và `backend_ci.log`.
- Kết quả khớp lần chạy cục bộ cùng lệnh `newman/reports/20261208-225414_ci-local/`.
- Ảnh trang run: `evidence/cicd/run-pass.png`.

![Run #10 — Success](../evidence/cicd/run-pass.png)

### 2.2. Run 2 — một test case fail

- **Run:** [#12](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48105444704), trigger `push` vào `main`, commit `6317735` ("ci(hw06): demo run with exactly 1 failing test (TC-FR17-025, BUG-FR17-03)"). Node v24.22.3; status Failure. Bước "Run regression subset" kết thúc với `Process completed with exit code 1`.
- **Thay đổi gây fail:** thêm đúng một dòng `TC-FR17-025 id không tồn tại (999999999)` vào `hw06/ci/regression_FR17.txt`. Đây là test đang fail vì bug thật BUG-FR17-03 (issue #15).
  - Không sửa collection, assertion, workflow hay SUT.
  - Test chỉ có 1 request, không có PRE hay bước kiểm sau.
  - Nó xóa một `id` không tồn tại, nên không ảnh hưởng tới dữ liệu của test khác.
- **Test case fail:** chỉ một test là TC-FR17-025 (`DELETE /api/admin/coupons/999999999`, token admin).
  - Newman báo: `AssertionError TC-FR17-025 status 404 (quy ước HTTP, không trích FR-17) — expected response to have status code 404 but got 200`.
  - 3 assertion còn lại của test này pass: `X-Student-Id`, `Content-Type JSON`, response là JSON.
- **Tổng:** 121 request (thêm 1 so với run #10), 433 assertion (thêm 4), 1 fail. 62 test regression còn lại vẫn pass.
- **Artifact:** `newman-report-12` vẫn được upload nhờ `if: always()`, nên có report HTML để xem test fail.
- **Ảnh:** `evidence/cicd/run-fail.png`.
- **Khôi phục:** commit `9935543` (`git revert` của `6317735`) gỡ dòng đã thêm. Commit `6317735` vẫn được giữ trong lịch sử làm minh chứng.
  - `9935543` được push cùng commit báo cáo `23559b0`, nên workflow chạy một lần trên `23559b0`.
  - Run [#13](https://github.com/vinny2707/eshop-sut-hw06/actions/runs/48106403285) xanh trở lại: 120 request, 429 assertion, 0 fail, trùng số liệu với run #10.

![Run #12 — Failure, 1 test case fail](../evidence/cicd/run-fail.png)

## 3. Nhận xét

- **Pipeline phát hiện đúng lỗi.** Thêm một test đang fail làm job đỏ, và chỉ có test đó fail. Gỡ ra thì job xanh lại với số liệu giống hệt run #10. Như vậy mã thoát của Newman được truyền đúng qua `run_newman.ps1` tới GitHub Actions, và các test regression không phụ thuộc lẫn nhau.
- **Kết quả lặp lại được.** Run #10, #11, #13 và lần chạy cục bộ `20261208-225414_ci-local` cho cùng 120 request, 429 assertion, 0 fail. Điều này nhờ:
  - mỗi run dùng một máy mới, bắt đầu từ `backend/database.sqlite` seed;
  - `code` coupon sinh động;
  - không test nào đụng 4 mã mẫu.
- **CI chỉ chạy regression subset, không chạy toàn bộ 158 test.** SUT có 15 bug thật nên bộ đầy đủ không bao giờ xanh. Bộ regression (62 test) bảo vệ các hành vi đúng hiện có; 87 test fail đã nằm trong Bug Report và vẫn chạy được ở máy local bằng `run_newman.ps1 -Folder`. Khi một bug được sửa, chỉ cần thêm tên test tương ứng vào `regression_FRxx.txt`; Run 2 cũng làm đúng thao tác này, theo chiều ngược lại.
- **Hạn chế:**
  - Test quan sát bị loại khỏi CI nên hành vi ở những điểm README không quy định (OPEN-08 → 11) không được giám sát.
  - CI không chạy lại bước `00 Setup` theo từng FR, nên một lỗi đăng nhập sẽ làm fail toàn bộ run.
  - Workflow chạy cả với commit chỉ sửa tài liệu (không lọc `paths`). Cách này tốn thêm vài run nhưng giữ được lịch sử pass liên tục.
