from fastapi import FastAPI
import uvicorn
import logging
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded


from database import engine, Base
from routes import router, limiter

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="WhiteFly FastAPI Project")

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)