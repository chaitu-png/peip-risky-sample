def recursive_disaster(n):
      # DANGEROUS: No base case, leads to stack overflow
      return recursive_disaster(n + 1)

if __name__ == "__main__":
      recursive_disaster(0)
