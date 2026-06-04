from prometheus_client import start_http_server, Counter
import time

prediction_total = Counter(
    "prediction_total",
    "Total Prediction"
)

prediction_positive = Counter(
    "prediction_positive",
    "Positive Prediction"
)

prediction_negative = Counter(
    "prediction_negative",
    "Negative Prediction"
)

print("Prometheus Exporter Running...")
print("http://localhost:8000")

start_http_server(8000)

while True:

    cmd = input(
        "\nInput metric (+ / - / q): "
    )

    if cmd == "+":
        prediction_total.inc()
        prediction_positive.inc()
        print("Positive +1")
    elif cmd == "-":
        prediction_total.inc()
        prediction_negative.inc()
        print("Negative +1")
    elif cmd.lower() == "q":
        break
