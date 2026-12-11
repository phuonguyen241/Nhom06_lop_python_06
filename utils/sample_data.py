# -*- coding: utf-8 -*-
"""
Tao va tong hop du lieu mau cho he thong quan ly tour
@author: baongan
"""

import sys
import json

from pathlib import Path
from copy import deepcopy

# Xac dinh thu muc goc cua du an
THU_MUC_GOC = Path(__file__).resolve().parents[1]

if str(THU_MUC_GOC) not in sys.path:
    sys.path.insert(0, str(THU_MUC_GOC))


# Import cac model hien co
from models.customer import KhachHang, DichVu
from models.user import TaiKhoan

from config import (
    ROLE_ADMIN,
    ROLE_USER,
    STATUS_PENDING,
    STATUS_CONFIRMED,
    STATUS_CANCELLED
)


# Duong dan thu muc du lieu
THU_MUC_DATA = THU_MUC_GOC / "data"



# Duong dan file du lieu chinh
FILE_DATA = THU_MUC_DATA / "data.json"

FILE_USERS = THU_MUC_DATA / "users.json"

# Ham doc du lieu JSON

# Du lieu tour va lich trinh cua Thi Phuong Uyen
DS_TOUR_MAU = [{'loai_tour': 'NoiDia',
  'ma_tour': 'ND01',
  'ten_tour': 'Đà Nẵng - Hội An - Bà Nà Hills',
  'diem_den': 'Đà Nẵng',
  'so_ngay': 3,
  'ngay_khoi_hanh': '2026-12-20',
  'gia_co_ban': 3200000.0,
  'so_cho_toi_da': 25,
  'so_cho_da_dat': 0,
  'ds_lich_trinh': [{'thu_tu_ngay': 1,
                     'tieu_de': 'Khởi hành Đà Nẵng - Bán đảo Sơn Trà',
                     'buoi_sang': 'Đón khách tại sân bay Đà Nẵng, nhận phòng '
                                  'khách sạn',
                     'buoi_chieu': 'Tham quan chùa Linh Ứng và bán đảo Sơn Trà',
                     'buoi_toi': 'Tự do tắm biển Mỹ Khê, thưởng thức hải sản'},
                    {'thu_tu_ngay': 2,
                     'tieu_de': 'Bà Nà Hills - Phố cổ Hội An',
                     'buoi_sang': 'Khám phá Cầu Vàng và khu du lịch Bà Nà '
                                  'Hills',
                     'buoi_chieu': 'Di chuyển vào phố cổ Hội An, tham quan '
                                   'Chùa Cầu',
                     'buoi_toi': 'Dạo phố đèn lồng, thả hoa đăng trên sông '
                                 'Hoài'},
                    {'thu_tu_ngay': 3,
                     'tieu_de': 'Sông Hàn - Chợ Hàn - Tiễn khách',
                     'buoi_sang': 'Tham quan cầu Sông Hàn và mua sắm tại chợ '
                                  'Hàn',
                     'buoi_chieu': 'Dạo mát ven sông Hàn, làm thủ tục trả '
                                   'phòng',
                     'buoi_toi': 'Tiễn đoàn ra sân bay, kết thúc chuyến đi'}],
  'phu_thu': 200000.0},
 {'loai_tour': 'QuocTe',
  'ma_tour': 'QT02',
  'ten_tour': 'Singapore - Gardens by the Bay - Đảo Sentosa',
  'diem_den': 'Singapore',
  'so_ngay': 3,
  'ngay_khoi_hanh': '2027-01-05',
  'gia_co_ban': 8900000.0,
  'so_cho_toi_da': 20,
  'so_cho_da_dat': 0,
  'ds_lich_trinh': [{'thu_tu_ngay': 1,
                     'tieu_de': 'TP.HCM - Singapore - Công viên Merlion',
                     'buoi_sang': 'Bay từ TP.HCM đến sân bay quốc tế Changi',
                     'buoi_chieu': 'Check-in tượng sư tử biển Merlion và nhà '
                                   'hát Esplanade',
                     'buoi_toi': 'Ngắm nhạc nước Spectra Light & Water Show '
                                 'tại Marina Bay'},
                    {'thu_tu_ngay': 2,
                     'tieu_de': 'Gardens by the Bay - Đảo Sentosa',
                     'buoi_sang': 'Tham quan khu vườn siêu cây Gardens by the '
                                  'Bay',
                     'buoi_chieu': 'Khám phá đảo nghỉ dưỡng Sentosa và thủy '
                                   'cung S.E.A Aquarium',
                     'buoi_toi': 'Tự do khám phá ẩm thực đường phố Chinatown'},
                    {'thu_tu_ngay': 3,
                     'tieu_de': 'Jewel Changi - Trở về TP.HCM',
                     'buoi_sang': 'Mua sắm tại đại lộ Orchard và tham quan '
                                  'thác nước Jewel Changi',
                     'buoi_chieu': 'Làm thủ tục chuyến bay về TP.HCM',
                     'buoi_toi': 'Kết thúc chuyến du lịch Singapore'}],
  'phi_visa': 1500000.0}]

