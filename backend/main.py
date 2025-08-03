from fastapi import FastAPI
from pydantic import BaseModel
from agent.core import DevOpsAgent
from agent.plugins import docker

app = FastAPI()
agent = DevOpsAgent()

class Command(BaseModel):
    prompt: str

@app.post("/think")
def think(cmd: Command):
    return {"response": agent.think(cmd.prompt)}

@app.get("/docker/containers")
def containers():
    return {"containers": docker.list_containers()}
