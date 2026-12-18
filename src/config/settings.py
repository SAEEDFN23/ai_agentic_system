import os
from enum import StrEnum
from pathlib import Path
from dotenv import load_dotenv

class Enviroment(StrEnum):
    DEVELOPMENT="development"
    STAGING="staging"
    PRODUCTION="production"
    TEST="test"

def get_enviroment() -> Enviroment:
    match os.getenv("APP_ENV","development").lower():
        case "production" | "prod":
            return Enviroment.PRODUCTION
        case "testing" | "stage":
            return Enviroment.STAGING
        case "testing" | "test":
            return Enviroment.TEST
        case _:
            return Enviroment.DEVELOPMENT

def load_env_file()->str | Path | None:
    env=get_enviroment()
    print(f"loading enviroment: {env}")
    base_dir=Path(__file__).parents[2]
    env_files=[Path(base_dir,f".env.{env.value}"), Path(base_dir,".env")]
    for env_file in env_files:
        if env_file.is_file():
            load_dotenv(env_file, override=True)
            print(f"loaded enviroment from {env_file}")
            return env_file
    return None
print(get_enviroment())    


















