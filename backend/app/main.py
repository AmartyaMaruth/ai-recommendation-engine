from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def read_root():
    return {"message:AI Recommendation Engine backend running!"}
@app.get("/status")
def status():
    return {"ok":True,"status":"Backend is live"}