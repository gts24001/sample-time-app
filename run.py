from datetime import datetime
from zoneinfo import ZoneInfo

from flask import Flask

app = Flask(__name__)

# Containers run in UTC by default, so set the time zone explicitly.
TIME_ZONE = ZoneInfo("America/New_York")


@app.route('/')
def hello_world():
    return 'Hello world! Visit /time for the current time.'


@app.route('/time')
def current_time():
    return datetime.now(TIME_ZONE).strftime('%Y-%m-%d %H:%M:%S %Z')


if __name__ == '__main__':
    # 0.0.0.0 makes the app reachable from outside the container.
    app.run(host='0.0.0.0', port=8080)
