import unittest
from app import order_tickets

class TicketTests(unittest.TestCase):
    def test_critical_first(self):
        tickets = [{'priority': 'normal'}, {'priority': 'critical'}]
        self.assertEqual(order_tickets(tickets)[0]['priority'], 'critical')

    def test_empty(self):
        self.assertEqual(order_tickets([]), [])
