import subprocess

def list_containers():
    return subprocess.check_output(["docker", "ps", "-a"]).decode()

def restart_container(name):
    return subprocess.check_output(["docker", "restart", name]).decode()
