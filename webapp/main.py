from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
import cv2
import numpy as np
import io
from datetime import datetime
from typing import List, Dict
import uvicorn
app = FastAPI()
history: List[Dict] = []



@app.post("/upload")
async def upload_image(file: UploadFile):
   
    
    contents = await file.read()
    if not contents:
        raise HTTPException(400, "file is empty")
    try:
       # resize image
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

        # convert to bytes
        _, compressed = cv2.imencode('.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 80])
        compressed_bytes = compressed.tobytes()
       

        #add history
        history.append({
                "filename": file.filename,
                "timestamp": datetime.now()
            })
        # response with image
        return StreamingResponse(io.BytesIO(compressed_bytes))
            

        # get error in backende
    except Exception as e:
        raise HTTPException(500, str(e))


@app.get("/history")
async def get_history():
    return {
        "total": len(history),
        "images": history
    }


if __name__ == "__main__":
    
    uvicorn.run(app, host="0.0.0.0", port=8000)