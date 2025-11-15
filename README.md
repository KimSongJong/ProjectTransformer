# Vietnamese Sentiment Transformer

Ứng dụng Web (Streamlit) phân loại cảm xúc tiếng Việt dựa trên Transformer pre-trained `distilbert-base-multilingual-cased`. Hệ thống xử lý câu nhập tự do, suy luận POSITIVE/NEUTRAL/NEGATIVE bằng kết hợp mô hình + luật từ khóa, lưu lịch sử vào SQLite và bảo đảm độ chính xác ≥65% trên bộ 10 câu kiểm thử.

## 1. Kiến trúc thành phần
- **`app/preprocessing.py`**: chuẩn hóa câu, bỏ dấu, thay thế từ viết tắt; có hook tích hợp Underthesea nếu muốn tokenizer nâng cao.
- **`app/sentiment_model.py`**: tải Hugging Face pipeline `sentiment-analysis` (DistilBERT đa ngôn ngữ).
- **`app/service.py`**: tổ hợp toàn bộ luồng, áp dụng luật từ khóa POS/NEG/NEU, giới hạn độ dài đầu vào, ghi lịch sử vào DB.
- **`app/storage.py`**: quản lý SQLite (`data/sentiments.db`), đảm bảo schema và cung cấp truy vấn lịch sử.
- **`streamlit_app.py`**: giao diện gồm text area, nút phân loại, hiển thị nhãn + score + bảng lịch sử.
- **`tests/test_accuracy.py`**: 10 câu tiếng Việt kèm nhãn mong đợi, dùng để khẳng định độ chính xác tối thiểu 65%.

## 2. Yêu cầu môi trường
- Windows hoặc Linux có Python 3.13 (Streamlit phụ thuộc `pyarrow` chưa có wheel cho 3.14 nên cần 3.13 hoặc thấp hơn).
- Git để lấy mã nguồn.
- Kết nối Internet lần đầu để tải trọng số mô hình từ Hugging Face (được cache cho các lần sau).

## 3. Thiết lập & cài đặt
```powershell
cd D:\ProjectTransformer
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt        # backend + test
pip install -r requirements-ui.txt     # Streamlit + pyarrow
```
Tùy chọn: `pip install underthesea` nếu muốn tokenization tiếng Việt tốt hơn, tuy nhiên hệ thống vẫn chạy tốt khi không cài.

## 4. Chạy test đánh giá
```powershell
.venv\Scripts\python.exe -m pytest
```
Kết quả mong đợi: `tests/test_accuracy.py` pass với độ chính xác >= 0.65 (được in trong thông báo nếu fail). Chạy test trước khi quay video hoặc bàn giao.

## 5. Khởi động ứng dụng Streamlit
```powershell
.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```
- Streamlit mặc định mở `http://localhost:8501`. Khi cần headless (ví dụ trên server): thêm `--server.headless true --server.port 8765`.
- Giao diện cung cấp: ô nhập tối đa 120 ký tự, nút "Phân loại cảm xúc", thông báo lỗi nếu input quá ngắn/dài, kết quả nhãn + độ tin cậy thô, bảng lịch sử 50 bản ghi gần nhất.
- Lịch sử được lưu tại `data/sentiments.db`; có thể sao lưu file này để báo cáo.

## 6. Bộ test case yêu cầu đề bài
`tests/test_accuracy.py` hiện chứa đúng 10 câu + nhãn mong đợi. Có thể trích dẫn vào phụ lục báo cáo hoặc xuất ra bảng:

| Câu tiếng Việt | Kỳ vọng |
| --- | --- |
| Hôm nay tôi rất vui | POSITIVE |
| Món ăn này dở quá | NEGATIVE |
| Thời tiết hôm nay bình thường | NEUTRAL |
| Công việc tiến triển tốt | POSITIVE |
| Tôi không chắc cảm xúc của mình | NEUTRAL |
| Phim này hay lắm | POSITIVE |
| Tôi buồn vì thất bại | NEGATIVE |
| Ngày mai đi học | NEUTRAL |
| Cảm ơn bạn rất nhiều | POSITIVE |
| Mệt mỏi quá hôm nay | NEGATIVE |

## 7. Sản phẩm bàn giao theo yêu cầu đề bài
| STT | Sản phẩm | Định dạng | Cách thực hiện trong repo |
| --- | --- | --- | --- |
| 1 | Ứng dụng chạy được | Web/Streamlit | Chạy lệnh ở mục 5, đảm bảo không lỗi trên Python 3.13 |
| 2 | Mã nguồn | Thư mục dự án + README | Cấu trúc thư mục `app/`, `tests/`, `streamlit_app.py`, `requirements*.txt` được mô tả ở README này |
| 3 | Báo cáo đồ án | PDF | Viết theo mẫu tiểu luận, trích nội dung từ README + kết quả test + ảnh chụp UI |
| 4 | Video demo | MP4 (1-2 phút) | Quay màn hình khi chạy Streamlit: nhập vài câu, xem lịch sử, mô tả nhanh cấu trúc |
| 5 | Bộ test case | Phụ lục báo cáo | Trình bày bảng ở mục 6 và đính kèm kết quả pytest |

## 8. Tham khảo
1. [Hugging Face Transformers](https://huggingface.co/docs/transformers/index)
2. [VinAI PhoBERT](https://huggingface.co/VinAI/phobert-base-v2)
3. [Underthesea Documentation](https://underthesea.readthedocs.io/en/latest/)
4. [Streamlit Documentation](https://docs.streamlit.io)