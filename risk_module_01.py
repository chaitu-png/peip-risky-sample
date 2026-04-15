def risky_logic_01(data):
      # Deeply nested logic to trigger complexity alerts
      if data:
                for i in range(10):
                              if i % 2 == 0:
                                                for j in range(5):
                                                                      if j == 3:
                                                                                                try:
                                                                                                                              # Potential zero division
                                                                                                                              val = 100 / (i - j)
                                                                                                                              if val > 10:
                                                                                                                                                                for k in range(int(val)):
                                                                                                                                                                                                      print(k)
                                                                                                                                                                                          except:
                                                                                                                                                            # Dangerous: catching all exceptions silently
                                                                                                    pass
                                                                            return "Processed"
                  
