import os
import time
from datetime import datetime

def main():
    name = os.getenv("NAME", "mundo")
    print("=== AWS Batch Python Demo ===")
    print("Hora (UTC):", datetime.utcnow().isoformat())
    print("Hola,", name)

    # Simula trabajo
    for i in range(5):
        print(f"Paso {i+1}/5 ...")
        time.sleep(1)

    print("Listo ✅")

if __name__ == "__main__":
    main()