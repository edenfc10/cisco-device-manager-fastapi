from fastapi import FastAPI, HTTPException
from database import get_connection
from schemas import device_create, device_response

app = FastAPI()

@app.post("/devices/", response_model=device_response)
def create_new_device(device: device_create):
    # 1. התחברות ל-DB
    conn = get_connection()
    if conn is None:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        

        query = """
            INSERT INTO devices (device_name, extension, model, ip_address) 
            VALUES (%s, %s, %s, %s) RETURNING id;
        """
        
        cursor.execute(query, (
            device.device_name, 
            device.extension, 
            device.model, 
            device.ip_address
        ))
        
        # 4. שמירת השינויים וקבלת ה-ID החדש
        new_id = cursor.fetchone()[0]
        conn.commit()
        
        return {"id": new_id, "status": "Device created successfully in Postgres!"}
    
    except Exception as e:
        conn.rollback() # ביטול פעולה במקרה של שגיאה
        raise HTTPException(status_code=400, detail=f"Error: {str(e)}")
    
    finally:
        # 5. סגירת החיבור (חובה לפי הנוהל!)
        cursor.close()
        conn.close()