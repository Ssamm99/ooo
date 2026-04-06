import re

class ClasificadorDatos:
    def __init__(self):
        self.patrones = {
            'RESTRINGIDO': [
                r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b', # Tarjeta de crédito original
                r'\b\d{11}\b',                                  # NSS Mexicano (11 dígitos exactos)
                r'\b[A-Z]{6}\d{8}[A-Z]\d{3}\b'                  # Clave de Elector INE (18 caracteres)
            ],
            'CONFIDENCIAL': [
                r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', # Email original
                r'\b[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d\b',            # CURP 
                r'\b[A-Z&Ñ]{4}\d{6}[A-Z0-9]{3}\b'                      # RFC Persona Física
            ],
            'INTERNO': [
                r'\binterno\b',
                r'\bconfidencial\b',
                r'\bpropietario\b'
            ],
            'PUBLICO': []
        }

    def clasificar(self, texto):
        resultado = {
            'texto': texto[:50] + '...', 
            'clasificacion': 'PUBLICO', 
            'razon': 'Sin patrones sensibles'
        }
        for nivel, patrones in self.patrones.items():
            for patron in patrones:
                if re.search(patron, texto, re.IGNORECASE):
                    resultado['clasificacion'] = nivel
                    resultado['razon'] = f'Patron detectado: {patron}'
                    return resultado
        return resultado

if __name__ == "__main__":
    clasificador = ClasificadorDatos()
    
    # 1. Prueba con un documento que contiene un NSS (Seguro Social)
    texto_rh = "El empleado Miguel Pedraza con NSS 12345678901 firmo su contrato hoy."
    resultado_1 = clasificador.clasificar(texto_rh)
    
    # 2. Prueba con un documento que contiene un CURP
    texto_cv = "El candidato Haddad Pierre presento su documento con CURP ABCD123456HDFRST09 para el expediente."
    resultado_2 = clasificador.clasificar(texto_cv)
    
    print("=" * 60)
    print("CLASIFICADOR DE DATOS - PRUEBAS MÉXICO")
    print("=" * 60)
    print(f"\nDocumento 1:\nTexto analizado: {resultado_1['texto']}")
    print(f"Clasificación asignada: {resultado_1['clasificacion']}")
    print(f"Razón: {resultado_1['razon']}")
    
    print(f"\nDocumento 2:\nTexto analizado: {resultado_2['texto']}")
    print(f"Clasificación asignada: {resultado_2['clasificacion']}")
    print(f"Razón: {resultado_2['razon']}")
    print("\n" + "=" * 60)