# Triển khai web responsive mô phỏng Định lí Giới hạn Trung tâm

**Python + FastAPI + video MP4 + Render**

Hướng dẫn thực hành từng bước — 17/09/2026

---

## Mục tiêu và sản phẩm cuối

**Sau bài này, người học có thể:**

1. Tạo web đơn giản bằng FastAPI.
2. Thiết kế giao diện responsive bằng CSS.
3. Phát video MP4 mô phỏng CLT trên trình duyệt.
4. Đưa mã nguồn lên GitHub.
5. Triển khai Web Service trên Render.

**Luồng hoạt động**

- **Trình duyệt:** `GET /` → FastAPI
- **FastAPI:** trả về `index.html`, CSS và video
- **Render:** chạy ứng dụng ASGI bằng Uvicorn

## Ý tưởng toán học của video CLT

Giả sử $X_1, \dots, X_n$ độc lập, cùng phân phối, có kỳ vọng $\mu$ và phương sai $\sigma^2 < \infty$. Khi $n$ lớn,

$$
Z_n = \frac{\overline{X}_n - \mu}{\sigma/\sqrt{n}} \xrightarrow{d} \mathcal{N}(0, 1).
$$

> **Kịch bản mô phỏng**
> Chọn một phân phối không chuẩn, lặp nhiều lần việc lấy mẫu kích thước $n$, tính trung bình mẫu, rồi vẽ histogram của các trung bình. Khi $n$ tăng, histogram tiến gần dạng chuông.

- Video MP4 có thể được tạo trước bằng Matplotlib/animation.
- Web này tập trung vào việc trình bày video, giải thích và triển khai.

## Bước 1: Chuẩn bị môi trường

**Yêu cầu:** Python 3, Git, tài khoản GitHub và Render.

```bash
mkdir clt-video-web
cd clt-video-web
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install fastapi "uvicorn[standard]" jinja2
```

> **Lưu ý**
> Uvicorn là máy chủ ASGI dùng để chạy FastAPI. Tùy chọn `[standard]` cài thêm các phụ thuộc hiệu năng và tiện ích thường dùng.

## Bước 2: Tạo cấu trúc dự án

```text
clt-video-web/
|-- main.py
|-- requirements.txt
|-- render.yaml
|-- .gitignore
|-- templates/
|   `-- index.html
`-- static/
    |-- css/
    |   `-- style.css
    `-- video/
        `-- clt_simulation.mp4
```

- FastAPI dùng `Jinja2Templates` để đọc template trong `templates/`.
- Tệp CSS và MP4 đặt trong `static/`.
- Tên tệp nên dùng chữ thường, không dấu và không có khoảng trắng.

## Bước 3: Viết ứng dụng FastAPI trong `main.py`

```python
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Mo phong CLT")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={}
    )

@app.get("/health")
async def health():
    return {"status": "ok"}
```

- Route `/` trả về HTML từ Jinja2 template.
- Route `/health` trả JSON để kiểm tra dịch vụ nhanh.
- `StaticFiles` phục vụ CSS, video; `Request` là đối tượng cần thiết khi dựng template.

## Bước 4: Tạo phần đầu trang và nội dung HTML

```html
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Mo phong dinh li gioi han trung tam">
  <title>Mo phong CLT</title>
  <link rel="stylesheet"
        href="{{ url_for('static', path='/css/style.css') }}">
</head>
<body>
  <header class="hero">
    <div class="container">
      <p class="eyebrow">LAP TRINH PYTHON NANG CAO</p>
      <h1>Dinh li Gioi han Trung tam</h1>
      <p>Quan sat phan phoi cua trung binh mau khi n tang.</p>
    </div>
  </header>
