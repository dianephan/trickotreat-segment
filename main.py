from fastapi import FastAPI, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from contextlib import asynccontextmanager
import ldclient
from ldclient import Context
from ldclient.config import Config
import os
from dotenv import load_dotenv
import uuid
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
 ld_sdk_key = os.getenv("LAUNCHDARKLY_SDK_KEY")
 ldclient.set_config(Config(ld_sdk_key))
 yield
 ldclient.get().close()

# Add the new lifespan parameter
app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
  # Always serve the dynamic version with costume input
  return FileResponse("static/index.html")

@app.get("/api/check-costume")
async def check_costume(costume: str = Query(..., description="Halloween costume to check")):
  """API endpoint to check if a costume should show trick or treat"""
  random_number = uuid.uuid4()
  context = Context.builder(str(random_number)).set("costume", costume).build()
  show_trick = ldclient.get().variation("halloween-flag", context, True)
  return JSONResponse({
    "is_trick": show_trick,
    "version": "trick" if show_trick else "treat"
  })