# Du lieu diem den cua Thi Phuong Uyen
DS_DIEM_DEN_MAU = [{'tu_khoa': 'Đà Nẵng',
  'ten_dia_diem': 'Đà Nẵng',
  'dia_chi': 'Thành phố Đà Nẵng, Việt Nam',
  'toa_do': {'lat': 16.068, 'lon': 108.212},
  'nguon': 'OpenStreetMap Nominatim API'},
 {'tu_khoa': 'Singapore',
  'ten_dia_diem': 'Singapore',
  'dia_chi': 'Singapore',
  'toa_do': {'lat': 1.3521, 'lon': 103.8198},
  'nguon': 'OpenStreetMap Nominatim API'},
 {'tu_khoa': 'Đà Lạt, Việt Nam',
  'ten_dia_diem': 'Đà Lạt',
  'dia_chi': 'Đà Lạt, Thành phố Đà Lạt, Lâm Đồng, Việt Nam',
  'toa_do': {'lat': 11.94646, 'lon': 108.44193},
  'nguon': 'Open-Meteo Geocoding API'}]

# Du lieu phieu dat cua Yen Nhi
DS_PHIEU_DAT_MAU = [{'ma_dat_cho': 'PD01',
  'ma_khach_hang': 'KH001',
  'ma_tour': 'ND01',
  'ds_ma_dich_vu': ['DV001'],
  'so_luong_ve': 2,
  'ngay_dat': '2026-12-11',
  'tong_tien': None,
  'trang_thai': 'Chờ xác nhận'},
 {'ma_dat_cho': 'PD02',
  'ma_khach_hang': 'KH001',
  'ma_tour': 'QT02',
  'ds_ma_dich_vu': ['DV002'],
  'so_luong_ve': 1,
  'ngay_dat': '2026-12-11',
  'tong_tien': 10700000.0,
  'trang_thai': 'Đã xác nhận'},
 {'ma_dat_cho': 'PD03',
  'ma_khach_hang': 'KH001',
  'ma_tour': 'ND01',
  'ds_ma_dich_vu': [],
  'so_luong_ve': 1,
  'ngay_dat': '2026-12-11',
  'tong_tien': None,
  'trang_thai': 'Đã hủy'},
 {'ma_dat_cho': 'PD04',
  'ma_khach_hang': 'KH002',
  'ma_tour': 'QT02',
  'ds_ma_dich_vu': ['DV004', 'DV006'],
  'so_luong_ve': 1,
  'ngay_dat': '2026-12-11',
  'tong_tien': None,
  'trang_thai': 'Chờ xác nhận'},
 {'ma_dat_cho': 'PD05',
  'ma_khach_hang': 'KH002',
  'ma_tour': 'ND01',
  'ds_ma_dich_vu': ['DV005'],
  'so_luong_ve': 1,
  'ngay_dat': '2026-12-11',
  'tong_tien': 3600000.0,
  'trang_thai': 'Đã xác nhận'},
 {'ma_dat_cho': 'PD06',
  'ma_khach_hang': 'KH002',
  'ma_tour': 'QT02',
  'ds_ma_dich_vu': [],
  'so_luong_ve': 5,
  'ngay_dat': '2026-12-11',
  'tong_tien': 52000000.0,
  'trang_thai': 'Đã hủy'}]

