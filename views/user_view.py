# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 15:20:57 2026

@author: asus
"""

import tkinter as tk
from views.search_view import GiaoDienTimKiemTour
from views.tour_detail_view import GiaoDienChiTietTour
from views.booking_view import GiaoDienDatTour
from views.booking_history_view import GiaoDienLichSuDat
from views.destination_view import GiaoDienDiemDen
from tkinter import ttk
from PIL import Image, ImageTk
from models.tour import TourNoiDia, TourQuocTe
from widgets.tour_card import TourCard
from views.profile_view import GiaoDienCaNhan


class GiaoDienUser(tk.Frame):

    # Khoi tao giao dien User
    def __init__(self, parent, quan_ly_tour,
                 quan_ly_tai_khoan, chuyen_trang, dang_xuat):

        super().__init__(parent, bg="#F1F5F9")

        self.quan_ly_tour = quan_ly_tour
        self.quan_ly_tai_khoan = quan_ly_tai_khoan
        self.chuyen_trang = chuyen_trang
        self.dang_xuat = dang_xuat

        self.giao_dien_con = None
        self.ds_nut_menu = {}

        self.tao_header()
        self.tao_menu()
        self.tao_khung_noi_dung()
        self.mo_trang_chu()

    # Tao header
    def tao_header(self):

        frame_header = tk.Frame(
            self,
            bg="#12465B"
        )

        frame_header.pack(fill="x")

        tk.Label(
            frame_header,
            text="TRAVEL TOUR",
            font=("Arial", 28, "bold"),
            bg="#12465B",
            fg="white"
        ).pack(pady=(15, 5))

        tk.Label(
            frame_header,
            text="Khám phá những hành trình mới",
            font=("Arial", 12),
            bg="#12465B",
            fg="#DCEAF0"
        ).pack(pady=(0, 15))

    # Tao thanh menu nam ngang
    def tao_menu(self):

        frame_menu = tk.Frame(
            self,
            bg="white"
        )

        frame_menu.pack(fill="x")

        # Khung chua cac nut menu o giua
        self.frame_nut = tk.Frame(
            frame_menu,
            bg="white"
        )

        self.frame_nut.pack(pady=8)

        self.tao_nut_menu(
            "Trang chủ",
            self.mo_trang_chu
        )

        self.tao_nut_menu(
            "Tìm kiếm tour",
            self.mo_tim_kiem
        )

        self.tao_nut_menu(
            "Khám phá điểm đến",
            self.mo_diem_den
        )

        self.tao_nut_menu(
            "Phiếu đặt của tôi",
            self.mo_phieu_dat
        )

        self.tao_nut_menu(
            "Tài khoản",
            self.mo_tai_khoan
        )

        tk.Button(
            self.frame_nut,
            text="Đăng xuất",
            font=("Arial", 11),
            bg="white",
            fg="#DC2626",
            relief="flat",
            padx=12,
            pady=8,
            command=self.dang_xuat
        ).pack(side="left", padx=5)

    # Tao nut menu dung chung
    def tao_nut_menu(self, ten, ham_xu_ly):

        nut = tk.Button(
            self.frame_nut,
            text=ten,
            font=("Arial", 11),
            bg="white",
            fg="#334155",
            activebackground="#29667B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=8,
            command=ham_xu_ly
        )

        nut.pack(side="left", padx=5)

        self.ds_nut_menu[ten] = nut

    # Doi mau nut menu dang duoc chon
    def chon_menu(self, ten):

        for nut in self.ds_nut_menu.values():
            nut.config(
                bg="white",
                fg="#334155"
            )

        if ten in self.ds_nut_menu:
            self.ds_nut_menu[ten].config(
                bg="#12465B",
                fg="white"
            )

    # Tao khung noi dung
    def tao_khung_noi_dung(self):

        frame_tieu_de = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        frame_tieu_de.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )

        self.lbl_tieu_de = tk.Label(
            frame_tieu_de,
            text="TRANG CHỦ",
            font=("Arial", 20, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        )

        self.lbl_tieu_de.pack(side="left")

        # Lay ten tai khoan dang nhap
        ho_ten = "User"

        if self.quan_ly_tai_khoan is not None:

            tai_khoan = (
                self.quan_ly_tai_khoan.tai_khoan_hien_tai
            )

            if tai_khoan is not None:
                ho_ten = tai_khoan.ho_ten

        tk.Label(
            frame_tieu_de,
            text=f"Xin chào, {ho_ten}",
            font=("Arial", 11),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(side="right")

        self.frame_noi_dung = tk.Frame(
            self,
            bg="#F1F5F9"
        )

        self.frame_noi_dung.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20)
        )

    # Xoa giao dien cu
    def xoa_noi_dung(self):

        if self.giao_dien_con is not None:
            self.giao_dien_con.destroy()
            self.giao_dien_con = None

        # An tieu de chung khi chuyen giao dien
        self.lbl_tieu_de.pack_forget()

    # Hien thi giao dien tam
    def hien_thi_tam(self, tieu_de):

        self.xoa_noi_dung()

        self.chon_menu(tieu_de)

        self.lbl_tieu_de.config(
            text=tieu_de.upper()
        )
        self.lbl_tieu_de.pack(side="left")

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

    # Cac ham mo giao dien chuc nang
    # Mo giao dien trang chu
    def mo_trang_chu(self):
    
        self.xoa_noi_dung()
        self.chon_menu("Trang chủ")
    
        self.lbl_tieu_de.config(
            text="TRANG CHỦ"
        )
        self.lbl_tieu_de.pack(side="left")
    
        self.giao_dien_con = tk.Frame(
            self.frame_noi_dung,
            bg="#F1F5F9"
        )
    
        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )
    
        # Tao khu vuc noi dung co thanh cuon
        canvas = tk.Canvas(
            self.giao_dien_con,
            bg="#F1F5F9",
            highlightthickness=0
        )
    
        thanh_cuon = ttk.Scrollbar(
            self.giao_dien_con,
            orient="vertical",
            command=canvas.yview
        )
    
        canvas.configure(
            yscrollcommand=thanh_cuon.set
        )
    
        thanh_cuon.pack(side="right", fill="y")
    
        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )
    
        frame_trang_chu = tk.Frame(
            canvas,
            bg="#F1F5F9"
        )
    
        cua_so = canvas.create_window(
            (0, 0),
            window=frame_trang_chu,
            anchor="nw"
        )
    
        frame_trang_chu.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
    
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                cua_so,
                width=event.width
            )
        )
        
        # Cuon trang bang con lan chuot
        def cuon_chuot(event):
            canvas.yview_scroll(
                -int(event.delta / 120),
                "units"
            )
        
        canvas.bind_all("<MouseWheel>", cuon_chuot)
        
        # Huy su kien cuon khi roi trang chu
        canvas.bind(
            "<Destroy>",
            lambda event: canvas.unbind_all("<MouseWheel>")
        )
    
        # Tao banner
        self.tao_banner(frame_trang_chu)
    
        # Phan loai tour
        ds_noi_dia = []
        ds_quoc_te = []
    
        if self.quan_ly_tour is not None:
    
            for tour in self.quan_ly_tour.ds_tour:
    
                if isinstance(tour, TourNoiDia):
                    ds_noi_dia.append(tour)
    
                elif isinstance(tour, TourQuocTe):
                    ds_quoc_te.append(tour)
    
        # Hien thi tour noi dia
        self.tao_nhom_tour(
            frame_trang_chu,
            "Khám phá Việt Nam",
            "Tận hưởng vẻ đẹp quê hương qua những hành trình đáng nhớ.",
            ds_noi_dia
        )
    
        # Hien thi tour quoc te
        self.tao_nhom_tour(
            frame_trang_chu,
            "Vươn ra thế giới",
            "Khám phá những nền văn hóa và trải nghiệm mới.",
            ds_quoc_te
        )
    
        # Tao footer
        self.tao_footer(frame_trang_chu)
    
    # Tao banner trang chu
    def tao_banner(self, parent):
    
        frame_banner = tk.Frame(
            parent,
            bg="white"
        )
    
        frame_banner.pack(
            fill="x",
            padx=5,
            pady=(5, 20)
        )
    
        frame_chu = tk.Frame(
            frame_banner,
            bg="white"
        )
    
        frame_chu.pack(
            side="left",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )
    
        tk.Label(
            frame_chu,
            text="Hành trình mới,\ntrải nghiệm mới",
            font=("Arial", 26, "bold"),
            bg="white",
            fg="#12465B",
            justify="left"
        ).pack(anchor="w")
    
        tk.Label(
            frame_chu,
            text="Cùng Travel Tour khám phá những vùng đất mới\n"
                 "và tận hưởng chuyến đi của riêng bạn.",
            font=("Arial", 12),
            bg="white",
            fg="#334155",
            justify="left"
        ).pack(anchor="w", pady=15)
    
        tk.Button(
            frame_chu,
            text="Khám phá ngay",
            font=("Arial", 12, "bold"),
            bg="#12465B",
            fg="white",
            activebackground="#29667B",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.mo_tim_kiem
        ).pack(anchor="w")
    
        # Hien thi anh banner
        try:
            anh = Image.open("images/travel.jpg")
            anh = anh.resize((480, 250))
    
            self.anh_banner = ImageTk.PhotoImage(anh)
    
            tk.Label(
                frame_banner,
                image=self.anh_banner,
                bg="white"
            ).pack(side="right", padx=15, pady=15)
    
        except Exception:
            tk.Label(
                frame_banner,
                text="TRAVEL TOUR",
                font=("Arial", 22, "bold"),
                bg="#29667B",
                fg="white",
                width=25,
                height=7
            ).pack(side="right", padx=15, pady=15)
    
    # Tao nhom tour noi dia hoac quoc te
    def tao_nhom_tour(self, parent, tieu_de,
                     mo_ta, ds_tour):
    
        frame_nhom = tk.Frame(
            parent,
            bg="#F1F5F9"
        )
    
        frame_nhom.pack(
            fill="x",
            padx=5,
            pady=(5, 25)
        )
    
        tk.Label(
            frame_nhom,
            text=tieu_de,
            font=("Arial", 22, "bold"),
            bg="#F1F5F9",
            fg="#12465B"
        ).pack(anchor="w")
    
        tk.Label(
            frame_nhom,
            text=mo_ta,
            font=("Arial", 11),
            bg="#F1F5F9",
            fg="#64748B"
        ).pack(anchor="w", pady=(5, 15))
    
        # Kiem tra danh sach rong
        if len(ds_tour) == 0:
    
            tk.Label(
                frame_nhom,
                text="Hiện chưa có tour thuộc nhóm này.",
                font=("Arial", 12),
                bg="white",
                fg="#64748B",
                pady=30
            ).pack(fill="x")
    
            return
    
        # Khung hien thi cac the tour
        frame_ds = tk.Frame(
            frame_nhom,
            bg="#F1F5F9"
        )
    
        frame_ds.pack(fill="x")
    
        frame_ds.columnconfigure(0, weight=1)
        frame_ds.columnconfigure(1, weight=1)
    
        # Hien thi toi da 4 tour
        for i in range(len(ds_tour[:4])):
    
            tour = ds_tour[i]
    
            the_tour = TourCard(
                frame_ds,
                tour,
                self.mo_chi_tiet_tour
            )
    
            the_tour.grid(
                row=i // 2,
                column=i % 2,
                sticky="nsew",
                padx=8,
                pady=8
            )
    
    # Tao footer trang chu
    def tao_footer(self, parent):
    
        frame_footer = tk.Frame(
            parent,
            bg="#12465B"
        )
    
        frame_footer.pack(
            fill="x",
            padx=5,
            pady=(0, 10)
        )
    
        tk.Label(
            frame_footer,
            text="TRAVEL TOUR",
            font=("Arial", 18, "bold"),
            bg="#12465B",
            fg="white"
        ).pack(pady=20)

    # Mo giao dien tim kiem tour
    def mo_tim_kiem(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Tìm kiếm tour")
            return

        self.xoa_noi_dung()

        self.chon_menu("Tìm kiếm tour")

        self.lbl_tieu_de.config(
            text="TÌM KIẾM TOUR"
        )

        self.giao_dien_con = GiaoDienTimKiemTour(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.chuyen_trang
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )
        
    # Mo giao dien chi tiet tour
    def mo_chi_tiet_tour(self, ma_tour):

        self.xoa_noi_dung()

        self.chon_menu("Tìm kiếm tour")

        self.lbl_tieu_de.config(
            text="CHI TIẾT TOUR"
        )

        self.giao_dien_con = GiaoDienChiTietTour(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.chuyen_trang,
            ma_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien dat tour
    def mo_dat_tour(self, ma_tour):

        self.xoa_noi_dung()

        self.chon_menu("Tìm kiếm tour")

        self.lbl_tieu_de.config(
            text="ĐẶT TOUR"
        )

        self.giao_dien_con = GiaoDienDatTour(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan,
            self.chuyen_trang,
            ma_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien kham pha diem den
    def mo_diem_den(self):

        if self.quan_ly_tour is None:
            self.hien_thi_tam("Khám phá điểm đến")
            return

        self.xoa_noi_dung()

        self.chon_menu("Khám phá điểm đến")

        self.lbl_tieu_de.config(
            text="KHÁM PHÁ ĐIỂM ĐẾN"
        )

        self.giao_dien_con = GiaoDienDiemDen(
            self.frame_noi_dung,
            self.quan_ly_tour
        )

        self.giao_dien_con.pack(
            fill="both",
            expand=True
        )

    # Mo giao dien lich su dat tour
    def mo_phieu_dat(self):

        if self.quan_ly_tour is None or self.quan_ly_tai_khoan is None:
            self.hien_thi_tam("Phiếu đặt của tôi")
            return

        self.xoa_noi_dung()

        self.chon_menu("Phiếu đặt của tôi")

        self.lbl_tieu_de.config(
            text="PHIẾU ĐẶT CỦA TÔI"
        )

        self.giao_dien_con = GiaoDienLichSuDat(
            self.frame_noi_dung,
            self.quan_ly_tour,
            self.quan_ly_tai_khoan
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

        self.chon_menu("Tài khoản")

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
    root.title("TRAVEL TOUR - Khách hàng")
    root.geometry("1200x700")

    giao_dien = GiaoDienUser(
        root,
        None,
        None,
        None,
        root.destroy
    )

    giao_dien.pack(fill="both", expand=True)

    root.mainloop()
