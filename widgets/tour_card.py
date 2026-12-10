# -*- coding: utf-8 -*-
# Đỗ Yến Nhi - Custom Widget TourCard
import tkinter as tk
from datetime import datetime

MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_NEN = "#F1F5F9"
MAU_TRANG = "#FFFFFF"
MAU_CHU = "#334155"


class TourCard(tk.Frame):
    def __init__(self, parent, tour, xem_chi_tiet):
        super().__init__(parent, bg=MAU_TRANG, highlightthickness=1,
                         highlightbackground="#E2E8F0", padx=14, pady=12)
        self.tour = tour
        self.xem_chi_tiet = xem_chi_tiet
        tk.Label(self, text=tour.ma_tour, bg=MAU_TRANG, fg=MAU_PHU,
                 font=("Arial", 11, "bold")).pack(anchor="w")
        self.lbl_ten = tk.Label(self, text=tour.ten_tour, bg=MAU_TRANG,
                    fg=MAU_CHU_DAO, font=("Arial", 15, "bold"),
                    justify="left", anchor="w", wraplength=260)
        self.lbl_ten.pack(fill="x", pady=(5, 8))
        tk.Label(self, text="Điểm đến: " + tour.diem_den, bg=MAU_TRANG,
                 fg=MAU_CHU, font=("Arial", 11), wraplength=260,
                 justify="left").pack(anchor="w")
        try:
            ngay = datetime.strptime(tour.ngay_khoi_hanh, "%Y-%m-%d").strftime("%d/%m/%Y")
        except ValueError:
            ngay = tour.ngay_khoi_hanh
        tk.Label(self, text=f"Khởi hành: {ngay} | {tour.so_ngay} ngày", bg=MAU_TRANG,
                 fg=MAU_CHU, font=("Arial", 11)).pack(anchor="w", pady=3)
        self.lbl_cho = tk.Label(self, bg=MAU_TRANG, fg=MAU_PHU, font=("Arial", 11, "bold"))
        self.lbl_cho.pack(anchor="w", pady=3)
        self.lbl_gia = tk.Label(self, bg=MAU_TRANG, fg=MAU_CHU_DAO, font=("Arial", 16, "bold"))
        self.lbl_gia.pack(anchor="w", pady=(4, 10))
        tk.Button(self, text="Xem chi tiết", bg=MAU_CHU_DAO, fg="white",
                  font=("Arial", 11, "bold"), relief="flat", pady=6,
                  command=self.mo_chi_tiet).pack(fill="x", side="bottom")
        self.cap_nhat()
        self.bind("<Configure>", self.co_gian)

    def co_gian(self, event):
        self.lbl_ten.config(wraplength=max(100, event.width - 32))

    def cap_nhat(self):
        # Giá theo đa hình, số chỗ lấy trực tiếp từ đối tượng Tour.
        so_cho = self.tour.so_cho_toi_da - self.tour.so_cho_da_dat
        gia = f"{self.tour.tinh_gia_ve():,.0f}".replace(",", ".")
        self.lbl_gia.config(text=gia + " đ/vé")
        self.lbl_cho.config(text=f"Còn {so_cho} chỗ" if so_cho > 0 else "Hết chỗ",
                            fg=MAU_PHU if so_cho > 0 else "#DC2626")

    def mo_chi_tiet(self):
        # Trả mã tour, không tự import hoặc mở trang khác.
        self.xem_chi_tiet(self.tour.ma_tour)


if __name__ == "__main__":
    from tkinter import messagebox
    from models.tour import TourNoiDia, TourQuocTe

    root = tk.Tk()
    root.title("TRAVEL TOUR - Kiểm thử TourCard")
    root.geometry("900x450")
    root.configure(bg=MAU_NEN)
    root.resizable(True, True)

    def xem_chi_tiet_mau(ma_tour):
        messagebox.showinfo("Xem chi tiết", "Mã tour: " + ma_tour, parent=root)

    ds_tour = [TourNoiDia("ND01", "Đà Nẵng - Hội An - Bà Nà Hills", "Đà Nẵng", 3, "2026-12-20", 3200000, 25, 200000),
               TourQuocTe("QT02", "Singapore", "Singapore", 3, "2027-01-05", 8900000, 20, 1500000),
               TourNoiDia("ND03", "Đà Lạt", "Đà Lạt", 2, "2026-12-25", 2000000, 5, 0, 5)]
    for i in range(len(ds_tour)):
        root.columnconfigure(i, weight=1, uniform="tour")
        TourCard(root, ds_tour[i], xem_chi_tiet_mau).grid(row=0, column=i, sticky="nsew", padx=8, pady=15)
    root.mainloop()
