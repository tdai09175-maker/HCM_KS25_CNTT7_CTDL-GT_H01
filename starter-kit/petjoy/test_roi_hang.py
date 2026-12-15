"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("C01")
    q.enqueue("C02")
    q.enqueue("C03")

    q.roi_hang("C03")      # thú cưng cuối rời hàng
    q.enqueue("C04")       # thêm thú cưng mới

    assert q.to_list() == ["C01", "C02", "C04"]


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()

    q.enqueue("C01")
    q.enqueue("C02")

    ket_qua = q.roi_hang("C01")   # thú cưng đầu rời hàng

    assert ket_qua is True
    assert q.dequeue() == "C02"
