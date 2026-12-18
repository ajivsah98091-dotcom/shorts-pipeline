pip install -q "kokoro-onnx==0.4.9"
python3 ~/kit/voice_kokoro.py ~/kit/usvseu_38/script.txt /tmp/x.mp3
python3 ~/kit/voice_bench.py ~/kit/usvseu_38/script.txt ~/kit/usvseu_37/script.txt ~/kit/usvseu_35/script.txt
