PRIORITY = {'critical': 0, 'high': 1, 'normal': 2}

def order_tickets(tickets):
    return sorted(
        tickets,
        key=lambda t:(
            PRIORITY[T['priority']],
            t.get('id','')
        )
    )

if __name__ == '__main__':
    tickets = [{'id': 'SD-1', 'priority': 'normal'},
               {'id': 'SD-2', 'priority': 'critical'}]
    for ticket in order_tickets(tickets):
        print(ticket['id'], ticket['priority'])
