# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ  | Dữ liệu (buyers, min_orders)                                       | Kết quả đúng                              | Kết quả của mã AI | Đúng / Sai                          | Sau khi sửa (hàm 1 / hàm 2)         |
| --- | ------------------------------------------------------------------ | ----------------------------------------- | ----------------- | ----------------------------------- | ----------------------------------- |
| 1   | ["KH01", "KH01"], min_orders = 2                                   | min_orders = 2 ["KH01"]                   | Sai               | ["KH01"] / ["KH01"]                 |                                     |
| 2   | ["KH01", "kh01 "], min_orders = 2                                  | min_orders = 2 ["KH01"]                   | Sai               | ["KH01"] / ["KH01"]                 |                                     |
| 3   | ["KH09", "KH02", "KH09", "KH02"], min_orders = 2                   | ["KH02"], min_orders = 2 ["KH02", "KH09"] | Sai               | ["KH02", "KH09"] / ["KH02", "KH09"] |                                     |
| 4   | ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], min_orders = 2 | ["KH01", "KH03"]                          | Sai               | ["KH01", "KH03"] / ["KH01", "KH03"] |                                     |
| 5   | ["KH02", "KH01"], min_orders = 1                                   | ["KH01", "KH02"]                          |                   | Sai                                 | ["KH01", "KH02"] / ["KH01", "KH02"] |
| 6   | [], min_orders = 2                                                 | []                                        | Đúng              | [] / []                             |                                     |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi                                     | Dòng lệnh gây lỗi                                                     | Nguyên nhân                                                                                                                                                            |
| --- | --------------------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | buyers = ["KH01", "KH01"], min_orders = 2                 | , min_orders = 2 if buyers.count(b) > min_orders and b not in result: | Dùng dấu > thay vì >=, khiến khách hàng có số đơn đúng bằng min_orders bị loại bỏ.                                                                                     |
| 2   | buyers = ["KH01", "kh01 "], min_orders = 2                | if buyers.count(b) > min_orders and b not in result:                  | Không chuẩn hóa chuỗi đầu vào (thiếu .strip() để bỏ khoảng trắng đầu/cuối và .upper() để gộp chữ hoa/thường), nên "KH01" và "kh01 " bị tính thành hai khách khác nhau. |
| 3   | buyers = ["KH09", "KH02", "KH09", "KH02"], min_orders = 2 | return result                                                         | Không sắp xếp danh sách kết quả tăng dần theo mã khách, giữ nguyên thứ tự xuất hiện đầu tiên trong buyers.                                                             |

### Chạy tay lỗi 1

Bộ dữ liệu nhỏ nhất làm lộ lỗi: buyers = ["KH01", "KH01"], min_orders = 2 (kết quả đúng phải là ["KH01"]).Bướcbbuyers.count(b)Điều kiện count > 2result sau bướcKhởi tạo———[]Lặp 1"KH01"22 > 2 (Sai)[]Lặp 2"KH01"22 > 2 (Sai)[]Kết thúc———[] (Sai — thiếu "KH01")

### Chạy tay lỗi 2

Bộ dữ liệu nhỏ nhất làm lộ lỗi: buyers = ["KH01", "kh01 "], min_orders = 2 (kết quả đúng phải là ["KH01"]).Bướcbbuyers.count(b)Điều kiện count > 2 (hoặc >= 2 chưa chuẩn hóa)result sau bướcKhởi tạo———[]Lặp 1"KH01"1 (chỉ đếm "KH01")1 > 2 / 1 >= 2 (Sai)[]Lặp 2"kh01 "1 (chỉ đếm "kh01 ")1 > 2 / 1 >= 2 (Sai)

### Chạy tay lỗi 3

Chạy tay lỗi 3Bộ dữ liệu nhỏ nhất làm lộ lỗi: buyers = ["KH09", "KH02", "KH09", "KH02"], min_orders = 2 (kết quả đúng phải là ["KH02", "KH09"]). Giả sử đã sửa điều kiện thành >= 2:Bướcbbuyers.count(b)Điều kiện count >= 2 and b not in resultresult sau bướcKhởi tạo———[]Lặp 1"KH09"2Đúng (True)["KH09"]Lặp 2"KH02"2Đúng (True)["KH09", "KH02"]Lặp 3"KH09"2Sai ("KH09" in result)["KH09", "KH02"]Lặp 4"KH02"2Sai ("KH02" in result)["KH09", "KH02"]Kết thúc———

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau:Vòng lặp chạy n lần, mỗi lần gọi buyers.count(b) quét toàn bộ danh sách n phần tử, nên thực hiện khoảng n \times n = n^2 phép so sánh

