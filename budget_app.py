class Category:
    def __init__(self, name):
        self.name = name 
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True 
        return False
        
    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def transfer(self, amount, budget_category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {budget_category.name}')
            budget_category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False
    def __str__(self):
        title = self.name.center(30, '*')
        lines = ''
        for item in self.ledger:
            description = item['description'][:23]
            amount = f"{item['amount']:.2f}".rjust(7)
            lines += description.ljust(23) + amount + '\n'
        total = f"Total: {self.get_balance():.2f}"
        return title + '\n' + lines + total


def create_spend_chart(categories):
    spent_list = []
    for category in categories:
        spent = 0
        for item in category.ledger:
            if item['amount'] < 0:
                spent += abs(item['amount'])
        spent_list.append(spent)

    total_spent = sum(spent_list)
    
    
    if total_spent == 0:
        percentages = [0] * len(categories)
    else:
        
        percentages = [int(round(spent / total_spent, 4) * 100) // 10 * 10 for spent in spent_list]

    title = 'Percentage spent by category'
    chart = title + '\n'
    
    
    for i in range(100, -1, -10):
        row = str(i).rjust(3) + '| '
        for percentage in percentages:
            if percentage >= i:
                row += 'o  '
            else:
                row += '   '
        chart += row + '\n'
    
    
    chart += '    ' + '-' * (3 * len(categories) + 1) + '\n'
    
    
    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        row = '     '
        for category in categories:
            if i < len(category.name):
                row += category.name[i] + '  '
            else:
                row += '   '
        chart += row + '\n'
    
    
    return chart.rstrip('\n')
