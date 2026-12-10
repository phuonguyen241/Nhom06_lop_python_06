# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:05:04 2026

@author: baongan
"""


import tkinter as tk
from tkinter import ttk, messagebox

from models.customer import KhachHang

# Mau sac theo quy chuan nhom
MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


class GiaoDienKhachHang(tk.Frame):

    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan):

        super().__init__(parent, bg=MAU_NEN)

        # Su dung doi tuong quan ly dung chung
        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan

        # Luu ma khach hang dang duoc chon
        self.ma_khach_hang_dang_chon = None

        # Kiem tra quyen truoc khi hien thi giao dien
        if not self.kiem_tra_quyen_admin():

            tk.Label(
                self,
                text="Bạn không có quyền truy cập giao diện này.",
                font=("Arial", 16, "bold"),
                bg=MAU_NEN,
                fg=MAU_XOA
            ).pack(pady=100)

            return

        # Tao giao dien khi co quyen Admin
        self.tao_giao_dien()
        
    def tao_giao_dien(self):

        # Tieu de giao dien
        tk.Label(
            self,
            text="QUẢN LÝ KHÁCH HÀNG",
            font=("Arial", 24, "bold"),
            bg=MAU_NEN,
            fg=MAU_CHU_DAO
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            self,
            text="Quản lý thông tin khách hàng của hệ thống Travel Tour",
            font=("Arial", 11),
            bg=MAU_NEN,
            fg=MAU_CHU
        ).pack(anchor="w", padx=20, pady=(0, 15))

        # Khung thong tin khach hang
        khung_form = tk.LabelFrame(
            self,
            text="Thông tin khách hàng",
            font=("Arial", 13, "bold"),
            bg=MAU_TRANG,
            fg=MAU_CHU_DAO,
            padx=15,
            pady=15
        )

        khung_form.pack(
            fill="x", padx=20, pady=(0, 15)
        )

        khung_form.columnconfigure(1, weight=1)
        khung_form.columnconfigure(3, weight=1)

        # Khai bao cac bien nhap lieu
        self.ma_kh = tk.StringVar(master=self)
        self.ho_ten = tk.StringVar(master=self)
        self.sdt = tk.StringVar(master=self)
        self.email = tk.StringVar(master=self)

        # Ma khach hang
        tk.Label(
            khung_form,
            text="Mã khách hàng:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=0, column=0, sticky="w", pady=10)

        self.entry_ma_kh = ttk.Entry(
            khung_form,
            textvariable=self.ma_kh,
            font=("Arial", 11),
            state="readonly"
        )

        self.entry_ma_kh.grid(
            row=0, column=1,
            sticky="ew", padx=(10, 20), ipady=5
        )

        # Ho va ten
        tk.Label(
            khung_form,
            text="Họ và tên:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=0, column=2, sticky="w", pady=10)

        self.entry_ho_ten = ttk.Entry(
            khung_form,
            textvariable=self.ho_ten,
            font=("Arial", 11)
        )

        self.entry_ho_ten.grid(
            row=0, column=3,
            sticky="ew", padx=10, ipady=5
        )

        # So dien thoai
        tk.Label(
            khung_form,
            text="Số điện thoại:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=1, column=0, sticky="w", pady=10)

        self.entry_sdt = ttk.Entry(
            khung_form,
            textvariable=self.sdt,
            font=("Arial", 11)
        )

        self.entry_sdt.grid(
            row=1, column=1,
            sticky="ew", padx=(10, 20), ipady=5
        )

        # Email
        tk.Label(
            khung_form,
            text="Email:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=1, column=2, sticky="w", pady=10)

        self.entry_email = ttk.Entry(
            khung_form,
            textvariable=self.email,
            font=("Arial", 11)
        )

        self.entry_email.grid(
            row=1, column=3,
            sticky="ew", padx=10, ipady=5
        )
        # Khung chua cac nut chuc nang
        khung_nut = tk.Frame(
            khung_form, bg=MAU_TRANG
        )

        khung_nut.grid(
            row=2, column=0, columnspan=4,
            pady=(15, 5)
        )

        # Nut Them khach hang
        tk.Button(
            khung_nut,
            text="Thêm",
            font=("Arial", 11, "bold"),
            bg=MAU_CHU_DAO,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.them_khach_hang
        ).pack(side="left", padx=6, ipady=5)

        # Nut Sua khach hang
        tk.Button(
            khung_nut,
            text="Sửa",
            font=("Arial", 11, "bold"),
            bg=MAU_PHU,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.sua_khach_hang
        ).pack(side="left", padx=6, ipady=5)

        # Nut Xoa khach hang
        tk.Button(
            khung_nut,
            text="Xóa",
            font=("Arial", 11, "bold"),
            bg=MAU_XOA,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.xoa_khach_hang
        ).pack(side="left", padx=6, ipady=5)

        # Nut Nhap lai
        tk.Button(
            khung_nut,
            text="Nhập lại",
            font=("Arial", 11, "bold"),
            bg=MAU_NHAP_LAI,
            fg=MAU_CHU,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.nhap_lai
        ).pack(side="left", padx=6, ipady=5)
        
        # Khung danh sach khach hang
        khung_danh_sach = tk.LabelFrame(
            self,
            text="Danh sách khách hàng",
            font=("Arial", 13, "bold"),
            bg=MAU_TRANG,
            fg=MAU_CHU_DAO,
            padx=15,
            pady=10
        )

        khung_danh_sach.pack(
            fill="both", expand=True,
            padx=20, pady=(0, 20)
        )

        # Khung tim kiem
        khung_tim_kiem = tk.Frame(
            khung_danh_sach, bg=MAU_TRANG
        )

        khung_tim_kiem.pack(
            fill="x", pady=(0, 12)
        )

        tk.Label(
            khung_tim_kiem,
            text="Tìm kiếm:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).pack(side="left", padx=(0, 10))

        self.tu_khoa = tk.StringVar(master=self)

        self.entry_tim_kiem = ttk.Entry(
            khung_tim_kiem,
            textvariable=self.tu_khoa,
            font=("Arial", 11)
        )

        self.entry_tim_kiem.pack(
            side="left", fill="x",
            expand=True, ipady=5
        )

        tk.Button(
            khung_tim_kiem,
            text="Tìm kiếm",
            font=("Arial", 11, "bold"),
            bg=MAU_CHU_DAO,
            fg=MAU_TRANG,
            relief="flat",
            width=11,
            cursor="hand2",
            command=self.tim_kiem
        ).pack(side="left", padx=8, ipady=4)

        tk.Button(
            khung_tim_kiem,
            text="Tất cả",
            font=("Arial", 11),
            bg=MAU_NHAP_LAI,
            fg=MAU_CHU,
            relief="flat",
            width=10,
            cursor="hand2",
            command=self.hien_thi_tat_ca
        ).pack(side="left", ipady=4)

        # Ho tro phim Enter de tim kiem
        self.entry_tim_kiem.bind(
            "<Return>", lambda event: self.tim_kiem()
        )
        
        # Khung chua bang du lieu
        khung_bang = tk.Frame(
            khung_danh_sach, bg=MAU_TRANG
        )

        khung_bang.pack(
            fill="both", expand=True
        )

        # Dinh dang Treeview
        style = ttk.Style(master=self)

        style.configure(
            "KhachHang.Treeview",
            font=("Arial", 11),
            rowheight=32
        )

        style.configure(
            "KhachHang.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background=MAU_CHU_DAO,
            foreground=MAU_CHU
        )

        style.map(
            "KhachHang.Treeview",
            background=[("selected", MAU_PHU)],
            foreground=[("selected", MAU_TRANG)]
        )

        # Khai bao cac cot
        cot = (
            "ma_kh", "ho_ten", "sdt", "email"
        )

        self.tree = ttk.Treeview(
            khung_bang,
            columns=cot,
            show="headings",
            selectmode="browse",
            style="KhachHang.Treeview",
            height=6
        )

        # Tieu de cac cot
        self.tree.heading(
            "ma_kh", text="Mã khách hàng"
        )

        self.tree.heading(
            "ho_ten", text="Họ và tên"
        )

        self.tree.heading(
            "sdt", text="Số điện thoại"
        )

        self.tree.heading(
            "email", text="Email"
        )

        # Kich thuoc cac cot
        self.tree.column(
            "ma_kh", width=130, anchor="center"
        )

        self.tree.column(
            "ho_ten", width=220, anchor="w"
        )

        self.tree.column(
            "sdt", width=150, anchor="center"
        )

        self.tree.column(
            "email", width=260, anchor="w"
        )

        # Thanh cuon doc
        thanh_cuon = ttk.Scrollbar(
            khung_bang,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=thanh_cuon.set
        )

        thanh_cuon.pack(
            side="right", fill="y"
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Mau nen xen ke giua cac dong
        self.tree.tag_configure(
            "chan", background="#F1F5F9"
        )

        self.tree.tag_configure(
            "le", background="#FFFFFF"
        )

        # Su kien chon khach hang
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.chon_dong
        )

        # Hien thi tong so khach hang
        self.lbl_tong_so = tk.Label(
            khung_danh_sach,
            text="Tổng số khách hàng: 0",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        )

        self.lbl_tong_so.pack(
            side="bottom",
            anchor="w", pady=(10, 0),
            before=khung_bang
        )
        self.hien_thi_danh_sach()
        
    def hien_thi_danh_sach(self, danh_sach=None):

        # Xoa du lieu cu trong bang
        for dong in self.tree.get_children():
            self.tree.delete(dong)

        # Lay danh sach khach hang tu manager
        if danh_sach is None:
            danh_sach = self.quan_ly_tour.ds_khach_hang

        # Dua du lieu vao Treeview
        for i, kh in enumerate(danh_sach):

            the_mau = "chan" if i % 2 == 0 else "le"

            self.tree.insert(
                "",
                tk.END,
                values=(
                    kh.ma_kh,
                    kh.ho_ten,
                    kh.sdt,
                    kh.email
                ),
                tags=(the_mau,)
            )

        # Cap nhat tong so khach hang
        self.lbl_tong_so.config(
            text=f"Tổng số khách hàng: {len(danh_sach)}"
        )
    def chon_dong(self, event=None):

        dong_chon = self.tree.selection()

        if not dong_chon:
            return

        du_lieu = self.tree.item(
            dong_chon[0], "values"
        )

        # Luu ma khach hang dang chon
        self.ma_khach_hang_dang_chon = du_lieu[0]

        # Dua thong tin len form
        self.ma_kh.set(du_lieu[0])
        self.ho_ten.set(du_lieu[1])
        self.sdt.set(du_lieu[2])
        self.email.set(du_lieu[3])
        
    def nhap_lai(self):

        # Xoa thong tin tren form
        self.ma_kh.set("")
        self.ho_ten.set("")
        self.sdt.set("")
        self.email.set("")

        # Bo chon khach hang
        self.ma_khach_hang_dang_chon = None

        for dong in self.tree.selection():
            self.tree.selection_remove(dong)

        # Dua con tro ve o ho ten
        self.entry_ho_ten.focus_set()
    
    def tim_kiem(self):

        # Lay tu khoa tim kiem
        tu_khoa = self.tu_khoa.get().strip().lower()

        # Danh sach ket qua
        ket_qua = []

        for kh in self.quan_ly_tour.ds_khach_hang:

            if (
                tu_khoa in kh.ma_kh.lower()
                or tu_khoa in kh.ho_ten.lower()
                or tu_khoa in kh.sdt.lower()
                or tu_khoa in kh.email.lower()
            ):
                ket_qua.append(kh)

        # Xoa lua chon cu
        self.nhap_lai()

        # Hien thi ket qua tim kiem
        self.hien_thi_danh_sach(ket_qua)

        # Thong bao neu khong tim thay
        if not ket_qua:
            messagebox.showinfo(
                "Thông báo",
                "Không tìm thấy khách hàng phù hợp."
            )
            
    def hien_thi_tat_ca(self):

        # Xoa tu khoa tim kiem
        self.tu_khoa.set("")

        # Xoa thong tin dang chon
        self.nhap_lai()

        # Hien thi lai toan bo danh sach
        self.hien_thi_danh_sach()
    def kiem_tra_quyen_admin(self):

        # Kiem tra trang thai dang nhap
        if not self.quan_ly_tai_khoan.da_dang_nhap():

            messagebox.showwarning(
                "Cảnh báo",
                "Bạn chưa đăng nhập."
            )

            return False

        # Kiem tra vai tro Admin
        if not self.quan_ly_tai_khoan.la_admin():

            messagebox.showwarning(
                "Từ chối truy cập",
                "Bạn không có quyền quản lý khách hàng."
            )

            return False

        return True
    def them_khach_hang(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Lay thong tin tu form
        ho_ten = self.ho_ten.get().strip()
        sdt = self.sdt.get().strip()
        email = self.email.get().strip()

        # Kiem tra thong tin bo trong
        if not all([ho_ten, sdt, email]):
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng nhập đầy đủ thông tin khách hàng."
            )
            return

        try:
            # Tu dong sinh ma khach hang
            ma_kh = self.quan_ly_tour.tao_ma_khach_hang()
    
            # Khoi tao doi tuong khach hang
            khach_hang = KhachHang(
                ma_kh, ho_ten, sdt, email
            )
    
            # Them khach hang thong qua manager
            ket_qua = self.quan_ly_tour.them_khach_hang(
                khach_hang
            )

            if ket_qua:
                self.hien_thi_tat_ca()

                messagebox.showinfo(
                    "Thông báo",
                    f"Thêm khách hàng {ma_kh} thành công!"
                )

            else:
                messagebox.showerror(
                    "Lỗi",
                    "Không thể thêm khách hàng."
                )

        except Exception as loi:
            messagebox.showerror(
                "Thêm khách hàng thất bại",
                str(loi)
            )
    def sua_khach_hang(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Kiem tra khach hang dang chon
        if self.ma_khach_hang_dang_chon is None:
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng chọn khách hàng cần sửa."
            )
            return

        ma_kh = self.ma_khach_hang_dang_chon
        ho_ten = self.ho_ten.get().strip()
        sdt = self.sdt.get().strip()
        email = self.email.get().strip()

        # Kiem tra thong tin bo trong
        if not all([ho_ten, sdt, email]):
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng nhập đầy đủ thông tin."
            )
            return

        try:
            KhachHang(ma_kh, ho_ten, sdt, email)
            ket_qua = self.quan_ly_tour.sua_khach_hang(
                ma_kh,
                ho_ten,
                sdt,
                email
            )

            if ket_qua:
                self.hien_thi_tat_ca()

                messagebox.showinfo(
                    "Thông báo",
                    "Cập nhật khách hàng thành công!"
                )

            else:
                messagebox.showerror(
                    "Lỗi",
                    "Không thể cập nhật khách hàng."
                )

        except Exception as loi:
            messagebox.showerror(
                "Cập nhật thất bại",
                str(loi)
            )
            
    def xoa_khach_hang(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Kiem tra khach hang dang chon
        if self.ma_khach_hang_dang_chon is None:
            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng chọn khách hàng cần xóa."
            )
            return

        ma_kh = self.ma_khach_hang_dang_chon

        # Xac nhan truoc khi xoa
        xac_nhan = messagebox.askyesno(
            "Xác nhận xóa",
            f"Bạn có chắc chắn muốn xóa khách hàng {ma_kh}?"
        )

        if not xac_nhan:
            return

        try:
            ket_qua = self.quan_ly_tour.xoa_khach_hang(
                ma_kh,
                self.quan_ly_tai_khoan
            )

            if ket_qua:
                self.hien_thi_tat_ca()

                messagebox.showinfo(
                    "Thông báo",
                    "Xóa khách hàng thành công!"
                )

            else:
                messagebox.showerror(
                    "Không thể xóa",
                    "Không thể xóa khách hàng. "
                    "Vui lòng kiểm tra dữ liệu và các liên kết."
                )

        except Exception as loi:
            messagebox.showerror(
                "Xóa khách hàng thất bại",
                str(loi)
            )

# Kiem thu giao dien doc lap
if __name__ == "__main__":

    import sys
    import tempfile
    import json

    from pathlib import Path
    from unittest.mock import patch

    thu_muc_goc = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(thu_muc_goc))

    from controllers.tour_manager import QuanLyTour
    from models.user import QuanLyTaiKhoan
    import models.user as module_user

    with tempfile.TemporaryDirectory() as thu_muc_test:

        file_data = Path(thu_muc_test) / "data.json"
        file_users = Path(thu_muc_test) / "users.json"

        du_lieu_mau = {
            "tours": [],
            "customers": [],
            "services": [],
            "bookings": [],
            "destinations": []
        }

        file_data.write_text(
            json.dumps(du_lieu_mau),
            encoding="utf-8"
        )

        file_users.write_text("[]", encoding="utf-8")

        with patch.object(
            module_user, "USERS_FILE", str(file_users)
        ):

            # Khoi tao manager
            quan_ly_tour = QuanLyTour(str(file_data))
            quan_ly_tai_khoan = QuanLyTaiKhoan()

            # Tao va dang nhap Admin kiem thu
            quan_ly_tai_khoan.tao_admin_mau()

            if not quan_ly_tai_khoan.dang_nhap(
                "admin", "admin123"
            ):
                raise RuntimeError("Dang nhap Admin that bai")

            # Tao khach hang mau
            ds_mau = [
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
                    "Lê Văn Cường",
                    "0987654321",
                    "cuong@example.com"
                )
            ]

            for kh in ds_mau:
                if not quan_ly_tour.them_khach_hang(kh):
                    raise RuntimeError("Khong the tao du lieu mau")
            
            # Tao tai khoan User lien ket voi KH001
            quan_ly_tai_khoan.dang_ky(
                "TK001",
                "user_test",
                "Test123456",
                "Nguyễn Văn An",
                "KH001"
            )
            
            # Import lop Tour va PhieuDatTour
            from models.tour import TourNoiDia
            from models.booking import PhieuDatTour
            
            # Tao tour mau de kiem thu
            tour_mau = TourNoiDia(
                ma_tour="T001",
                ten_tour="Tour Da Lat",
                diem_den="Da Lat",
                so_ngay=3,
                ngay_khoi_hanh="25/12/2026",
                gia_co_ban=2500000,
                so_cho_toi_da=30,
                phu_thu=100000
            )
            
            if not quan_ly_tour.them_tour(tour_mau):
                raise RuntimeError("Khong the tao tour mau")
            
            # Lay khach hang KH002
            khach_hang_mau = (
                quan_ly_tour.lay_khach_hang_theo_ma("KH002")
            )
            
            # Tao phieu dat tour lien ket voi KH002
            phieu_mau = PhieuDatTour(
                ma_dat_cho="PD001",
                khach_hang=khach_hang_mau,
                tour=tour_mau,
                so_luong_ve=2,
                ds_dich_vu=[]
            )
            
            if not quan_ly_tour.them_phieu_dat(phieu_mau):
                raise RuntimeError("Khong the tao phieu dat mau")
            
            print("Tao tour mau thanh cong")
            print("Tao phieu dat PD001 thanh cong")
            print("Khach hang lien ket:",
                  phieu_mau.khach_hang.ma_kh)
            
            
           
            # Tao cua so kiem thu
            root = tk.Tk()
            root.title("TRAVEL TOUR - Kiểm thử khách hàng")
            root.geometry("970x700")
            root.configure(bg=MAU_NEN)

            giao_dien = GiaoDienKhachHang(
                root,
                quan_ly_tour,
                quan_ly_tai_khoan
            )

            giao_dien.pack(
                fill="both", expand=True
            )

            root.mainloop()
            
            # Kiem tra du lieu sau khi thao tac
            print("\n=== KIEM TRA DU LIEU JSON ===")
            
            du_lieu_da_luu = json.loads(
                file_data.read_text(encoding="utf-8")
            )
            
            print(json.dumps(
                du_lieu_da_luu["customers"],
                ensure_ascii=False,
                indent=4
            ))
            
            # Khoi tao manager moi de doc lai du lieu
            ql_doc_lai = QuanLyTour(str(file_data))
            
            print("\n=== DU LIEU DOC LAI ===")
            
            for kh in ql_doc_lai.ds_khach_hang:
                print(
                    kh.ma_kh,
                    kh.ho_ten,
                    kh.sdt,
                    kh.email
                )
            
            print(
                "Tong so khach hang:",
                len(ql_doc_lai.ds_khach_hang)
            )
            
            # Kiem thu Rollback khi luu that bai
            print("\n=== KIEM THU ROLLBACK ===")
            
            du_lieu_truoc = file_data.read_bytes()
            
            ds_truoc = [
                kh.to_dict()
                for kh in ql_doc_lai.ds_khach_hang
            ]
            
            kh_test = KhachHang(
                "KH999",
                "Khach hang Rollback",
                "0909876543",
                "rollback@example.com"
            )
            
            # Gia lap ham luu tra ve False
            with patch.object(
                ql_doc_lai,
                "luu_du_lieu",
                return_value=False
            ):
            
                # Kiem thu them
                ket_qua_them = ql_doc_lai.them_khach_hang(
                    kh_test
                )
            
                # Kiem thu sua
                ket_qua_sua = ql_doc_lai.sua_khach_hang(
                    "KH003",
                    "Ten da thay doi",
                    "0909876543",
                    "sua@example.com"
                )
            
                # Kiem thu xoa
                ket_qua_xoa = ql_doc_lai.xoa_khach_hang(
                    "KH003",
                    quan_ly_tai_khoan
                )
            
            ds_sau = [
                kh.to_dict()
                for kh in ql_doc_lai.ds_khach_hang
            ]
            
            print("Them that bai:", not ket_qua_them)
            print("Sua that bai:", not ket_qua_sua)
            print("Xoa that bai:", not ket_qua_xoa)
            
            print(
                "Du lieu bo nho giu nguyen:",
                ds_truoc == ds_sau
            )
            
            print(
                "File JSON giu nguyen:",
                du_lieu_truoc == file_data.read_bytes()
            )
            
            print(
                "Tong so khach hang:",
                len(ql_doc_lai.ds_khach_hang)
            )
            
            # Kiem thu Rollback khi phat sinh OSError
            print("\n=== KIEM THU OSERROR ===")
            
            cac_thao_tac = [
                (
                    "Them",
                    lambda ql: ql.them_khach_hang(
                        kh_test
                    )
                ),
                (
                    "Sua",
                    lambda ql: ql.sua_khach_hang(
                        "KH003",
                        "Ten da thay doi",
                        "0909876543",
                        "sua@example.com"
                    )
                ),
                (
                    "Xoa",
                    lambda ql: ql.xoa_khach_hang(
                        "KH003",
                        quan_ly_tai_khoan
                    )
                )
            ]
            
            for ten, thao_tac in cac_thao_tac:
            
                # Doc lai du lieu cho tung lan kiem thu
                ql_loi = QuanLyTour(str(file_data))
            
                ds_truoc_loi = [
                    kh.to_dict()
                    for kh in ql_loi.ds_khach_hang
                ]
            
                file_truoc_loi = file_data.read_bytes()
            
                print("\n--- KIEM THU", ten, "---")
            
                with patch.object(
                    ql_loi,
                    "luu_du_lieu",
                    side_effect=OSError("Gia lap loi ghi file")
                ):
            
                    try:
                        ket_qua = thao_tac(ql_loi)
                        print("Ket qua:", ket_qua)
            
                    except Exception as loi:
                        print("Da bat loi:", str(loi))
            
                ds_sau_loi = [
                    kh.to_dict()
                    for kh in ql_loi.ds_khach_hang
                ]
            
                print(
                    "Bo nho giu nguyen:",
                    ds_truoc_loi == ds_sau_loi
                )
            
                print(
                    "File JSON giu nguyen:",
                    file_truoc_loi == file_data.read_bytes()
                )
            
                print(
                    "Tong so khach hang:",
                    len(ql_loi.ds_khach_hang)
                )