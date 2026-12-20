import unittest

from analyzer import count_by_status



class TestCountByStatus(unittest.TestCase):
    def test_mixed_requests(self):
        requests = [
            {"status": "новая"},
            {"status": "в работе"},
            {"status": "готово"},
            {},
        ]

        actual = count_by_status(requests)

        expected = {
            "новая": 1,
            "в работе": 1,
            "готово": 1,
            "без статуса": 1,
            "пустой статус": 0,
            "неизвестный статус": 0,
            "статус null": 0,
        }

        self.assertEqual(actual, expected)
        
    def test_empty_requests(self):
        requests = []

        actual = count_by_status(requests)

        expected = {
            "новая": 0,
            "в работе": 0,
            "готово": 0,
            "без статуса": 0,
            "пустой статус": 0,
            "неизвестный статус": 0,
            "статус null": 0,
        }

        self.assertEqual(actual, expected)
    def test_special_statuses(self):    
        requests = [
            {"status": "новая"},
            {"status": "в работе"},
            {"status": "готово"},
            {"status": ""},
            {"status": None},
            {"status": "неизвестный статус"},
        ]

        actual = count_by_status(requests)

        expected = {
            "новая": 1,
            "в работе": 1,
            "готово": 1,
            "без статуса": 0,
            "пустой статус": 1,
            "неизвестный статус": 1,
            "статус null": 1,
        }

        self.assertEqual(actual, expected)    