# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:59:59 2026

@author: asus
"""

import tkinter as tk
from views.statistics_view import GiaoDienThongKe
from views.report_view import GiaoDienBaoCao
from views.tour_view import GiaoDienTour
from views.itinerary_view import GiaoDienLichTrinh
from views.destination_view import GiaoDienDiemDen
from views.booking_manager_view import GiaoDienQuanLyPhieu
from views.customer_view import GiaoDienKhachHang
from views.service_view import GiaoDienDichVu
from views.profile_view import GiaoDienCaNhan

class GiaoDienAdmin(tk.Frame):

    # Khoi tao giao dien Admin
    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan, chuyen_trang, dang_xuat):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang
        self.dang_xuat = dang_xuat

        self.giao_dien_con = None

        self.tao_menu()
        self.tao_khung_noi_dung()
        self.mo_tong_quan()

    # Tao thanh menu ben trai
    def tao_menu(self):

        self.frame_menu = tk.Frame(
            self,
            bg="#12465B",
            width=230
        )

        self.frame_menu.pack(side="left", fill="y")
        self.frame_menu.pack_propagate(False)

        tk.Label(
            self.frame_menu,
            text="TRAVEL TOUR",
            font=("Arial", 20, "bold"),
            bg="#12465B",
            fg="white"
        ).pack(pady=(20, 5))

        tk.Label(
            self.frame_menu,
            text="QUẢN TRỊ VIÊN",
            font=("Arial", 11),
            bg="#12465B",
            fg="#DCEAF0"
        ).pack(pady=(0, 15))

        self.tao_nut_menu("Tổng quan", self.mo_tong_quan)

        self.tao_nut_menu("Quản lý tour", self.mo_quan_ly_tour)

        self.tao_nut_menu("Quản lý lịch trình", self.mo_lich_trinh)

        self.tao_nut_menu("Quản lý khách hàng", self.mo_khach_hang)

        self.tao_nut_menu("Quản lý dịch vụ", self.mo_dich_vu)

        self.tao_nut_menu("Quản lý phiếu đặt", self.mo_phieu_dat)

        self.tao_nut_menu("Tra cứu điểm đến", self.mo_diem_den)

        self.tao_nut_menu("Thống kê", self.mo_thong_ke)

        self.tao_nut_menu("Xuất báo cáo", self.mo_bao_cao)

        self.tao_nut_menu("Tài khoản", self.mo_tai_khoan)

        tk.Button(
            self.frame_menu,
            text="Đăng xuất",
            font=("Arial", 11, "bold"),
            bg="#29667B",
            fg="white",
            relief="flat",
            height=2,
            command=self.dang_xuat
        ).pack(side="bottom", fill="x", padx=15, pady=5)

    # Ham tao nut menu dung chung
    def tao_nut_menu(self, ten, ham_xu_ly):

        tk.Button(
            self.frame_menu,
            text=ten,
            font=("Arial", 11),
            bg="#12465B",
            fg="white",
            activebackground="#29667B",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=15,
            height=2,
            command=ham_xu_ly
        ).pack(fill="x", padx=10, pady=1)

    # Tao khung noi dung ben phai
    def tao_khung_noi_dung(self):

        self.frame_phai = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        self.frame_phai.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Khung tieu de
        frame_tieu_de = tk.Frame(
            self.frame_phai,
            bg="white",
            height=60
        )

        frame_tieu_de.pack(fill="x")
        frame_tieu_de.pack_propagate(False)

        self.lbl_tieu_de = tk.Label(
            frame_tieu_de,
            text="TỔNG QUAN",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#12465B"
        )

        self.lbl_tieu_de.pack(side="left", padx=20)

        # Lay ten tai khoan dang nhap
        ho_ten = "Admin"

        if self.quan_ly_tai_khoan is not None:

            tai_khoan = (
                self.quan_ly_tai_khoan.tai_khoan_hien_tai
            )

            if tai_khoan is not None:
                ho_ten = tai_khoan.ho_ten

        tk.Label(
            frame_tieu_de,
            text=f"Xin chào, {ho_ten}",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(side="right", padx=20)

        # Vung chua cac giao dien chuc nang
        self.frame_noi_dung = tk.Frame(
            self.frame_phai,
            bg="#F1F5F9"
        )

        self.frame_noi_dung.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

    # Xoa giao dien cu trong vung noi dung
    def xoa_noi_dung(self):

        if self.giao_dien_con is not None:
            self.giao_dien_con.destroy()
            self.giao_dien_con = None
            self.lbl_tieu_de.pack_forget()

    # Hien thi giao dien tam
    def hien_thi_tam(self, tieu_de):

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(text=tieu_de.upper())

        frame = tk.Frame(
            self.frame_noi_dung,
            bg="white"
        )

        frame.pack(fill="both", expand=True)

        self.giao_dien_con = frame

        tk.Label(
            frame,
            text=tieu_de,
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(pady=(100, 15))

        tk.Label(
            frame,
            text="Giao diện đang được xây dựng",
            font=("Arial", 12),
            bg="white",
            fg="#64748B"
        ).pack(pady=10)

    # Tao o hien thi so lieu tong quan
    def tao_o_tong_quan(self, parent, tieu_de, gia_tri,
                        hang, cot):

        frame = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        frame.grid(
            row=hang,
            column=cot,
            sticky="nsew",
            padx=8,
            pady=8
        )

        tk.Label(
            frame,
            text=tieu_de,
            font=("Arial", 12),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            frame,
            text=gia_tri,
            font=("Arial", 26, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=20, pady=(5, 20))

    # Cac ham mo giao dien chuc nang
    # Hien thi tong quan he thong
    def mo_tong_quan(self):
    
        self.xoa_noi_dung()
        self.lbl_tieu_de.config(text="TỔNG QUAN")
        self.lbl_tieu_de.pack(side="left")
    
        frame = tk.Frame(
            self.frame_noi_dung,
            bg="#F1F5F9"
        )
    
        frame.pack(fill="both", expand=True)
        self.giao_dien_con = frame
    
        tk.Label(
            frame,
            text="Tổng quan hệ thống",
            font=("Arial", 22, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(anchor="w", padx=8, pady=(10, 5))
    
        tk.Label(
            frame,
            text="Thông tin hoạt động quản lý tour du lịch",
            font=("Arial", 12),
            bg="#F1F5F9",
            fg="#64748B"
        ).pack(anchor="w", padx=8, pady=(0, 15))
    
        # Lay so lieu tu manager
        tong_tour = 0
        tong_khach_hang = 0
        tong_phieu_dat = 0
        doanh_thu = 0
    
        if self.quan_ly_tour is not None:
    
            tong_tour = len(
                self.quan_ly_tour.ds_tour
            )
    
            tong_khach_hang = len(
                self.quan_ly_tour.ds_khach_hang
            )
    
            tong_phieu_dat = len(
                self.quan_ly_tour.ds_phieu_dat
            )
    
            doanh_thu = (
                self.quan_ly_tour.thong_ke_doanh_thu()
            )
    
        # Dinh dang doanh thu
        doanh_thu_hien_thi = (
            f"{doanh_thu:,.0f}".replace(",", ".") + " đ"
        )
    
        # Khung chua bon o tong quan
        khung_so_lieu = tk.Frame(
            frame,
            bg="#F1F5F9"
        )
    
        khung_so_lieu.pack(fill="x")
    
        khung_so_lieu.columnconfigure(0, weight=1)
        khung_so_lieu.columnconfigure(1, weight=1)
    
        self.tao_o_tong_quan(
            khung_so_lieu,
            "Tổng số tour",
            str(tong_tour),
            0, 0
        )
    
        self.tao_o_tong_quan(
            khung_so_lieu,
            "Khách hàng",
            str(tong_khach_hang),
            0, 1
        )
    
        self.tao_o_tong_quan(
            khung_so_lieu,
            "Phiếu đặt tour",
            str(tong_phieu_dat),
            1, 0
        )
    
        self.tao_o_tong_quan(
            khung_so_lieu,
            "Doanh thu",
            doanh_thu_hien_thi,
            1, 1
        )
    
        # Khung truy cap nhanh
        khung_truy_cap = tk.Frame(
            frame,
            bg="white"
        )
    
        khung_truy_cap.pack(
            fill="x",
            padx=8,
            pady=15
        )
    
        tk.Label(
            khung_truy_cap,
            text="Truy cập nhanh",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#12465B"
        ).pack(anchor="w", padx=15, pady=15)
    
        khung_nut = tk.Frame(
            khung_truy_cap,
            bg="white"
        )
    
        khung_nut.pack(
            fill="x",
            padx=10,
            pady=(0, 15)
        )
    
        ds_chuc_nang = [
            ("Quản lý tour", self.mo_quan_ly_tour),
            ("Quản lý phiếu đặt", self.mo_phieu_dat),
            ("Thống kê", self.mo_thong_ke),
            ("Xuất báo cáo", self.mo_bao_cao)
        ]
    
        for ten, ham_xu_ly in ds_chuc_nang:
    
            tk.Button(
                khung_nut,
                text=ten,
                font=("Arial", 11),
                bg="#29667B",
                fg="white",
                relief="flat",
                height=2,
                command=ham_xu_ly
            ).pack(
                side="left",
                fill="x",
                expand=True,
                padx=5
            )

    # Mo giao dien quan ly tour
    def mo_quan_ly_tour(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Quản lý tour")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(text="QUẢN LÝ TOUR")

        self.giao_dien_con = GiaoDienTour(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien quan ly lich trinh
    def mo_lich_trinh(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Quản lý lịch trình")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="QUẢN LÝ LỊCH TRÌNH"
        )

        self.giao_dien_con = GiaoDienLichTrinh(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien quan ly khach hang
    def mo_khach_hang(self):

        if self.quan_ly_tour is None or self.quan_ly_tai_khoan is None:
            self.hien_thi_tam("Quản lý khách hàng")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="QUẢN LÝ KHÁCH HÀNG"
        )

        self.giao_dien_con = GiaoDienKhachHang(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien quan ly dich vu
    def mo_dich_vu(self):

        if self.quan_ly_tour is None or self.quan_ly_tai_khoan is None:
            self.hien_thi_tam("Quản lý dịch vụ")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="QUẢN LÝ DỊCH VỤ"
        )

        self.giao_dien_con = GiaoDienDichVu(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien quan ly phieu dat
    def mo_phieu_dat(self):

        if self.quan_ly_tour is None or self.quan_ly_tai_khoan is None:
            self.hien_thi_tam("Quản lý phiếu đặt")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="QUẢN LÝ PHIẾU ĐẶT"
        )

        self.giao_dien_con = GiaoDienQuanLyPhieu(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien tra cuu diem den
    def mo_diem_den(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Tra cứu điểm đến")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="TRA CỨU ĐIỂM ĐẾN"
        )

        self.giao_dien_con = GiaoDienDiemDen(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien thong ke
    def mo_thong_ke(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Thống kê")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(text="THỐNG KÊ")

        self.giao_dien_con = GiaoDienThongKe(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien xuat bao cao
    def mo_bao_cao(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Xuất báo cáo")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="XUẤT BÁO CÁO"
        )

        self.giao_dien_con = GiaoDienBaoCao(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien tai khoan
    def mo_tai_khoan(self):

        if self.quan_ly_tour is None or self.quan_ly_tai_khoan is None:
            self.hien_thi_tam("Tài khoản")
            return

        self.xoa_noi_dung()

        self.lbl_tieu_de.config(
            text="TÀI KHOẢN"
        )

        self.giao_dien_con = GiaoDienCaNhan(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )


# Kiem thu giao dien doc lap
if __name__ == "__main__":

    root = tk.Tk()
    root.title("TRAVEL TOUR - Quản trị viên")
    root.geometry("1200x700")

    giao_dien = GiaoDienAdmin(
        root,
        None,
        None,
        None,
        root.destroy
    )

    giao_dien.pack(fill="both", expand=True)

    root.mainloop()
