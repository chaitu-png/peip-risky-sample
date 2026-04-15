# risk_module_03.py
# Risky pattern: Insecure eval and hardcoded secrets
SEC_KEY = "AKIA-TRESHOLD-X01-SECRET"
def process_user_input(code):
      # DANGEROUS: eval of user input
      return eval(code)
  def connect_db():
        # Hardcoded credentials
        user = "admin"
        pwd = "password123"
        print(f"Logging in as {user}")
    
