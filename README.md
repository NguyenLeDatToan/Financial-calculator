# Financial Calculator (Python + Colab)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NguyenLeDatToan/Financial-calculator/blob/main/financial_calculator.ipynb)

Các chức năng chính:

- Tính giá trị tương lai của niên kim (annuity) với tăng trưởng theo tháng hoặc liên tục (continuous).
- Tính tiền trả góp thế chấp hàng tháng (monthly mortgage payment).
- Ước lượng số dư đầu tư hưu trí theo thời gian (retirement balance) với đóng góp hàng tháng.
- Tính thời gian để số tiền gấp đôi với lãi suất cho trước (discrete/continuous).
- Giải phương trình logarit (có `log`, `ln`) bằng SymPy.
- Chuyển đổi sang/và từ dạng khoa học (scientific notation).

## Liên kết Colab (chia sẻ công khai)

- https://colab.research.google.com/github/NguyenLeDatToan/Financial-calculator/blob/main/financial_calculator.ipynb

## Dùng trên Google Colab

1. Mở Google Colab: https://colab.research.google.com/
2. File → Upload notebook → chọn `financial_calculator.ipynb` (hoặc mở trực tiếp từ GitHub sau khi đẩy repo).
3. Chạy các cell theo thứ tự. Notebook có ví dụ và kiểm thử cơ bản.

## Cấu trúc dự án

- `financial_calculator.py`: Thư viện hàm tính toán tài chính.
- `financial_calculator.ipynb`: Notebook Colab có cài phụ thuộc, tạo module, ví dụ và kiểm thử.
- `requirements.txt`: Phụ thuộc (`sympy`, `numpy`).

## Cài đặt cục bộ (tùy chọn)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -i -c "import financial_calculator as fc; print(fc.mortgage_monthly_payment(200000, 0.06, 30))"
```

## Submission

- Sau khi pass kiểm thử trong Colab, bật chia sẻ: Anyone with the link → Viewer.
- Đẩy dự án lên GitHub và gửi link Colab/Repo để chấm.
