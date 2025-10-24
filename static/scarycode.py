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

app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
  return FileResponse("static/index.html")

def main():
    print("Click the button to see if you get a trick or treat!")

    if "witch":
        print("You get a trick!")
    elif "princess":
        print("You get a treat!")
    elif "ghost":
        print("You get a trick!")
    elif "angel":
        print("You get a treat!")
    elif "zombie":
        print("You get a trick!")
    elif "cat":
        print("You get a treat!")
    elif "alien":
        print("You get a trick!")
    elif "vampire":
        print("You get a treat!")
    else:
        print("You get a trick!")

if __name__ == "__main__":
    main()