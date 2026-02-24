import psycopg2



def get_connection():
   try:
    new_connect = psycopg2.connect(
    host = "db",
    user  = "postgres",
    password = "Eden770",
    dbname = "cisco_db",
    port = "5432"
    )
    return new_connect

   except Exception as e:
      print(f"problem bro: {e}") 
      return None

   
