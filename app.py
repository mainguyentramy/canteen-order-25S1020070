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