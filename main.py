import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import db
from vistas import router as vistas_router

DATABASE_URL = "postgresql://neondb_owner:npg_QFPV5GeC8AqN@ep-bitter-base-ay4eydl8-pooler.c-5.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"



@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.connect(DATABASE_URL)
    yield
    await db.close()

app = FastAPI(lifespan=lifespan)

app.include_router(vistas_router)