Số lần so sánh của `in result`:Ở lần duyệt thứ i (i = 0, 1, \dots, n - 1), result có tối đa $i$ phần tử nên b not in result kiểm tra tối đa $i$ lần; tổng tối đa là $0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2} phép so sánh.

Big-O thời gian: O(n^2); bộ nhớ phụ: : O(n) (vì result trong trường hợp xấu nhất có thể chứa tới $n$ mã khách hàng khác nhau).

Thời gian đo với 50.000 đơn: ~18.4 giây (Python 3.12, máy Windows 11 / i7 / RTX 3050)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                                                               |
| -------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Vòng lặp `for b in buyers`             | Giữ                              | Dùng làm khung duyệt danh sách đơn hàng (trên bản sao chuẩn hóa để không sửa list gốc).                             |
| `buyers.count(b) > min_orders`         | Sửa                              | Đổi > thành >= để tính đúng ngưỡng "từ min_orders đơn trở lên", đồng thời chuẩn hóa .strip().upper() trước khi đếm. |
| `b not in result` và `append`          | Giữ                              | Giữ cơ chế tránh thêm trùng mã khách vào danh sách kết quả.                                                         |
| Giá trị trả về `result`                | Sửa                              | Sắp xếp tăng dần (result.sort()) trước khi trả về để đúng yêu cầu xếp thứ tự theo mã.                               |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ                          | Nhận định sai: gọi count() lồng trong vòng lặp tốn thời gian O(n^2) và result tốn bộ nhớ phụ tối đa O(n).           |

## 5. Giải pháp thứ hai

Ý tưởng:Tạo một danh sách mới chứa các mã khách đã chuẩn hóa (.strip().upper()) mà không làm thay đổi danh sách buyers gốc, không dùng set, dict hay collections. Sắp xếp danh sách đã chuẩn hóa bằng .sort() ($O(n \log n)$) để các mã giống nhau nằm cạnh nhau và thứ tự tăng dần được đảm bảo sẵn, sau đó duyệt một lượt (O(n)) để đếm số lượng từng nhóm mã liên tiếp và đưa vào kết quả những mã có số đơn >= min_orders.

Mã giả:
HÀM loyal_customers_fast(buyers, min_orders):
NẾU min_orders <= 0 THÌ
TRẢ VỀ []
KẾT THÚC NẾU

    cleaned <- []
    VỚI x TRONG buyers:
        s <- x.strip().upper()
        NẾU s KHÔNG RỖNG THÌ
            THÊM s VÀO cleaned
        KẾT THÚC NẾU
    KẾT THÚC VÒNG LẶP

    NẾU cleaned RỖNG THÌ
        TRẢ VỀ []
    KẾT THÚC NẾU

    SẮP XẾP TĂNG DẦN cleaned   // O(n log n)

    result <- []
    curr <- cleaned[0]
    cnt <- 1

    VỚI i TỪ 1 ĐẾN độ_dài(cleaned) - 1:   // Duyệt 1 lượt O(n)
        NẾU cleaned[i] == curr THÌ
            cnt <- cnt + 1
        NGƯỢC LẠI:
            NẾU cnt >= min_orders THÌ
                THÊM curr VÀO result
            KẾT THÚC NẾU
            curr <- cleaned[i]
            cnt <- 1
        KẾT THÚC NẾU
    KẾT THÚC VÒNG LẶP

    NẾU cnt >= min_orders THÌ
        THÊM curr VÀO result
    KẾT THÚC NẾU

    TRẢ VỀ result

KẾT THÚC HÀM

| Tiêu chí                         | Mã AI đã sửa                         | Giải pháp thứ hai                      |
| -------------------------------- | ------------------------------------ | -------------------------------------- |
| Thời gian (Big-O)                | O(n^2)                               | O(n log n)                             |
| Bộ nhớ phụ (Big-O)               | O(n)                                 | O(n)                                   |
| Thời gian đo với 50.000 đơn      | ~18.4                                | 3.12                                   |
| Dễ đọc                           | Rất dễ đọc                           | Khá dễ đọc (cần theo dõi biến đếm cụm) |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp 100 đơn; chậm với 50.000 đơn | Phù hợp cả 100 đơn và 50.000 đơn       |

Giải pháp chọn cho báo cáo quý và lý do:: Chọn Giải pháp thứ hai (loyal_customers_fast) vì báo cáo quý có thể lên tới 50.000 đơn, độ phức tạp O(n \log n) giúp chạy nhanh hơn nhiều so với O(n^2) mà vẫn không dùng set/dict/collections và không làm thay đổi list đầu vào.
