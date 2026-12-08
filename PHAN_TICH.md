# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng        | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ------------------ | ----------------------- | ---------------------------- | --------------------------- |
| `add_price`      | list[int], int[[]]          | len(list[int])               | ValueError                  |
| `recent_average` | list[int], int: k       | tuple(list[int], float))     | ValueError                  |
| `best_trade`     | list[int]               | tuple(int, int, int)         | Không có                  |
| `benchmark`      | list[int]               | str                          | Không có                  |

## 2. Luồng chương trình

+ Khởi tạo dữ liệu:
  + Dùng make_prices() hoặc  make_big_prices(n) để tạo danh sách giá.
+ Thêm giá mới:
  + Gọi add_price(prices, text)
  + nếu hợp lệ -> Danh sách sẽ tăng thêm 1 phần tử
  + nếu sai -> Báo ValueError
+ Tính trung bình k phiên mới nhất
  + Gọi recent_average(prices, k)
  + Trả về (list_k_gia, trung_binh)
+ Tìm giao dịch tốt nhất:
  + gọi best_trade(prices)
  + gọi một lượt duyệt O(n), bộ nhớ O(1)
  + Trả về (mua, bán, lãi) hoặc là None
+ Đo benchmark:
  + Gọi benchmark(sizes)
  + với mỗi n -> Tạo list  giá -> Đo thời gian chạy best_trade -> Lấy kích thước bộ nhớ

## 3. Thử mọi cặp và một lượt duyệt

| Cách          | Số phép so sánh | Big-O  | Ước tính 500.000 phiên  |
| -------------- | ------------------ | ------ | --------------------------- |
| Thử mọi cặp | ~125 tỷ so sánh  | O(n^2) | Không khả thi             |
| Một lượt    | ~500.000 so sánh  | O(n)   | Chạy được trong vài ms |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá   | Phiên thấp nhất đến đây | Lãi tốt nhất |
| ------ | ------ | ------------------------------ | --------------- |
| 1      | 97500  | 97500                          | 0               |
| 2      | 98200  | 97500                          | 700             |
| 3      | 96800  | 96800                          | 700             |
| 4      | 95400  | 95400                          | 700             |
| 5      | 99100  | 95400                          | 3700            |
| 6      | 101300 | 95400                          | 5900            |
| 7      | 100200 | 95400                          | 5900            |
| 8      | 102800 | 95400                          | 7400            |
| 9      | 101900 | 95400                          | 7400            |
| 10     | 103500 | 95400                          | 8100            |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: 3.12, với window 11

| n       | best_trade (ms)    | getsizeof (byte) |
| ------- | ------------------ | ---------------- |
| 50.000  | 5.003100004978478  | 444376           |
| 100.000 | 10.494879999896511 | 800984           |
| 200.000 | 20.340900000883266 | 1624056          |

Trên Python 3.12, khi `n` tăng gấp đôi, thời gian chạy tăng khoảng 2 lần (5,00 -> 10,49 ->  20,34 ms), phù hợp với độ phức tạp O(n). `getsizeof` tăng khoảng 1,8–2 lần (444.376  ->  800.984 -> 1.624.056 byte).

`sys.getsizeof(prices)` chỉ tính list và vùng chứa các tham chiếu đến phần tử, không tính bộ nhớ của các số nguyên mà list trỏ tới.
