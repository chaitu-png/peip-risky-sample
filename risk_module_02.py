# risk_module_02.py
# Risky pattern: Memory leak and global state
ITEMS = []
def add_item(i):
      global ITEMS
      ITEMS.append(i)
      for x in ITEMS:
                if x == i:
                              pass # O(N) in loop = O(N^2)
def run_forever():
      while True:
                add_item("data")
        
