# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 22:21:25 2026

@author: GBC
"""

from datetime import datetime
import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
  sys.path.insert(0, ROOT_DIR)

try:
  from tkcalendar import DateEntry

  CO_DATE_ENTRY = True
except ImportError:
  CO_DATE_ENTRY = False

from controllers.tour_manager import QuanLyTour
from models.tour import TourNoiDia, TourQuocTe

MAU_NEN = "#F1F5F9"
MAU_CHU_DAO = "#12465B"
MAU_PHU = "#29667B"
MAU_CHU = "#334155"
MAU_TRANG = "#FFFFFF"
MAU_XOA = "#DC2626"
MAU_NHAP_LAI = "#E2E8F0"


def dinh_dang_ngay_hien_thi(ngay_str):
  if not ngay_str:
    return ""
  s = str(ngay_str).strip()
  for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
    try:
      return datetime.strptime(s, fmt).strftime("%d/%m/%Y")
    except ValueError:
      continue
  return s


class GiaoDienTour(tk.Frame):

  def __init__(self, parent, quan_ly_tour):
    super().__init__(parent, bg=MAU_NEN)
    self.quan_ly_tour = quan_ly_tour
    self.ma_tour_dang_sua = None

    self.tao_giao_dien()
    self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach())

  def tao_giao_dien(self):
    tk.Label(
        self,
        text="QUẢN LÝ TOUR DU LỊCH",
        font=("Arial", 22, "bold"),
        bg=MAU_NEN,
        fg=MAU_CHU_DAO,
    ).pack(anchor="w", padx=20, pady=(15, 5))

    form = tk.Frame(self, bg=MAU_TRANG)
    form.pack(fill="x", padx=20, pady=(5, 10))

    tk.Label(
        form,
        text="Thông tin tour",
        font=("Arial", 14, "bold"),
        bg=MAU_TRANG,
        fg=MAU_CHU_DAO,
    ).grid(row=0, column=0, columnspan=4, sticky="w", padx=15, pady=(10, 5))

    def them_nhan(r, c, chu):
      tk.Label(
          form, text=chu, font=("Arial", 11), bg=MAU_TRANG, fg=MAU_CHU
      ).grid(row=r, column=c, sticky="w", padx=15, pady=5)

    def them_entry(r, c):
      e = tk.Entry(form, font=("Arial", 11))
      e.grid(row=r, column=c, sticky="ew", padx=15, pady=5, ipady=3)
      return e

    them_nhan(1, 0, "Mã tour")
    self.ent_ma = them_entry(1, 1)

    them_nhan(1, 2, "Tên tour")
    self.ent_ten = them_entry(1, 3)

    them_nhan(2, 0, "Điểm đến")
    self.ent_diem_den = them_entry(2, 1)

    them_nhan(2, 2, "Loại tour")
    self.cbb_loai = ttk.Combobox(
        form,
        values=["NoiDia", "QuocTe"],
        state="readonly",
        font=("Arial", 11),
    )
    self.cbb_loai.set("NoiDia")
    self.cbb_loai.grid(row=2, column=3, sticky="ew", padx=15, pady=5, ipady=2)
    self.cbb_loai.bind("<<ComboboxSelected>>", self.cap_nhat_nhan_chi_phi)

    them_nhan(3, 0, "Số ngày")
    self.ent_so_ngay = them_entry(3, 1)

    them_nhan(3, 2, "Ngày khởi hành")
    if CO_DATE_ENTRY:
      self.ent_ngay_kh = DateEntry(
          form, font=("Arial", 11), date_pattern="dd/mm/yyyy"
      )
      self.ent_ngay_kh.grid(
          row=3, column=3, sticky="ew", padx=15, pady=5, ipady=2
      )
    else:
      self.ent_ngay_kh = them_entry(3, 3)

    them_nhan(4, 0, "Giá cơ bản (VNĐ)")
    self.ent_gia = them_entry(4, 1)

    them_nhan(4, 2, "Số chỗ tối đa")
    self.ent_so_cho = them_entry(4, 3)

    self.lbl_chi_phi_rieng = tk.Label(
        form,
        text="Phụ thu nội địa (VNĐ)",
        font=("Arial", 11),
        bg=MAU_TRANG,
        fg=MAU_CHU,
    )
    self.lbl_chi_phi_rieng.grid(row=5, column=0, sticky="w", padx=15, pady=5)
    self.ent_chi_phi_rieng = them_entry(5, 1)

    them_nhan(5, 2, "Từ khóa tìm kiếm")
    self.ent_tim_kiem = them_entry(5, 3)
    self.ent_tim_kiem.bind("<Return>", lambda e: self.tim_kiem_tour())

    form.columnconfigure(1, weight=1)
    form.columnconfigure(3, weight=1)

    khung_nut = tk.Frame(self, bg=MAU_NEN)
    khung_nut.pack(fill="x", padx=20, pady=(0, 10))

    self.tao_nut(khung_nut, "Thêm", MAU_CHU_DAO, self.them_tour)
    self.tao_nut(khung_nut, "Sửa", MAU_PHU, self.sua_tour)
    self.tao_nut(khung_nut, "Xóa", MAU_XOA, self.xoa_tour)
    self.tao_nut(
        khung_nut, "Nhập lại", MAU_NHAP_LAI, self.nhap_lai, mau_chu=MAU_CHU
    )
    self.tao_nut(khung_nut, "Tìm kiếm", MAU_PHU, self.tim_kiem_tour)
    self.tao_nut(
        khung_nut,
        "Tất cả",
        MAU_NHAP_LAI,
        lambda: self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach()),
        mau_chu=MAU_CHU,
    )

    khung_bang = tk.Frame(self, bg=MAU_TRANG)
    khung_bang.pack(fill="both", expand=True, padx=20, pady=(0, 15))

    tk.Label(
        khung_bang,
        text="Danh sách tour",
        font=("Arial", 14, "bold"),
        bg=MAU_TRANG,
        fg=MAU_CHU_DAO,
    ).pack(anchor="w", padx=15, pady=8)

    khung_duoi = tk.Frame(khung_bang, bg=MAU_TRANG)
    khung_duoi.pack(fill="both", expand=True, padx=15, pady=(0, 12))

    cot = (
        "ma",
        "ten",
        "loai",
        "diem_den",
        "so_ngay",
        "ngay_kh",
        "gia_ve",
        "cho",
        "chi_phi",
    )
    tieu_de_cot = [
        "Mã tour",
        "Tên tour",
        "Loại",
        "Điểm đến",
        "Số ngày",
        "Ngày KH",
        "Giá vé",
        "Chỗ (Đặt/Tối đa)",
        "Phụ thu / Visa",
    ]
    do_rong = [80, 190, 80, 120, 75, 100, 120, 115, 120]

    self.bang = ttk.Treeview(
        khung_duoi, columns=cot, show="headings", selectmode="browse"
    )
    for i, c in enumerate(cot):
      self.bang.heading(c, text=tieu_de_cot[i])
      self.bang.column(c, width=do_rong[i], anchor="w")

    thanh_cuon = ttk.Scrollbar(
        khung_duoi, orient="vertical", command=self.bang.yview
    )
    self.bang.configure(yscrollcommand=thanh_cuon.set)
    thanh_cuon.pack(side="right", fill="y")
    self.bang.pack(side="left", fill="both", expand=True)
    self.bang.bind("<<TreeviewSelect>>", self.chon_dong)

  def tao_nut(self, parent, ten, mau, lenh, mau_chu="white"):
    tk.Button(
        parent,
        text=ten,
        bg=mau,
        fg=mau_chu,
        font=("Arial", 11),
        width=11,
        height=2,
        relief="flat",
        command=lenh,
    ).pack(side="left", padx=(0, 8))

  def cap_nhat_nhan_chi_phi(self, event=None):
    if self.cbb_loai.get() == "QuocTe":
      self.lbl_chi_phi_rieng.config(text="Phí visa (VNĐ)")
    else:
      self.lbl_chi_phi_rieng.config(text="Phụ thu nội địa (VNĐ)")

  def _lay_ngay_kh_luu(self):
    if CO_DATE_ENTRY:
      raw = self.ent_ngay_kh.get_date().strftime("%Y-%m-%d")
    else:
      raw = self.ent_ngay_kh.get().strip()
    return self.quan_ly_tour.chuan_hoa_ngay(raw)

  def _dat_ngay_kh_hien_thi(self, ngay_str):
    ngay_dd_mm_yyyy = dinh_dang_ngay_hien_thi(ngay_str)
    if CO_DATE_ENTRY:
      try:
        dt = datetime.strptime(ngay_dd_mm_yyyy, "%d/%m/%Y").date()
        self.ent_ngay_kh.set_date(dt)
        return
      except ValueError:
        pass
    self.ent_ngay_kh.delete(0, tk.END)
    self.ent_ngay_kh.insert(0, ngay_dd_mm_yyyy)

  def _doc_form(self, kiem_tra_ma=True):
    ma = self.ent_ma.get().strip()
    ten = self.ent_ten.get().strip()
    diem_den = self.ent_diem_den.get().strip()
    loai = self.cbb_loai.get().strip()
    so_ngay_str = self.ent_so_ngay.get().strip()
    gia_str = self.ent_gia.get().strip()
    so_cho_str = self.ent_so_cho.get().strip()
    chi_phi_str = self.ent_chi_phi_rieng.get().strip() or "0"

    if kiem_tra_ma and not ma:
      messagebox.showwarning("Cảnh báo", "Vui lòng nhập mã tour.")
      return None
    if not ten:
      messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên tour.")
      return None
    if not diem_den:
      messagebox.showwarning("Cảnh báo", "Vui lòng nhập điểm đến.")
      return None

    try:
      so_ngay = int(so_ngay_str)
      so_cho = int(so_cho_str)
      gia_co_ban = float(gia_str)
      chi_phi_rieng = float(chi_phi_str)
    except ValueError:
      messagebox.showwarning(
          "Cảnh báo",
          "Số ngày, số chỗ tối đa, giá cơ bản và phụ thu/visa phải là số hợp"
          " lệ.",
      )
      return None

    if so_ngay <= 0 or so_cho <= 0 or gia_co_ban <= 0 or chi_phi_rieng < 0:
      messagebox.showwarning(
          "Cảnh báo",
          "Số ngày, số chỗ và giá cơ bản phải lớn hơn 0; phụ thu/visa không"
          " được âm.",
      )
      return None

    try:
      ngay_luu = self._lay_ngay_kh_luu()
    except ValueError as loi:
      messagebox.showwarning("Cảnh báo", str(loi))
      return None

    return {
        "ma_tour": ma,
        "ten_tour": ten,
        "diem_den": diem_den,
        "loai_tour": loai,
        "so_ngay": so_ngay,
        "ngay_khoi_hanh": ngay_luu,
        "gia_co_ban": gia_co_ban,
        "so_cho_toi_da": so_cho,
        "chi_phi_rieng": chi_phi_rieng,
    }

  def them_tour(self):
    du_lieu = self._doc_form(kiem_tra_ma=True)
    if du_lieu is None:
      return

    try:
      if du_lieu["loai_tour"] == "QuocTe":
        tour_moi = TourQuocTe(
            du_lieu["ma_tour"],
            du_lieu["ten_tour"],
            du_lieu["diem_den"],
            du_lieu["so_ngay"],
            du_lieu["ngay_khoi_hanh"],
            du_lieu["gia_co_ban"],
            du_lieu["so_cho_toi_da"],
            du_lieu["chi_phi_rieng"],
        )
      else:
        tour_moi = TourNoiDia(
            du_lieu["ma_tour"],
            du_lieu["ten_tour"],
            du_lieu["diem_den"],
            du_lieu["so_ngay"],
            du_lieu["ngay_khoi_hanh"],
            du_lieu["gia_co_ban"],
            du_lieu["so_cho_toi_da"],
            du_lieu["chi_phi_rieng"],
        )
    except ValueError as loi:
      messagebox.showwarning("Cảnh báo", str(loi))
      return

    if self.quan_ly_tour.them_tour(tour_moi):
      messagebox.showinfo("Thành công", "Đã thêm tour và lưu vào JSON.")
      self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach())
      self.nhap_lai()
    else:
      messagebox.showerror(
          "Lỗi",
          "Không thể thêm tour (trùng mã tour, dữ liệu không hợp lệ hoặc lỗi"
          " lưu JSON).",
      )

  def sua_tour(self):
    ma_tour = self.ma_tour_dang_sua or self.ent_ma.get().strip()
    if not ma_tour:
      messagebox.showwarning("Cảnh báo", "Vui lòng chọn một tour để sửa.")
      return

    tour_hien_tai = self.quan_ly_tour.lay_tour_theo_ma(ma_tour)
    if tour_hien_tai is None:
      messagebox.showwarning(
          "Cảnh báo", f"Không tìm thấy tour có mã '{ma_tour}'."
      )
      return

    du_lieu = self._doc_form(kiem_tra_ma=False)
    if du_lieu is None:
      return

    thong_tin_moi = {
        "ten_tour": du_lieu["ten_tour"],
        "diem_den": du_lieu["diem_den"],
        "so_ngay": du_lieu["so_ngay"],
        "ngay_khoi_hanh": du_lieu["ngay_khoi_hanh"],
        "gia_co_ban": du_lieu["gia_co_ban"],
        "so_cho_toi_da": du_lieu["so_cho_toi_da"],
    }
    if isinstance(tour_hien_tai, TourQuocTe):
      thong_tin_moi["phi_visa"] = du_lieu["chi_phi_rieng"]
    else:
      thong_tin_moi["phu_thu"] = du_lieu["chi_phi_rieng"]

    if self.quan_ly_tour.cap_nhat_tour(ma_tour, thong_tin_moi):
      messagebox.showinfo("Thành công", "Đã cập nhật tour và lưu vào JSON.")
      self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach())
      self.nhap_lai()
    else:
      messagebox.showerror(
          "Lỗi",
          "Không thể cập nhật tour (kiểm tra ràng buộc số chỗ/số ngày hoặc lỗi"
          " lưu JSON).",
      )

  def xoa_tour(self):
    ma_tour = self.ma_tour_dang_sua or self.ent_ma.get().strip()
    if not ma_tour:
      messagebox.showwarning("Cảnh báo", "Vui lòng chọn một tour để xóa.")
      return

    if messagebox.askyesno(
        "Xác nhận", f"Bạn có chắc muốn xóa tour '{ma_tour}'?"
    ):
      if self.quan_ly_tour.xoa_tour(ma_tour):
        messagebox.showinfo("Thành công", "Đã xóa tour và lưu vào JSON.")
        self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach())
        self.nhap_lai()
      else:
        messagebox.showerror(
            "Lỗi",
            "Không thể xóa tour (tour đang có khách đặt, có phiếu liên kết"
            " hoặc lỗi lưu JSON).",
        )

  def tim_kiem_tour(self):
    tu_khoa = self.ent_tim_kiem.get().strip()
    if not tu_khoa:
      self.tai_danh_sach(self.quan_ly_tour.lay_danh_sach())
      return

    theo_diem_den = self.quan_ly_tour.tim_kiem(diem_den=tu_khoa)
    ket_qua = list(theo_diem_den)
    da_co = {t.ma_tour for t in ket_qua}

    for t in self.quan_ly_tour.lay_danh_sach():
      if t.ma_tour not in da_co and (
          tu_khoa.lower() in t.ma_tour.lower()
          or tu_khoa.lower() in t.ten_tour.lower()
      ):
        ket_qua.append(t)
        da_co.add(t.ma_tour)

    self.tai_danh_sach(ket_qua)

  def nhap_lai(self):
    self.ma_tour_dang_sua = None
    self.ent_ma.config(state="normal")
    for e in (
        self.ent_ma,
        self.ent_ten,
        self.ent_diem_den,
        self.ent_so_ngay,
        self.ent_gia,
        self.ent_so_cho,
        self.ent_chi_phi_rieng,
        self.ent_tim_kiem,
    ):
      e.delete(0, tk.END)
    self.cbb_loai.set("NoiDia")
    self.cap_nhat_nhan_chi_phi()
    for dong in self.bang.selection():
      self.bang.selection_remove(dong)

  def chon_dong(self, event):
    chon = self.bang.selection()
    if not chon:
      return
    ma_tour = self.bang.item(chon[0], "values")[0]
    tour = self.quan_ly_tour.lay_tour_theo_ma(ma_tour)
    if tour is None:
      return

    self.ma_tour_dang_sua = tour.ma_tour
    self.ent_ma.config(state="normal")
    self.ent_ma.delete(0, tk.END)
    self.ent_ma.insert(0, tour.ma_tour)
    self.ent_ma.config(state="disabled")

    self.ent_ten.delete(0, tk.END)
    self.ent_ten.insert(0, tour.ten_tour)

    self.ent_diem_den.delete(0, tk.END)
    self.ent_diem_den.insert(0, tour.diem_den)

    if isinstance(tour, TourQuocTe):
      self.cbb_loai.set("QuocTe")
      self.ent_chi_phi_rieng.delete(0, tk.END)
      self.ent_chi_phi_rieng.insert(0, str(tour.phi_visa))
    else:
      self.cbb_loai.set("NoiDia")
      self.ent_chi_phi_rieng.delete(0, tk.END)
      self.ent_chi_phi_rieng.insert(0, str(tour.phu_thu))
    self.cap_nhat_nhan_chi_phi()

    self.ent_so_ngay.delete(0, tk.END)
    self.ent_so_ngay.insert(0, str(tour.so_ngay))

    self._dat_ngay_kh_hien_thi(tour.ngay_khoi_hanh)

    self.ent_gia.delete(0, tk.END)
    self.ent_gia.insert(0, str(tour.gia_co_ban))

    self.ent_so_cho.delete(0, tk.END)
    self.ent_so_cho.insert(0, str(tour.so_cho_toi_da))

  def tai_danh_sach(self, ds_tour):
    for dong in self.bang.get_children():
      self.bang.delete(dong)

    for tour in ds_tour:
      if isinstance(tour, TourQuocTe):
        loai_chu = "Quốc tế"
        chi_phi = f"{tour.phi_visa:,.0f} VNĐ"
      else:
        loai_chu = "Nội địa"
        chi_phi = f"{tour.phu_thu:,.0f} VNĐ"

      self.bang.insert(
          "",
          "end",
          values=(
              tour.ma_tour,
              tour.ten_tour,
              loai_chu,
              tour.diem_den,
              tour.so_ngay,
              dinh_dang_ngay_hien_thi(tour.ngay_khoi_hanh),
              f"{tour.tinh_gia_ve():,.0f} VNĐ",
              f"{tour.so_cho_da_dat}/{tour.so_cho_toi_da}",
              chi_phi,
          ),
      )


if __name__ == "__main__":
    root = tk.Tk()
    root.title("TRAVEL TOUR - Quản lý tour")
    root.geometry("1200x700")

    duong_dan_test = os.path.join(ROOT_DIR, "data", "test_tour_view.json")
    ql = QuanLyTour(duong_dan_test)
    view = GiaoDienTour(root, ql)
    view.pack(fill="both", expand=True)
    root.mainloop()