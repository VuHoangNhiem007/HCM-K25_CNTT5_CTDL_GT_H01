
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    # Cho đơn giặt cuối hàng rời hàng
    assert q.roi_hang("DG-333") is True

    # Thêm một đơn giặt mới
    q.enqueue("DG-444")

    # Kiểm tra thứ tự các đơn giặt trong hàng
    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()

    q.enqueue("DG-111")
    q.enqueue("DG-222")

    # Cho đơn giặt đầu hàng rời hàng
    assert q.roi_hang("DG-111") is True

    # Kiểm tra đơn giặt được dequeue tiếp theo
    assert q.dequeue() == "DG-222"
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