```

## Bước 5: Nhúng video MP4 đúng chuẩn web

Thêm vào phần `<body>` của `index.html`:

```html
  <main class="container grid">
    <section class="card video-card">
      <h2>Video mo phong</h2>
      <video controls playsinline preload="metadata"
             aria-label="Video mo phong dinh li gioi han trung tam">
        <source
          src="{{ url_for('static', path='/video/clt_simulation.mp4') }}"
          type="video/mp4">
        Trinh duyet cua ban khong ho tro video HTML5.
      </video>
    </section>
    <aside class="card">
      <h2>Cach quan sat</h2>
      <ol>
        <li>So sanh cac kich thuoc mau n.</li>
        <li>Quan sat histogram cua trung binh mau.</li>
        <li>Danh gia xu huong tien ve dang chuong.</li>
      </ol>
    </aside>
  </main>
</body>
</html>
```

## Bước 6: CSS responsive, phần nền tảng

Tạo `static/css/style.css`:

```css
:root {
  --bg: #f3f7fb;
  --ink: #172033;
  --primary: #0b5cad;
  --card: #ffffff;
  --radius: 18px;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  color: var(--ink);
  background: var(--bg);
  line-height: 1.6;
}
.container { width: min(1120px, 92%); margin-inline: auto; }
.hero { padding: 3.5rem 0 2.5rem; color: white;
  background: linear-gradient(135deg, #083b70, #0b79d0); }
.hero h1 { margin: .25rem 0; font-size: clamp(2rem, 6vw, 4rem); }
.eyebrow { font-weight: 800; letter-spacing: .12em; }
```

## Bước 7: CSS responsive cho lưới và video

Nối tiếp tệp CSS:

```css
.grid {
  display: grid;
  grid-template-columns: minmax(0, 2fr) minmax(240px, 1fr);
  gap: 1.25rem;
  padding-block: 1.5rem 3rem;
  align-items: start;
}
.card {
  background: var(--card);
  border-radius: var(--radius);
  padding: 1.25rem;
  box-shadow: 0 12px 35px rgba(15, 42, 70, .10);
}
video { display: block; width: 100%; height: auto;
  border-radius: 12px; background: #000; }
@media (max-width: 760px) {
  .grid { grid-template-columns: 1fr; }
  .hero { padding-top: 2.5rem; }
}
```

`width: 100%` và `height: auto` giữ đúng tỉ lệ video; media query chuyển bố cục hai cột thành một cột trên màn hình hẹp.

## Bước 8: Khai báo dependencies và tệp bỏ qua

`requirements.txt`

```text
fastapi>=0.115,<1.0
uvicorn[standard]>=0.30,<1.0
jinja2>=3.1,<4.0
```

`.gitignore`

```text
.venv/
__pycache__/
*.py[cod]
.env
.DS_Store
```

> **Khuyến nghị tái lập môi trường**
> Sau khi chạy ổn định, có thể khóa phiên bản cụ thể bằng `pip freeze > requirements.txt`. Không đưa thư mục môi trường ảo hoặc biến bí mật lên Git.

## Bước 9: Chạy và kiểm thử cục bộ

```bash
uvicorn main:app --reload
```

Mở <http://127.0.0.1:8000> và kiểm tra:

1. Trang tải được, không có lỗi 404 cho CSS hoặc MP4.
2. Video phát, tạm dừng, tua và điều chỉnh âm lượng được.
3. Thu hẹp cửa sổ hoặc dùng DevTools để kiểm tra điện thoại.
4. Mở <http://127.0.0.1:8000/health>; kết quả là `status: ok`.

> **Nếu video không phát**
> Kiểm tra đúng tên tệp, đường dẫn `static/video/...`, định dạng MP4 và mã hóa tương thích trình duyệt, thường là H.264 cho hình ảnh và AAC cho âm thanh.

## Bước 10: Cấu hình Render bằng `render.yaml`

Đặt `render.yaml` tại thư mục gốc:

```yaml
services:
  - type: web
    name: clt-video-web
    runtime: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT
    autoDeployTrigger: commit
```

- `main:app`: phần trước dấu hai chấm là mô-đun `main.py`; phần sau là đối tượng FastAPI `app`.
- Có thể cấu hình tương đương trực tiếp trong Render Dashboard.
- Phải bind Uvicorn tới `0.0.0.0` và cổng do biến môi trường `PORT` của Render cung cấp.

## Bước 11: Đưa dự án lên GitHub

```bash
git init
git add .
git commit -m "Create responsive CLT video web"
git branch -M main
git remote add origin https://github.com/USERNAME/clt-video-web.git
git push -u origin main
```

> **Trước khi push**
> Đảm bảo `clt_simulation.mp4` đã được commit và kích thước phù hợp với giới hạn lưu trữ/triển khai. Với video lớn, nên nén video hoặc dùng dịch vụ lưu trữ đối tượng/CDN thay vì repository.

## Bước 12: Tạo Web Service trên Render

1. Đăng nhập Render và chọn **New > Web Service**.
2. Kết nối Git provider, chọn repository `clt-video-web`.
3. Chọn branch `main`, runtime Python.
4. Build command: `pip install -r requirements.txt`.
5. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
6. Chọn gói dịch vụ phù hợp, sau đó nhấn **Deploy Web Service**.
7. Chờ build hoàn tất và mở URL dạng `https://...onrender.com`.

> **Nếu dùng Blueprint**
> Render có thể đọc `render.yaml`; chọn tạo dịch vụ từ Blueprint và rà soát các trường trước khi triển khai.

## Bước 13: Kiểm thử sau triển khai

**Chức năng**

- Trang chủ trả HTTP 200.
- CSS được áp dụng.
- Video tải và phát được.
- Route `/health` hoạt động.

**Responsive và chất lượng**

- Điện thoại: một cột, không tràn ngang.
- Máy tính: video và phần giải thích cân đối.
- Kiểm tra Console và Network.
- Kiểm tra URL sau một lần push mới.

> **Chu trình cập nhật**
> Sửa mã → commit → push lên branch đã liên kết → Render tự build và deploy theo cấu hình auto-deploy.

## Xử lí lỗi thường gặp

| Hiện tượng | Cách xử lí |
|---|---|
| Build thất bại | Đọc log; kiểm tra `requirements.txt`, phiên bản Python và lỗi chính tả. |
| Application failed | Kiểm tra `startCommand` và tên biến trong `app:app`. |
| CSS/video 404 | Kiểm tra vị trí trong `static/`, chữ hoa–thường và `url_for`. |
| Video tải chậm | Nén MP4, giảm bitrate/độ phân giải, dùng poster và `preload="metadata"`. |
| Giao diện tràn ngang | Tìm phần tử có chiều rộng cố định; giữ `box-sizing: border-box`. |
| Lần mở đầu chậm | Một số gói dịch vụ có thể tạm ngưng khi không hoạt động; xem giới hạn gói hiện hành. |

## Mở rộng dự án

- Thêm nút chọn $n = 1, 5, 30, 100$ và tải nhiều video tương ứng.
- Sinh video bằng Python, NumPy và Matplotlib; hiển thị histogram theo thời gian.
- Thay video dựng sẵn bằng mô phỏng tương tác qua JavaScript hoặc API FastAPI.
- Thêm phụ đề WebVTT bằng thẻ `<track>` để tăng khả năng tiếp cận.
- Đưa tệp video lớn lên object storage/CDN và chỉ lưu URL trong ứng dụng.
- Thêm kiểm thử tự động cho route `/` và `/health`.

> **Kết quả tối thiểu đạt yêu cầu**
> Một repository rõ ràng, web hiển thị tốt trên điện thoại và máy tính, video phát được, tài liệu API tại `/docs`, cùng URL Render công khai hoạt động ổn định.

## Tài liệu tham khảo

- Render Docs, *Deploy a FastAPI App*. <https://render.com/docs/deploy-fastapi>
- Render Docs, *Blueprint YAML Reference*. <https://render.com/docs/blueprint-spec>
- FastAPI Documentation, *Templates and Static Files*. <https://fastapi.tiangolo.com/advanced/templates/>
- MDN Web Docs, *The Video Embed element*. <https://developer.mozilla.org/docs/Web/HTML/Element/video>
