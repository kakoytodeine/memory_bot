from dataclasses import dataclass
from environs import Env


@dataclass
class DataBaseConfig:
    database_url: str
    
@dataclass
class Config:
    db: DataBaseConfig
    tg_token: str
    openai_api: str
    debug: bool
    
def load_config(path: str =None) -> Config:
    env = Env()
    env.read_env(path)
    
    return Config(db=DataBaseConfig(database_url=env("DATABASE_URL")),
                  tg_token=env("TG_TOKEN"),
                  debug=env("DEBUG"),
                  openai_api=env("OPENAI_API")
                  )

config = load_config()


print(config.db.database_url)