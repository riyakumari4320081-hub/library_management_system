def calculate_fine(late_days):
  if late_days<=0:
    return 0
  
  fine=5
  fine=late_days*fine
  return fine