def doc_json(duong_dan):

    if not duong_dan.is_file():

        raise FileNotFoundError(
            f"Không tìm thấy file: {duong_dan}"
        )

    try:

        with duong_dan.open(
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except json.JSONDecodeError as loi:

        raise ValueError(
            f"File JSON không hợp lệ: {duong_dan.name}"
        ) from loi

# Lay du lieu mau co san trong chuong trinh
def lay_du_lieu_nguon():

    ds_tour = deepcopy(DS_TOUR_MAU)

    ds_diem_den = deepcopy(DS_DIEM_DEN_MAU)

    ds_phieu_dat = deepcopy(DS_PHIEU_DAT_MAU)

    return ds_tour, ds_diem_den, ds_phieu_dat

# Tao danh sach khach hang mau
def tao_khach_hang_mau():

    ds_khach_hang = [
        KhachHang(
            "KH001",
            "Nguyễn Văn An",
            "0901234567",
            "an@example.com"
        ),

        KhachHang(
            "KH002",
            "Trần Thị Bình",
            "0912345678",
            "binh@example.com"
        ),

        KhachHang(
            "KH003",
            "Lê Minh Tuấn",
            "0923456789",
            "tuan@example.com"
        ),

        KhachHang(
            "KH004",
            "Phạm Ngọc Mai",
            "0934567890",
            "mai@example.com"
        ),

        KhachHang(
            "KH005",
            "Hoàng Đức Nam",
            "0945678901",
            "nam@example.com"
        ),

        KhachHang(
            "KH006",
            "Võ Thanh Hà",
            "0986789012",
            "ha@example.com"
        )
    ]

    return [
        khach_hang.to_dict()
        for khach_hang in ds_khach_hang
    ]

# Tao danh sach dich vu mau
def tao_dich_vu_mau():

    ds_dich_vu = [
        DichVu(
            "DV001",
            "Bảo hiểm du lịch",
            150000
        ),

        DichVu(
            "DV002",
            "Đưa đón sân bay",
            300000
        ),

        DichVu(
            "DV003",
            "Thuê xe tham quan",
            500000
        ),

        DichVu(
            "DV004",
            "Hướng dẫn viên du lịch",
            250000
        ),

        DichVu(
            "DV005",
            "Suất ăn bổ sung",
            200000
        ),

        DichVu(
            "DV006",
            "Vé tham quan",
            350000
        )
    ]

    return [
        dich_vu.to_dict()
        for dich_vu in ds_dich_vu
    ]

# Tao danh sach tai khoan mau
def tao_tai_khoan_mau():

    ds_tai_khoan = [
        TaiKhoan(
            "TK_ADMIN",
            "admin",
            "admin123",
            "Quản trị viên",
            ROLE_ADMIN,
            None
        ),

        TaiKhoan(
            "TK001",
            "user_test",
            "Test123456",
            "Nguyễn Văn An",
            ROLE_USER,
            "KH001"
        ),

        TaiKhoan(
            "TK002",
            "user_test_02",
            "Test123456",
            "Trần Thị Bình",
            ROLE_USER,
            "KH002"
        )
    ]

    return [
        tai_khoan.to_dict()
        for tai_khoan in ds_tai_khoan
    ]

# Tong hop du lieu mau cua cac thanh vien
def tong_hop_du_lieu():

    # Lay du lieu cua Thi Phuong Uyen va Nhi
    ds_tour, ds_diem_den, ds_phieu_dat = (
        lay_du_lieu_nguon()
    )

    # Tao du lieu khach hang va dich vu
    ds_khach_hang = tao_khach_hang_mau()

    ds_dich_vu = tao_dich_vu_mau()

    # Tao danh sach tai khoan demo
    ds_tai_khoan = tao_tai_khoan_mau()

    # Tong hop du lieu nghiep vu
    du_lieu = {
        "tours": ds_tour,
        "customers": ds_khach_hang,
        "services": ds_dich_vu,
        "bookings": ds_phieu_dat,
        "destinations": ds_diem_den
    }

    return du_lieu, ds_tai_khoan

# Dong bo so cho da dat theo phieu xac nhan
def dong_bo_so_cho_da_dat(du_lieu):

    ds_tour = du_lieu["tours"]
    ds_phieu_dat = du_lieu["bookings"]

    # Khoi tao so cho da dat cua tung tour
    so_cho_da_dat = {
        tour["ma_tour"]: 0
        for tour in ds_tour
    }

    # Duyet danh sach phieu dat
    for phieu in ds_phieu_dat:

        ma_tour = phieu["ma_tour"]

        # Kiem tra tour co ton tai khong
        if ma_tour not in so_cho_da_dat:

            raise ValueError(
                f"Mã tour không tồn tại: {ma_tour}"
            )

        so_luong_ve = phieu["so_luong_ve"]

        # Kiem tra so luong ve hop le
        if (
            type(so_luong_ve) is not int
            or so_luong_ve <= 0
        ):

            raise ValueError(
                f"Số lượng vé không hợp lệ: "
                f'{phieu["ma_dat_cho"]}'
            )

        # Chi tinh phieu da xac nhan
        if phieu["trang_thai"] == STATUS_CONFIRMED:

            so_cho_da_dat[ma_tour] += so_luong_ve

    # Kiem tra suc chua cua cac tour
    for tour in ds_tour:

        ma_tour = tour["ma_tour"]

        if (
            so_cho_da_dat[ma_tour]
            > tour["so_cho_toi_da"]
        ):

            raise ValueError(
                f"Tour {ma_tour} vượt quá sức chứa"
            )

    # Cap nhat lai so cho da dat
    for tour in ds_tour:

        tour["so_cho_da_dat"] = (
            so_cho_da_dat[tour["ma_tour"]]
        )

    return du_lieu

# Kiem tra ma trung trong danh sach
def kiem_tra_ma_trung(danh_sach, truong_ma):

    ds_ma = [
        doi_tuong[truong_ma]
        for doi_tuong in danh_sach
    ]

    if len(ds_ma) != len(set(ds_ma)):

        raise ValueError(
            f"Phát hiện dữ liệu trùng: {truong_ma}"
        )

    return set(ds_ma)

# Kiem tra tinh nhat quan du lieu
def kiem_tra_lien_ket(du_lieu, ds_users):

    # Kiem tra cac ma khong duoc trung
    ma_tour = kiem_tra_ma_trung(
        du_lieu["tours"], "ma_tour"
    )

    ma_khach_hang = kiem_tra_ma_trung(
        du_lieu["customers"], "ma_kh"
    )

    ma_dich_vu = kiem_tra_ma_trung(
        du_lieu["services"], "ma_dv"
    )

    kiem_tra_ma_trung(
        du_lieu["bookings"], "ma_dat_cho"
    )

    kiem_tra_ma_trung(
        ds_users, "ma_tai_khoan"
    )

    kiem_tra_ma_trung(
        ds_users, "ten_dang_nhap"
    )

    # Kiem tra lien ket tai khoan
    for tk in ds_users:

        if tk["vai_tro"] == ROLE_USER:

            if tk["ma_khach_hang"] not in ma_khach_hang:

                raise ValueError(
                    f'User {tk["ten_dang_nhap"]} '
                    "không có khách hàng hợp lệ"
                )

        elif tk["vai_tro"] == ROLE_ADMIN:

            if tk["ma_khach_hang"] is not None:

                raise ValueError(
                    "Admin không được liên kết khách hàng"
                )

        else:

            raise ValueError(
                "Vai trò tài khoản không hợp lệ"
            )

    # Kiem tra lien ket phieu dat
    for phieu in du_lieu["bookings"]:

        ma_phieu = phieu["ma_dat_cho"]

        if phieu["ma_khach_hang"] not in ma_khach_hang:

            raise ValueError(
                f"Phiếu {ma_phieu} sai mã khách hàng"
            )

        if phieu["ma_tour"] not in ma_tour:

            raise ValueError(
                f"Phiếu {ma_phieu} sai mã tour"
            )

        for ma_dv in phieu["ds_ma_dich_vu"]:

            if ma_dv not in ma_dich_vu:

                raise ValueError(
                    f"Phiếu {ma_phieu} sai mã dịch vụ"
                )

        if phieu["trang_thai"] not in [
            STATUS_PENDING,
            STATUS_CONFIRMED,
            STATUS_CANCELLED
        ]:

            raise ValueError(
                f"Phiếu {ma_phieu} sai trạng thái"
            )

    return True

# Kiem tra tong tien va doanh thu
def kiem_tra_tong_tien(du_lieu):

    # Tao bang tra cuu tour
    ds_tour = {
        tour["ma_tour"]: tour
        for tour in du_lieu["tours"]
    }

    # Tao bang tra cuu dich vu
    ds_dich_vu = {
        dv["ma_dv"]: dv
        for dv in du_lieu["services"]
    }

    doanh_thu = 0

    # Duyet tung phieu dat
    for phieu in du_lieu["bookings"]:

        tour = ds_tour[phieu["ma_tour"]]

        # Tinh gia ve theo loai tour
        if tour["loai_tour"] == "NoiDia":

            gia_ve = (
                tour["gia_co_ban"]
                + tour["phu_thu"]
            )

        elif tour["loai_tour"] == "QuocTe":

            gia_ve = (
                tour["gia_co_ban"]
                + tour["phi_visa"]
            )

        else:

            raise ValueError(
                "Loại tour không hợp lệ"
            )

        # Tinh tong phi dich vu
        tong_phi_dich_vu = sum(
            ds_dich_vu[ma_dv]["don_gia"]
            for ma_dv in phieu["ds_ma_dich_vu"]
        )

        # Tinh tong tien du kien
        tong_tien = (
            gia_ve + tong_phi_dich_vu
        ) * phieu["so_luong_ve"]

        # Lay tong tien da luu
        tong_tien_luu = phieu["tong_tien"]

        # Phieu xac nhan phai co tong tien
        if (
            phieu["trang_thai"] == STATUS_CONFIRMED
            and tong_tien_luu is None
        ):

            raise ValueError(
                f'Phiếu {phieu["ma_dat_cho"]} '
                "chưa có tổng tiền"
            )

        # Doi chieu tong tien da luu
        if tong_tien_luu is not None:

            if abs(tong_tien_luu - tong_tien) > 0.01:

                raise ValueError(
                    f'Phiếu {phieu["ma_dat_cho"]} '
                    "có tổng tiền không khớp"
                )

        # Chi tinh doanh thu phieu xac nhan
        if phieu["trang_thai"] == STATUS_CONFIRMED:

            doanh_thu += tong_tien_luu

        # In ket qua doi chieu
        print(
            phieu["ma_dat_cho"],
            "-",
            f"{tong_tien:,.0f} VND",
            "-",
            phieu["trang_thai"]
        )

    return doanh_thu

# Kiem tra tai khoan va mat khau demo
def kiem_tra_tai_khoan_mau(ds_users):

    mat_khau_mau = {
        "admin": "admin123",
        "user_test": "Test123456",
        "user_test_02": "Test123456"
    }

    # Kiem tra du ba tai khoan demo
    ds_ten = {
        tk["ten_dang_nhap"]
        for tk in ds_users
    }

    if ds_ten != set(mat_khau_mau):

        raise ValueError(
            "Danh sách tài khoản demo không đúng"
        )

    for du_lieu_tk in ds_users:

        # Khoi phuc doi tuong tu dictionary
        tai_khoan = TaiKhoan.tu_dict(du_lieu_tk)

        ten_dang_nhap = tai_khoan.ten_dang_nhap

        mat_khau = mat_khau_mau[ten_dang_nhap]

        # Kiem tra mat khau dung
        mat_khau_dung = tai_khoan.kiem_tra_mat_khau(
            mat_khau
        )

        # Kiem tra mat khau sai
        mat_khau_sai = tai_khoan.kiem_tra_mat_khau(
            "SaiMatKhau123"
        )

        # Kiem tra khong luu mat khau goc
        khong_luu_mat_khau_goc = (
            "mat_khau" not in du_lieu_tk
            and mat_khau not in json.dumps(du_lieu_tk)
        )

        print("\nTai khoan:", ten_dang_nhap)

        print(
            "Mat khau dung:",
            mat_khau_dung
        )

        print(
            "Tu choi mat khau sai:",
            not mat_khau_sai
        )

        print(
            "Khong luu mat khau goc:",
            khong_luu_mat_khau_goc
        )

        if not (
            mat_khau_dung
            and not mat_khau_sai
            and khong_luu_mat_khau_goc
        ):

            raise ValueError(
                f"Tài khoản {ten_dang_nhap} "
                "không vượt qua kiểm thử"
            )

    return True

# Ham ghi du lieu JSON
def ghi_json(duong_dan, du_lieu):

    file_tam = duong_dan.with_suffix(".json.tmp")

    try:

        with file_tam.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                du_lieu,
                file,
                ensure_ascii=False,
                indent=4,
                allow_nan=False
            )

        # Thay the file sau khi ghi thanh cong
        file_tam.replace(duong_dan)

    finally:

        if file_tam.exists():

            file_tam.unlink()
            
