from lab import *

result = allocate(101, {'support': 1, 'platform': 1, 'training': 1})
print(result)
print('Reconciled cents:', sum(result.values()))
