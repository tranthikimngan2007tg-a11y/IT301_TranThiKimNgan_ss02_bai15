"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def _chuan_hoa_ma(ma_khach):
    """Chuẩn hóa mã khách: xóa khoảng trắng hai đầu và viết hoa."""
    if not isinstance(ma_khach, str):
        return None
    ma_sach = ma_khach.strip().upper()
    return ma_sach if ma_sach else None


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Giữ hướng đếm bằng .count() trên bản sao đã chuẩn hóa để không làm thay đổi list buyers gốc.
    # Thời gian: O(n^2) do mỗi phần tử duyệt qua danh sách để đếm; bộ nhớ phụ: O(n).
    if min_orders <= 0:
        return []

    ma_da_chuan_hoa = []
    for don in buyers:
        ma = _chuan_hoa_ma(don)
        if ma is not None:
            ma_da_chuan_hoa.append(ma)

    result = []
    for ma in ma_da_chuan_hoa:
        # Dùng >= thay vì > để tính cả khách có số đơn đúng bằng min_orders.
        if ma_da_chuan_hoa.count(ma) >= min_orders and ma not in result:
            result.append(ma)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    # Không dùng set, dict hay collections; không sửa list buyers đầu vào.
    # Sắp xếp O(n log n) đưa các mã giống nhau về cạnh nhau, sau đó đếm cụm 1 lượt O(n) -> tổng O(n log n).
    # Bộ nhớ phụ: O(n) cho danh sách chuẩn hóa và danh sách kết quả.
    if min_orders <= 0:
        return []

    ma_da_chuan_hoa = []
    for don in buyers:
        ma = _chuan_hoa_ma(don)
        if ma is not None:
            ma_da_chuan_hoa.append(ma)

    if not ma_da_chuan_hoa:
        return []

    ma_da_chuan_hoa.sort()

    result = []
    ma_hien_tai = ma_da_chuan_hoa[0]
    so_don_hien_tai = 1

    for i in range(1, len(ma_da_chuan_hoa)):
        if ma_da_chuan_hoa[i] == ma_hien_tai:
            so_don_hien_tai += 1
        else:
            if so_don_hien_tai >= min_orders:
                result.append(ma_hien_tai)
            ma_hien_tai = ma_da_chuan_hoa[i]
            so_don_hien_tai = 1

    if so_don_hien_tai >= min_orders:
        result.append(ma_hien_tai)

    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
    print(f"Khách có từ {min_orders} đơn (fast):", loyal_customers_fast(buyers, min_orders))

    # Các bộ dữ liệu kiểm chứng bổ sung theo đề bài
    bo_du_lieu_thu = [
        (["KH01", "KH02", "KH01"], 2),
        (["KH01", "kh01 ", " kh01", "KH02"], 2),
        (["KH09", "KH02", "KH09", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH02", "KH01"], 1),
        ([], 2),
    ]
    for ds_thu, nguong in bo_du_lieu_thu:
        ban_sao = list(ds_thu)
        kq_count = loyal_customers(ban_sao, nguong)
        kq_fast = loyal_customers_fast(ban_sao, nguong)
        print(f"Input={ds_thu}, min={nguong} | count={kq_count} | fast={kq_fast} | giữ nguyên input={ban_sao == ds_thu}")