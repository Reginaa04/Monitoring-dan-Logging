# Script Prometheus Exporter - Reginaa04
import time
from prometheus_client import start_http_server, Gauge, Counter

accuracy_gauge = Gauge('ml_model_accuracy_reginaa04', 'Akurasi Model ML')
precision_gauge = Gauge('ml_model_precision_reginaa04', 'Presisi Model ML')
recall_gauge = Gauge('ml_model_recall_reginaa04', 'Recall Model ML')
f1_gauge = Gauge('ml_model_f1_score_reginaa04', 'F1-Score Model ML')
req_counter = Counter('ml_inference_requests_total_reginaa04', 'Total Permintaan Prediksi')
latency_gauge = Gauge('ml_prediction_latency_seconds_reginaa04', 'Waktu Respon Prediksi')
cpu_gauge = Gauge('system_cpu_usage_percent_reginaa04', 'Penggunaan CPU Laptop')
mem_gauge = Gauge('system_memory_usage_bytes_reginaa04', 'Penggunaan Memori RAM')
pos_counter = Counter('ml_positive_predictions_total_reginaa04', 'Total Pasien Diabetes')
neg_counter = Counter('ml_negative_predictions_total_reginaa04', 'Total Pasien Sehat')

if __name__ == '__main__':
    start_http_server(8000)
    print("Prometheus Exporter Regina aktif di http://localhost:8000")
    accuracy_gauge.set(0.90)
    while True:
        time.sleep(1)
