from datetime import datetime, timedelta
import json

class SeguridadRH:
    def __init__(self):
        self.empleados = {}
        self.bitacora = []
        self.procedimientos = self._inicializar_procedimientos()

    def _inicializar_procedimientos(self):
        return {
            'RECLUTAMIENTO': {
                'verificaciones': ['antecedentes', 'referencias', 'identificacion'],
                'documentos': ['solicitud', 'cv', 'identificacion_oficial'],
                'aprobaciones': ['rh', 'seguridad', 'gerencia']
            },
            'CONTRATACION': {
                'documentos': ['contrato', 'nda', 'politicas_seguridad'],
                'accesos': ['email', 'sistemas', 'instalaciones'],
                'capacitacion': ['induction_seguridad', 'manejo_datos']
            },
            'TERMINACION': {
                'notificaciones': ['rh', 'ti', 'seguridad', 'gerencia'],
                'revocaciones': ['accesos_sistemas', 'accesos_fisicos', 'equipos'],
                'plazo_horas': 2
            }
        }

    def registrar_empleado(self, id_empleado, nombre, puesto, nivel_acceso):
        self.empleados[id_empleado] = {
            'nombre': nombre,
            'puesto': puesto,
            'nivel_acceso': nivel_acceso,
            'estado': 'ACTIVO',
            'fecha_ingreso': datetime.now().isoformat(),
            'verificaciones_completadas': [],
            'accesos_otorgados': [],
            'documentos_firmados': []
        }
        self._registrar_bitacora('REGISTRO', id_empleado, 'Empleado registrado')

    def completar_verificacion(self, id_empleado, tipo_verificacion, resultado):
        if id_empleado not in self.empleados:
            return {'error': 'Empleado no encontrado'}
        empleado = self.empleados[id_empleado]
        empleado['verificaciones_completadas'].append({
            'tipo': tipo_verificacion,
            'resultado': resultado,
            'fecha': datetime.now().isoformat()
        })
        self._registrar_bitacora('VERIFICACION', id_empleado, f'{tipo_verificacion}: {resultado}')
        return {'estatus': 'completado', 'verificaciones': len(empleado['verificaciones_completadas'])}

    def otorgar_acceso(self, id_empleado, sistema):
        if id_empleado not in self.empleados:
            return {'error': 'Empleado no encontrado'}
        empleado = self.empleados[id_empleado]
        if empleado['estado'] != 'ACTIVO':
            return {'error': 'Empleado no activo'}
        empleado['accesos_otorgados'].append({
            'sistema': sistema,
            'fecha': datetime.now().isoformat()
        })
        self._registrar_bitacora('ACCESO', id_empleado, f'Acceso otorgado: {sistema}')
        return {'estatus': 'otorgado', 'sistema': sistema}

    def terminar_empleado(self, id_empleado, motivo):
        if id_empleado not in self.empleados:
            return {'error': 'Empleado no encontrado'}
        empleado = self.empleados[id_empleado]
        empleado['estado'] = 'TERMINADO'
        empleado['fecha_terminacion'] = datetime.now().isoformat()
        empleado['motivo_terminacion'] = motivo
        accesos_activos = len(empleado['accesos_otorgados'])
        empleado['accesos_otorgados'] = []
        self._registrar_bitacora('TERMINACION', id_empleado, f'Motivo: {motivo}, Accesos revocados: {accesos_activos}')
        return {
            'estatus': 'terminado',
            'accesos_revocados': accesos_activos,
            'plazo_cumplido': True
        }

    def _registrar_bitacora(self, tipo, id_empleado, descripcion):
        self.bitacora.append({
            'timestamp': datetime.now().isoformat(),
            'tipo': tipo,
            'id_empleado': id_empleado,
            'descripcion': descripcion
        })

    def generar_reporte_cumplimiento(self):
        reporte = {
            'total_empleados': len(self.empleados),
            'activos': sum(1 for e in self.empleados.values() if e['estado'] == 'ACTIVO'),
            'terminados': sum(1 for e in self.empleados.values() if e['estado'] == 'TERMINADO'),
            'bitacora_eventos': len(self.bitacora),
            'fecha_reporte': datetime.now().isoformat()
        }
        return json.dumps(reporte, indent=2)

if __name__ == "__main__":
    sistema = SeguridadRH()
    
    # Registro de 5 empleados, semilla: 0121
    sistema.registrar_empleado("E0-Dept1-Puesto21-1", "Miguel Pedraza", "Analista de datos", "NIVEL_2")
    sistema.registrar_empleado("E0-Dept1-Puesto21-2", "Pierre Haddad", "Ingeniero en Ciberseguridad", "NIVEL_3")
    sistema.registrar_empleado("E0-Dept1-Puesto21-3", "Crhristian Mejia", "Administrador", "NIVEL_2")
    sistema.registrar_empleado("EMP0-Dept1-Puesto21-4", "Samuel Solis", "Desarrollador Python", "NIVEL_2")
    sistema.registrar_empleado("EMP0-Dept1-Puesto21-5", "Maria maria", "Soporte IT", "NIVEL_1")
        
    sistema.completar_verificacion("E0-Dept1-Puesto21-1", "antecedentes", "APROBADO")
    sistema.completar_verificacion("E0-Dept1-Puesto21-2", "referencias", "APROBADO")
    sistema.completar_verificacion("E0-Dept1-Puesto21-2", "antecedentes", "APROBADO")
    sistema.completar_verificacion("E0-Dept1-Puesto21-3", "Identificacion_oficial", "APROBADO")
    
    
    
    sistema.otorgar_acceso("E0-Dept1-Puesto21-1", "base_datos_clientes")
    sistema.otorgar_acceso("E0-Dept1-Puesto21-2", "firewall")
    sistema.otorgar_acceso("E0-Dept1-Puesto21-2", "servidor_vpn")
    sistema.otorgar_acceso("E0-Dept1-Puesto21-3", "sistema_auditoria")
    
    
    
    resultado_terminacion = sistema.terminar_empleado("E0-Dept1-Puesto21-2", "Cambio de empresa a la competencia")
    
    # Imprimir Reportes
    print("=" * 60)
    print("SISTEMA DE SEGURIDAD RH - REPORTE FINAL")
    print("=" * 60)
    print(f"\nResultado terminacion: {json.dumps(resultado_terminacion, indent=2)}")
    print(f"\nReporte de cumplimiento:")
    print(sistema.generar_reporte_cumplimiento())
    print(f"\nBitacora de eventos:")
    for evento in sistema.bitacora:
        print(f"  [{evento['timestamp']}] {evento['tipo']}: {evento['id_empleado']} - {evento['descripcion']}")
    print("=" * 60)