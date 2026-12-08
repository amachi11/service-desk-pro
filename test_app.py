import unittest
from app import order_tickets

class TicketTests(unittest.TestCase):
    def test_critical_first(self):
        tickets = [{'priority': 'normal'}, {'priority': 'critical'}]
        self.assertEqual(order_tickets(tickets)[0]['priority'], 'critical')

    def test_empty(self):
        self.assertEqual(order_tickets([]), [])
    def test_equal_priority(self):
        tickets = [
            {'id': 'SD-2', 'priority': 'high'},
            {'id': 'SD-1', 'priority': 'high'}
        ]
        results = order_tickets(tickets)
        self.assertEqual(result[0]['id'],'SD-1')
        
