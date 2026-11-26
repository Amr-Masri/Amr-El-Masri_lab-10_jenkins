import os
import shutil

TARGET = os.path.join(os.path.expanduser("~"), "jenkins_deploy")


def deploy():
    os.makedirs(TARGET, exist_ok=True)
    shutil.copy("app.py", TARGET)
    print("Deployed app.py to " + TARGET)


if __name__ == "__main__":
    deploy()
