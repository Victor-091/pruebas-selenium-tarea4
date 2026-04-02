import pytest
import os

def run_tests():
    """Ejecuta todas las pruebas y genera reporte HTML"""
    
    os.makedirs("reports", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    
    pytest.main([
        "tests/",
        "-v",
        "--html=reports/reporte_pruebas.html",
        "--self-contained-html",
        "--capture=sys",
        "-s"
    ])
    
    print("\n✅ Pruebas completadas")
    print(f"📊 Reporte generado: reports/reporte_pruebas.html")
    print(f"📸 Capturas guardadas: screenshots/")

if __name__ == "__main__":
    run_tests()
