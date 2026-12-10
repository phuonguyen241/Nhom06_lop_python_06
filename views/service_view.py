# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:05:27 2026

@author: baongan
"""


import tkinter as tk
from tkinter import ttk, messagebox

from models.customer import DichVu


# Mau sac theo quy chuan nhom
MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


class GiaoDienDichVu(tk.Frame):

    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan):

        super().__init__(parent, bg=MAU_NEN)

        # Su dung manager dung chung
        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan

        # Luu ma dich vu dang duoc chon
        self.ma_dich_vu_dang_chon = None

        # Kiem tra quyen truy cap
        if not self.kiem_tra_quyen_admin():

            tk.Label(
                self,
                text="Bạn không có quyền truy cập giao diện này.",
                font=("Arial", 16, "bold"),
                bg=MAU_NEN,
                fg=MAU_XOA
            ).pack(pady=100)

            return

        self.tao_giao_dien()

    def kiem_tra_quyen_admin(self):

        if not self.quan_ly_tai_khoan.da_dang_nhap():

            messagebox.showwarning(
                "Cảnh báo",
                "Bạn chưa đăng nhập."
            )

            return False

        if not self.quan_ly_tai_khoan.la_admin():

            messagebox.showwarning(
                "Từ chối truy cập",
                "Bạn không có quyền quản lý dịch vụ."
            )

            return False

        return True
    
    def tao_giao_dien(self):

        # Tieu de giao dien
        tk.Label(
            self,
            text="QUẢN LÝ DỊCH VỤ",
            font=("Arial", 24, "bold"),
            bg=MAU_NEN,
            fg=MAU_CHU_DAO
        ).pack(anchor="w", padx=20, pady=(20, 5))
    
        tk.Label(
            self,
            text="Quản lý dịch vụ đi kèm của hệ thống Travel Tour",
            font=("Arial", 11),
            bg=MAU_NEN,
            fg=MAU_CHU
        ).pack(anchor="w", padx=20, pady=(0, 15))
    
        # Khung thong tin dich vu
        khung_form = tk.LabelFrame(
            self,
            text="Thông tin dịch vụ",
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
        self.ma_dv = tk.StringVar(master=self)
        self.ten_dv = tk.StringVar(master=self)
        self.don_gia = tk.StringVar(master=self)
    
        # Ma dich vu
        tk.Label(
            khung_form,
            text="Mã dịch vụ:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=0, column=0, sticky="w", pady=10)
    
        self.entry_ma_dv = ttk.Entry(
            khung_form,
            textvariable=self.ma_dv,
            font=("Arial", 11),
            state="readonly"
        )
    
        self.entry_ma_dv.grid(
            row=0, column=1,
            sticky="ew", padx=(10, 20), ipady=5
        )
    
        # Ten dich vu
        tk.Label(
            khung_form,
            text="Tên dịch vụ:",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=0, column=2, sticky="w", pady=10)
    
        self.entry_ten_dv = ttk.Entry(
            khung_form,
            textvariable=self.ten_dv,
            font=("Arial", 11)
        )
    
        self.entry_ten_dv.grid(
            row=0, column=3,
            sticky="ew", padx=10, ipady=5
        )
    
        # Don gia dich vu
        tk.Label(
            khung_form,
            text="Đơn giá (VNĐ):",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        ).grid(row=1, column=0, sticky="w", pady=10)
    
        self.entry_don_gia = ttk.Entry(
            khung_form,
            textvariable=self.don_gia,
            font=("Arial", 11)
        )
    
        self.entry_don_gia.grid(
            row=1, column=1,
            sticky="ew", padx=(10, 20), ipady=5
        )
        
        # Khung chua cac nut chuc nang
        khung_nut = tk.Frame(
            khung_form, bg=MAU_TRANG
        )
        
        khung_nut.grid(
            row=2, column=0, columnspan=4,
            pady=(15, 5)
        )
        
        # Nut Them dich vu
        tk.Button(
            khung_nut,
            text="Thêm",
            font=("Arial", 11, "bold"),
            bg=MAU_CHU_DAO,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.them_dich_vu
        ).pack(side="left", padx=6, ipady=5)
        
        # Nut Sua dich vu
        tk.Button(
            khung_nut,
            text="Sửa",
            font=("Arial", 11, "bold"),
            bg=MAU_PHU,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.sua_dich_vu
        ).pack(side="left", padx=6, ipady=5)
        
        # Nut Xoa dich vu
        tk.Button(
            khung_nut,
            text="Xóa",
            font=("Arial", 11, "bold"),
            bg=MAU_XOA,
            fg=MAU_TRANG,
            width=13,
            relief="flat",
            cursor="hand2",
            command=self.xoa_dich_vu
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
        
        # Khung danh sach dich vu
        khung_danh_sach = tk.LabelFrame(
            self,
            text="Danh sách dịch vụ",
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
        
        # Bien luu tu khoa tim kiem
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
        
        # Nut Tim kiem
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
        
        # Nut hien thi tat ca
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
            "DichVu.Treeview",
            font=("Arial", 11),
            rowheight=32
        )
        
        style.configure(
            "DichVu.Treeview.Heading",
            font=("Arial", 11, "bold"),
            background=MAU_CHU_DAO,
            foreground=MAU_CHU
        )
        
        style.map(
            "DichVu.Treeview",
            background=[("selected", MAU_PHU)],
            foreground=[("selected", MAU_TRANG)]
        )
        
        # Khai bao cac cot
        cot = (
            "ma_dv", "ten_dv", "don_gia"
        )
        
        self.tree = ttk.Treeview(
            khung_bang,
            columns=cot,
            show="headings",
            selectmode="browse",
            style="DichVu.Treeview",
            height=6
        )
        
        # Tieu de cac cot
        self.tree.heading(
            "ma_dv", text="Mã dịch vụ"
        )
        
        self.tree.heading(
            "ten_dv", text="Tên dịch vụ"
        )
        
        self.tree.heading(
            "don_gia", text="Đơn giá (VNĐ)"
        )
        
        # Kich thuoc cac cot
        self.tree.column(
            "ma_dv", width=150, anchor="center"
        )
        
        self.tree.column(
            "ten_dv", width=400, anchor="w"
        )
        
        self.tree.column(
            "don_gia", width=220, anchor="e"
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
        
        # Su kien chon dich vu
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.chon_dong
        )
        
        # Hien thi tong so dich vu
        self.lbl_tong_so = tk.Label(
            khung_danh_sach,
            text="Tổng số dịch vụ: 0",
            font=("Arial", 11),
            bg=MAU_TRANG,
            fg=MAU_CHU
        )
        
        self.lbl_tong_so.pack(
            side="bottom",
            anchor="w",
            pady=(10, 0),
            before=khung_bang
        )
        
        # Hien thi danh sach dich vu
        self.hien_thi_danh_sach()
        
    def hien_thi_danh_sach(self, danh_sach=None):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Xoa du lieu cu trong bang
        for dong in self.tree.get_children():
            self.tree.delete(dong)

        # Lay danh sach dich vu tu manager
        if danh_sach is None:
            danh_sach = self.quan_ly_tour.ds_dich_vu

        # Dua du lieu vao Treeview
        for i, dv in enumerate(danh_sach):

            the_mau = "chan" if i % 2 == 0 else "le"

            # Dinh dang don gia
            gia_hien_thi = (
                f"{dv.don_gia:,.2f}"
                .rstrip("0")
                .rstrip(".")
            )

            self.tree.insert(
                "",
                tk.END,
                values=(
                    dv.ma_dv,
                    dv.ten_dv,
                    gia_hien_thi
                ),
                tags=(the_mau,)
            )

        # Cap nhat tong so dich vu
        self.lbl_tong_so.config(
            text=f"Tổng số dịch vụ: {len(danh_sach)}"
        )
        
    def chon_dong(self, event=None):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Lay dong dang duoc chon
        dong_chon = self.tree.selection()

        if not dong_chon:
            return

        du_lieu = self.tree.item(
            dong_chon[0], "values"
        )

        # Lay ma dich vu
        ma_dv = du_lieu[0]

        # Lay doi tuong dich vu tu manager
        dich_vu = self.quan_ly_tour.lay_dich_vu_theo_ma(
            ma_dv
        )

        if dich_vu is None:
            return

        # Luu ma dich vu dang chon
        self.ma_dich_vu_dang_chon = ma_dv

        # Dua thong tin len form
        self.ma_dv.set(dich_vu.ma_dv)
        self.ten_dv.set(dich_vu.ten_dv)
        self.don_gia.set(str(dich_vu.don_gia))
        
    def nhap_lai(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Xoa thong tin tren form
        self.ma_dv.set("")
        self.ten_dv.set("")
        self.don_gia.set("")

        # Bo chon dich vu
        self.ma_dich_vu_dang_chon = None

        for dong in self.tree.selection():
            self.tree.selection_remove(dong)

        # Dua con tro ve o ten dich vu
        self.entry_ten_dv.focus_set()
        
    def tim_kiem(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Lay tu khoa tim kiem
        tu_khoa = self.tu_khoa.get().strip().lower()

        # Danh sach ket qua
        ket_qua = []

        for dv in self.quan_ly_tour.ds_dich_vu:

            if (
                tu_khoa in dv.ma_dv.lower()
                or tu_khoa in dv.ten_dv.lower()
            ):
                ket_qua.append(dv)

        # Xoa lua chon cu
        self.nhap_lai()

        # Hien thi ket qua tim kiem
        self.hien_thi_danh_sach(ket_qua)

        # Thong bao neu khong tim thay
        if not ket_qua:
            messagebox.showinfo(
                "Thông báo",
                "Không tìm thấy dịch vụ phù hợp."
            )
    def hien_thi_tat_ca(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Xoa tu khoa tim kiem
        self.tu_khoa.set("")

        # Xoa thong tin dang chon
        self.nhap_lai()

        # Hien thi lai toan bo danh sach
        self.hien_thi_danh_sach()
        
    def tao_ma_dich_vu(self):

        so_thu_tu = 1

        while True:

            ma_dv = f"DV{so_thu_tu:03d}"

            if self.quan_ly_tour.lay_dich_vu_theo_ma(
                ma_dv
            ) is None:

                return ma_dv

            so_thu_tu += 1
            
    def lay_du_lieu_form(self):

        ten_dv = self.ten_dv.get().strip()
        gia_nhap = self.don_gia.get().strip()

        # Kiem tra du lieu bo trong
        if not ten_dv or not gia_nhap:

            raise ValueError(
                "Vui lòng nhập đầy đủ tên dịch vụ và đơn giá."
            )

        # Chuyen doi don gia sang kieu so
        try:
            don_gia = float(gia_nhap)

        except ValueError:

            raise ValueError(
                "Đơn giá phải là số."
            )

        # Kiem tra gia tri huu han
        import math

        if not math.isfinite(don_gia):

            raise ValueError(
                "Đơn giá phải là số hữu hạn."
            )

        # Kiem tra don gia am
        if don_gia < 0:

            raise ValueError(
                "Đơn giá không được âm."
            )

        # Chuyen ve int neu la so nguyen
        if don_gia.is_integer():
            don_gia = int(don_gia)

        return ten_dv, don_gia
    
    def them_dich_vu(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return
    
        try:
    
            # Lay va kiem tra du lieu
            ten_dv, don_gia = self.lay_du_lieu_form()
    
            # Tu dong sinh ma dich vu
            ma_dv = self.tao_ma_dich_vu()
    
            # Khoi tao doi tuong DichVu
            dich_vu = DichVu(
                ma_dv,
                ten_dv,
                don_gia
            )
    
            # Them dich vu thong qua manager
            ket_qua = self.quan_ly_tour.them_dich_vu(
                dich_vu
            )
    
            if ket_qua:
    
                self.hien_thi_tat_ca()
    
                messagebox.showinfo(
                    "Thông báo",
                    f"Thêm dịch vụ {ma_dv} thành công!"
                )
    
            else:
    
                messagebox.showerror(
                    "Lỗi",
                    "Không thể thêm dịch vụ."
                )
    
        except ValueError as loi:
    
            messagebox.showwarning(
                "Dữ liệu không hợp lệ",
                str(loi)
            )
    
        except Exception as loi:
    
            messagebox.showerror(
                "Thêm dịch vụ thất bại",
                str(loi)
            )
    def sua_dich_vu(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Kiem tra dich vu dang chon
        if self.ma_dich_vu_dang_chon is None:

            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng chọn dịch vụ cần sửa."
            )

            return

        # Lay ma dich vu dang chon
        ma_dv = self.ma_dich_vu_dang_chon

        try:

            # Lay va kiem tra du lieu moi
            ten_dv, don_gia = self.lay_du_lieu_form()

            # Kiem tra du lieu bang model
            DichVu(ma_dv, ten_dv, don_gia)

            # Cap nhat dich vu thong qua manager
            ket_qua = self.quan_ly_tour.sua_dich_vu(
                ma_dv,
                ten_dv,
                don_gia
            )

            if ket_qua:

                self.hien_thi_tat_ca()

                messagebox.showinfo(
                    "Thông báo",
                    "Cập nhật dịch vụ thành công!"
                )

            else:

                messagebox.showerror(
                    "Lỗi",
                    "Không thể cập nhật dịch vụ. "
                    "Vui lòng kiểm tra dữ liệu và các liên kết."
                )

        except ValueError as loi:

            messagebox.showwarning(
                "Dữ liệu không hợp lệ",
                str(loi)
            )

        except Exception as loi:

            messagebox.showerror(
                "Cập nhật dịch vụ thất bại",
                str(loi)
            )
            
    def xoa_dich_vu(self):

        # Kiem tra quyen Admin
        if not self.kiem_tra_quyen_admin():
            return

        # Kiem tra dich vu dang chon
        if self.ma_dich_vu_dang_chon is None:

            messagebox.showwarning(
                "Cảnh báo",
                "Vui lòng chọn dịch vụ cần xóa."
            )

            return

        # Lay ma dich vu dang chon
        ma_dv = self.ma_dich_vu_dang_chon

        # Xac nhan truoc khi xoa
        xac_nhan = messagebox.askyesno(
            "Xác nhận xóa",
            f"Bạn có chắc chắn muốn xóa dịch vụ {ma_dv}?"
        )

        if not xac_nhan:
            return

        try:

            # Xoa dich vu thong qua manager
            ket_qua = self.quan_ly_tour.xoa_dich_vu(
                ma_dv
            )

            if ket_qua:

                self.hien_thi_tat_ca()

                messagebox.showinfo(
                    "Thông báo",
                    "Xóa dịch vụ thành công!"
                )

            else:

                messagebox.showerror(
                    "Không thể xóa",
                    "Không thể xóa dịch vụ. "
                    "Vui lòng kiểm tra dữ liệu và các liên kết."
                )

        except Exception as loi:

            messagebox.showerror(
                "Xóa dịch vụ thất bại",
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

        # Khoi tao du lieu tam thoi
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

        file_users.write_text(
            "[]",
            encoding="utf-8"
        )

        with patch.object(
            module_user,
            "USERS_FILE",
            str(file_users)
        ):

            # Khoi tao manager dung chung
            quan_ly_tour = QuanLyTour(str(file_data))
            quan_ly_tai_khoan = QuanLyTaiKhoan()

            # Tao va dang nhap Admin kiem thu
            quan_ly_tai_khoan.tao_admin_mau()

            if not quan_ly_tai_khoan.dang_nhap(
                "admin", "admin123"
            ):
                raise RuntimeError(
                    "Dang nhap Admin that bai"
                )

            # Tao danh sach dich vu mau
            ds_mau = [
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
                )
            ]

            # Them du lieu mau thong qua manager
            for dv in ds_mau:

                if not quan_ly_tour.them_dich_vu(dv):

                    raise RuntimeError(
                        "Khong the tao dich vu mau"
                    )

            print("Tao du lieu dich vu mau thanh cong")

            print(
                "Tong so dich vu:",
                len(quan_ly_tour.ds_dich_vu)
            )

            print(
                "Quyen Admin:",
                quan_ly_tai_khoan.la_admin()
            )
            
            # Tao khach hang mau
            from models.customer import KhachHang
            
            khach_hang_mau = KhachHang(
                "KH001",
                "Nguyen Van An",
                "0901234567",
                "an@example.com"
            )
            
            if not quan_ly_tour.them_khach_hang(
                khach_hang_mau
            ):
                raise RuntimeError(
                    "Khong the tao khach hang mau"
                )
            
            # Tao tai khoan User kiem thu
            quan_ly_tai_khoan.dang_ky(
                "TK001",
                "user_test",
                "Test123456",
                "Nguyen Van An",
                "KH001"
            )
            
            # Import lop Tour va PhieuDatTour
            from models.tour import TourNoiDia
            from models.booking import PhieuDatTour
            
            # Tao tour mau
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
                raise RuntimeError(
                    "Khong the tao tour mau"
                )
            
            # Lay dich vu DV002
            dich_vu_mau = (
                quan_ly_tour.lay_dich_vu_theo_ma(
                    "DV002"
                )
            )
            
            # Tao phieu dat co dich vu lien ket
            phieu_mau = PhieuDatTour(
                ma_dat_cho="PD001",
                khach_hang=khach_hang_mau,
                tour=tour_mau,
                so_luong_ve=2,
                ds_dich_vu=[dich_vu_mau]
            )
            
            if not quan_ly_tour.them_phieu_dat(
                phieu_mau
            ):
                raise RuntimeError(
                    "Khong the tao phieu dat mau"
                )
            
            print("\n=== KIEM THU RANG BUOC ===")
            print("Tao tour T001 thanh cong")
            print("Tao phieu dat PD001 thanh cong")
            
            for dv in phieu_mau.ds_dich_vu:
                print(
                    "Dich vu lien ket:",
                    dv.ma_dv,
                    dv.ten_dv
                )
            
            # Tao cua so kiem thu
            root = tk.Tk()

            root.title(
                "TRAVEL TOUR - Kiểm thử dịch vụ"
            )

            root.geometry("970x700")
            root.configure(bg=MAU_NEN)

            giao_dien = GiaoDienDichVu(
                root,
                quan_ly_tour,
                quan_ly_tai_khoan
            )

            giao_dien.pack(
                fill="both",
                expand=True
            )
            
            root.mainloop()
            
           