"""
UNIT TEST CHO CHỨC NĂNG TÍNH LƯƠNG RIKKEI ESPORTS
Sử dụng thư viện unittest tiêu chuẩn để bảo vệ logic cốt lõi.
"""

import unittest
from main import calculate_actual_pay


class TestPayrollCalculation(unittest.TestCase):

    def test_calculate_pay_for_active_player(self):
        """Test Case 1: Tuyển thủ Active -> Trả về chuẩn xác 100% lương gốc"""
        active_player = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }
        actual_pay = calculate_actual_pay(active_player)
        self.assertEqual(actual_pay, 5000.0, "Lỗi logic: Tuyển thủ Active phải nhận đủ 100% lương gốc.")

    def test_calculate_pay_for_benched_player(self):
        """Test Case 2: Tuyển thủ Benched -> Khấu trừ và trả về đúng 50% lương gốc"""
        benched_player = {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
        actual_pay = calculate_actual_pay(benched_player)
        self.assertEqual(actual_pay, 3000.0, "Lỗi logic: Tuyển thủ Benched chỉ được tính 50% lương gốc.")


if __name__ == "__main__":
    unittest.main()