# Xuat bo du lieu mau
def xuat_du_lieu_mau(du_lieu, ds_users):

    # Kiem tra lai du lieu truoc khi ghi
    kiem_tra_lien_ket(du_lieu, ds_users)

    dong_bo_so_cho_da_dat(du_lieu)

    kiem_tra_tong_tien(du_lieu)

    kiem_tra_tai_khoan_mau(ds_users)

    # Luu noi dung cu trong bo nho
    data_cu = FILE_DATA.read_bytes()

    users_cu = FILE_USERS.read_bytes()

    # Ghi du lieu vao hai file JSON
    try:

        ghi_json(FILE_DATA, du_lieu)

        ghi_json(FILE_USERS, ds_users)

    except Exception:

        # Khoi phuc du lieu neu ghi that bai
        FILE_DATA.write_bytes(data_cu)

        FILE_USERS.write_bytes(users_cu)

        raise

    print("\n=== XUAT DU LIEU THANH CONG ===")

    print("Da luu:", FILE_DATA)

    print("Da luu:", FILE_USERS)

    return True

# Chay cong cu tao lai du lieu mau
if __name__ == "__main__":

    print("=== CONG CU TAO DU LIEU MAU ===")

    print(
        "Canh bao: Thao tac nay se ghi de "
        "data.json va users.json."
    )

    xac_nhan = input(
        "Nhap YES de tiep tuc: "
    ).strip()

    if xac_nhan == "YES":

        try:

            # Tong hop du lieu mau
            du_lieu, ds_users = tong_hop_du_lieu()

            # Xuat du lieu
            xuat_du_lieu_mau(
                du_lieu,
                ds_users
            )

            print("\n=== THONG KE DU LIEU ===")

            for ten, danh_sach in du_lieu.items():

                print(ten, ":", len(danh_sach))

            print("users :", len(ds_users))

            print("\nHoan thanh tao du lieu mau.")

        except Exception as loi:

            print("Loi khi tao du lieu mau:", loi)

    else:

        print("Da huy thao tac ghi du lieu.")