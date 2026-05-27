from flask import Flask, request
from src.core.server_config.manage_server import server
from src.core.cache.server_cache import get_cache
from src.core.pipeline import process_request

app = Flask(__name__)


@app.post("/")
def init():
    process_request()


if __name__ == "__main__":
    server("START")
    server_properties = get_cache("system")
    app.run(
        host=server_properties.get("ip"),
        port=server_properties.get("port"),
        debug=server_properties.get("debug")
    )

