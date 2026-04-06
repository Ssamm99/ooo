class MatrizRiesgo:
    def __init__(self):
        self.activos = []
        self.riesgos = []

    def agregar_activo(self, nombre, valor, clasificacion):
        self.activos.append({'nombre': nombre, 'valor': valor, 'clasificacion': clasificacion})

    def evaluar_riesgo(self, activo_idx, amenaza, probabilidad, vulnerabilidad):
        activo = self.activos[activo_idx]
        impacto = self._calcular_impacto(activo, amenaza)
        riesgo = probabilidad * impacto
        self.riesgos.append({
            'activo': activo['nombre'],
            'amenaza': amenaza,
            'probabilidad': probabilidad,
            'impacto': impacto,
            'riesgo': riesgo,
            'nivel': self._nivel_riesgo(riesgo),
            'vulnerabilidad': vulnerabilidad
        })

    def _calcular_impacto(self, activo, amenaza):
        base = activo['valor']
        # Amenazas
        multiplicadores = {
            'ROBO': 1.5,
            'FUGA': 1.3,
            'MODIFICACION': 1.2,
            'DISPONIBILIDAD': 1.0,
            'RANSOMWARE': 1.8,         # Secuestro de datos (Ransomware)
            'INGENIERIA_SOCIAL': 1.4   # Engaño a empleados (Phishing)
        }
        return base * multiplicadores.get(amenaza, 1.0)

    def _nivel_riesgo(self, valor):
        if valor >= 80: return 'CRITICO'
        elif valor >= 50: return 'ALTO'
        elif valor >= 20: return 'MEDIO'
        else: return 'BAJO'

    def generar_reporte(self):
        print("="*70)
        print("MATRIZ DE RIESGO - EVALUACIÓN DE NUEVOS ACTIVOS Y AMENAZAS")
        print("="*70)
        for r in self.riesgos:
            print(f"Activo: {r['activo']} | Amenaza: {r['amenaza']}")
            print(f"Riesgo Cuantitativo: {r['riesgo']:.2f} -> Nivel: {r['nivel']}")
            print(f"Vulnerabilidad: {r['vulnerabilidad']}\n" + "-"*70)

if __name__ == "__main__":
    matriz = MatrizRiesgo()
    
    # 1. Activos relacionados al ejemplo 5 RH
    matriz.agregar_activo("Base de Datos de Recursos Humanos", 95, "CRITICO") # Índice 0
    matriz.agregar_activo("Servidor de Correos Corporativo", 85, "ALTO")        # Índice 1
    matriz.agregar_activo("MAcbook de Soporte TI (Miguel Pedraza)", 70, "MEDIO") # Índice 2

    # 2. Evaluando las 2 AMENAZAS para cada activo
    
    # Evaluaciones para el Activo 0: Base de Datos de RH
    matriz.evaluar_riesgo(0, "RANSOMWARE", 0.6, "Falta de respaldos offline (fuera de la red)")
    matriz.evaluar_riesgo(0, "INGENIERIA_SOCIAL", 0.4, "Personal de RH sin capacitación anti-phishing")

    # Evaluaciones para el Activo 1: Servidor de Correos
    matriz.evaluar_riesgo(1, "RANSOMWARE", 0.5, "Filtros de archivos adjuntos desactualizados")
    matriz.evaluar_riesgo(1, "INGENIERIA_SOCIAL", 0.7, "Ausencia de Autenticación Multifactor (MFA)")

    # Evaluaciones para el Activo 2: Macbook de Miguel Pedraza
    matriz.evaluar_riesgo(2, "RANSOMWARE", 0.3, "Antivirus sin actualización automática")
    matriz.evaluar_riesgo(2, "INGENIERIA_SOCIAL", 0.6, "Uso de contraseñas repetidas en internet")

    matriz.generar_reporte()