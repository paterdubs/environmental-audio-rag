"""Số phần trăm suy ra từ hai số có trong báo cáo: mức tăng tương đối của LBR chính.

Người dùng (21/12) muốn slide nói rõ LBR cải thiện bao nhiêu phần trăm. Báo cáo v3 chỉ ghi số tuyệt
đối (F1 0,1806 → 0,2965), nên mức tăng tương đối là phép tính trên hai số đó, không phải số đo mới.
Mỗi số khai báo ở đây kèm hai số gốc; `check_numbers` và `check_sync` chỉ chấp nhận phần trăm suy
ra khi cả hai số gốc có trong tài liệu đối chiếu và phép tính ra đúng số đó.
"""

from __future__ import annotations

import re

# (trước, sau) dạng viết trong báo cáo: F1 micro ngoài mẫu, F1 micro và macro trên tập kiểm tra.
RELATIVE_GAINS = (
    ("0,2342", "0,3332"),
    ("0,1806", "0,2965"),
    ("0,1366", "0,2356"),
)


def relative_gain(before: str, after: str) -> int:
    """Mức tăng tương đối, phần trăm làm tròn: 0,1806 → 0,2965 cho 64."""
    old, new = (float(value.replace(",", ".")) for value in (before, after))
    return round((new - old) / old * 100)


def _present(token: str, text: str) -> bool:
    return re.search(r"(?<![\d,.])" + re.escape(token) + r"(?![\d])", text) is not None


def percent_tokens(reference: str) -> set[str]:
    """Các phần trăm suy ra hợp lệ ("64%") khi cả hai số gốc có trong `reference`."""
    return {f"{relative_gain(before, after)}%" for before, after in RELATIVE_GAINS
            if _present(before, reference) and _present(after, reference)}


__all__ = ["RELATIVE_GAINS", "percent_tokens", "relative_gain"]
