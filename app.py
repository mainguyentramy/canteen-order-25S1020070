PHI_DONG_GOI = 1000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng


def them_vao_gio(ma_mon, so_luong):
    pass


def xem_gio_hang():
    pass


def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("Đặt món căn tin")
def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False

    mon_tim_thay = None
    for item in mon:
        if item["ma"] == ma_mon:
            mon_tim_thay = item
            break

    if mon_tim_thay is None:
        return False

    so_luong_hien_tai = gio_hang.get(ma_mon, 0)
    tong_moi = so_luong_hien_tai + so_luong

    if tong_moi > mon_tim_thay["con_lai"]:
        return False

    gio_hang[ma_mon] = tong_moi
    return True 
    def xem_gio_hang():
    if not gio_hang:
        return {
            "items": [],
            "tam_tinh": 0,
            "phi_dong_goi": 0,
            "tong_tien": 0,
        }

    bang_gia = {item["ma"]: item for item in mon}
    chi_tiet = []
    tam_tinh = 0

    for ma_mon, so_luong in gio_hang.items():
        if so_luong <= 0 or ma_mon not in bang_gia:
            continue
        thong_tin = bang_gia[ma_mon]
        thanh_tien = thong_tin["gia"] * so_luong
        tam_tinh += thanh_tien
        chi_tiet.append(
            {
                "ma": ma_mon,
                "ten": thong_tin["ten"],
                "gia": thong_tin["gia"],
                "so_luong": so_luong,
                "thanh_tien": thanh_tien,
            }
        )

    phi_dong_goi = PHI_DONG_GOI if chi_tiet else 0
    tong_tien = tam_tinh + phi_dong_goi

    return {
        "items": chi_tiet,
        "tam_tinh": tam_tinh,
        "phi_dong_goi": phi_dong_goi,
        "tong_tien": tong_tien,
    }
    def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    bang_gia = {item["ma"]: item for item in mon}
    tong_tien_mon = 0

    for ma_mon, so_luong in gio_hang.items():
        if ma_mon not in bang_gia or so_luong <= 0:
            return -1
        if so_luong > bang_gia[ma_mon]["con_lai"]:
            return -1
        tong_tien_mon += bang_gia[ma_mon]["gia"] * so_luong

    so_tien_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < so_tien_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        bang_gia[ma_mon]["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - so_tien_phai_tra