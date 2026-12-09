# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, messagebox

# Màu sắc theo quy chuẩn chung
MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


class GiaoDienMau(tk.Frame):
    def __init__(self, parent, quan_ly_tour=None):
        super().__init__(parent, bg=MAU_NEN)
        self.quan_ly_tour = quan_ly_tour
        self.tao_giao_dien()

    # Tạo tiêu đề, form, nút và bảng
    def tao_giao_dien(self):
        tk.Label(self, text="QUẢN LÝ KHÁCH HÀNG",
                 font=("Arial", 22, "bold"), bg=MAU_NEN,
                 fg=MAU_CHU_DAO).pack(anchor="w", padx=20, pady=(20, 5))
        tk.Label(self, text="Giao diện mẫu - chưa kết nối nghiệp vụ",
                 font=("Arial", 11), bg=MAU_NEN,
                 fg=MAU_CHU).pack(anchor="w", padx=20)

        form = tk.Frame(self, bg=MAU_TRANG)
        form.pack(fill="x", padx=20, pady=15)
        tk.Label(form, text="Thông tin khách hàng", font=("Arial", 14, "bold"),
                 bg=MAU_TRANG, fg=MAU_CHU_DAO).grid(row=0, column=0,
                 columnspan=4, sticky="w", padx=15, pady=12)

        self.ds_entry = []
        ten_cot = ["Mã khách hàng", "Họ và tên", "Số điện thoại", "Email"]
        for i in range(len(ten_cot)):
            hang = i // 2 + 1
            cot = (i % 2) * 2
            tk.Label(form, text=ten_cot[i], font=("Arial", 11),
                     bg=MAU_TRANG, fg=MAU_CHU).grid(row=hang, column=cot,
                     sticky="w", padx=15, pady=10)
            entry = tk.Entry(form, font=("Arial", 11))
            entry.grid(row=hang, column=cot + 1, sticky="ew", padx=15, pady=10, ipady=5)
            self.ds_entry.append(entry)
        form.columnconfigure(1, weight=1)
        form.columnconfigure(3, weight=1)

        khung_nut = tk.Frame(self, bg=MAU_NEN)
        khung_nut.pack(fill="x", padx=20, pady=(0, 15))
        self.tao_nut(khung_nut, "Thêm", MAU_CHU_DAO, self.them_mau)
        self.tao_nut(khung_nut, "Sửa", MAU_PHU, self.sua_mau)
        self.tao_nut(khung_nut, "Xóa", MAU_XOA, self.xoa_mau)
        self.tao_nut(khung_nut, "Nhập lại", MAU_NHAP_LAI, self.nhap_lai, MAU_CHU)

        khung_bang = tk.Frame(self, bg=MAU_TRANG)
        khung_bang.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        tk.Label(khung_bang, text="Danh sách khách hàng", font=("Arial", 14, "bold"),
                 bg=MAU_TRANG, fg=MAU_CHU_DAO).pack(anchor="w", padx=15, pady=10)
        khung_duoi = tk.Frame(khung_bang, bg=MAU_TRANG)
        khung_duoi.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        cot = ("ma", "ten", "sdt", "email")
        self.bang = ttk.Treeview(khung_duoi, columns=cot, show="headings", selectmode="browse")
        do_rong = [120, 230, 150, 250]
        for i in range(len(cot)):
            self.bang.heading(cot[i], text=ten_cot[i])
            self.bang.column(cot[i], width=do_rong[i])

        # Bổ sung: liên kết thanh cuộn với Treeview
        thanh_cuon = ttk.Scrollbar(khung_duoi, orient="vertical", command=self.bang.yview)
        self.bang.configure(yscrollcommand=thanh_cuon.set)
        thanh_cuon.pack(side="right", fill="y")
        self.bang.pack(side="left", fill="both", expand=True)
        self.bang.bind("<<TreeviewSelect>>", self.chon_dong)
        tk.Label(self, text="Dữ liệu minh họa không được lưu vào JSON.",
                 bg=MAU_NEN, fg=MAU_CHU, font=("Arial", 11)).pack(anchor="w", padx=20, pady=(0, 15))

    # Hàm tạo nút dùng chung
    def tao_nut(self, parent, ten, mau, lenh, mau_chu="white"):
        tk.Button(parent, text=ten, bg=mau, fg=mau_chu,
                  font=("Arial", 11), width=12, height=2,
                  relief="flat", command=lenh).pack(side="left", padx=(0, 10))

    # Lấy và kiểm tra thông tin nhập
    def lay_form(self):
        du_lieu = []
        for entry in self.ds_entry:
            gia_tri = entry.get().strip()
            if gia_tri == "":
                messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ thông tin.")
                return None
            du_lieu.append(gia_tri)
        return du_lieu

    def nhap_lai(self):
        for entry in self.ds_entry:
            entry.delete(0, tk.END)
        # Bổ sung: bỏ chọn dòng sau khi nhập lại
        for dong in self.bang.selection():
            self.bang.selection_remove(dong)

    # Hiển thị thông tin dòng được chọn lên form
    def chon_dong(self, event):
        chon = self.bang.selection()
        if chon:
            gia_tri = self.bang.item(chon[0], "values")
            for i in range(len(self.ds_entry)):
                self.ds_entry[i].delete(0, tk.END)
                self.ds_entry[i].insert(0, gia_tri[i])

    # Thêm, sửa, xóa giả lập trên bảng; chưa gọi manager
    def them_mau(self):
        du_lieu = self.lay_form()
        if du_lieu is None:
            return
        for dong in self.bang.get_children():
            gia_tri = self.bang.item(dong, "values")
            if gia_tri[0] == du_lieu[0]:
                messagebox.showwarning("Cảnh báo", "Mã khách hàng đã tồn tại.")
                return
        self.bang.insert("", "end", values=du_lieu)
        self.nhap_lai()

    def sua_mau(self):
        chon = self.bang.selection()
        if not chon:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn một dòng.")
            return
        du_lieu = self.lay_form()
        if du_lieu is None:
            return
        gia_tri_cu = self.bang.item(chon[0], "values")
        if du_lieu[0] != gia_tri_cu[0]:
            messagebox.showwarning("Cảnh báo", "Không thay đổi mã khách hàng.")
            return
        self.bang.item(chon[0], values=du_lieu)
        self.nhap_lai()

    def xoa_mau(self):
        chon = self.bang.selection()
        if not chon:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn một dòng.")
            return
        if messagebox.askyesno("Xác nhận", "Bạn có muốn xóa dòng đã chọn?"):
            self.bang.delete(chon[0])
            self.nhap_lai()


# Chỉ tạo cửa sổ khi chạy riêng file mẫu
if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Giao diện mẫu")
    root.geometry("970x700")
    giao_dien = GiaoDienMau(root)
    giao_dien.pack(fill="both", expand=True)
    root.mainloop()
