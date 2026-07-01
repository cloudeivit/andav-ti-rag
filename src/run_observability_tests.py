from src.support_agent import SupportAgent
from src.observability import run_observed_ticket


TEST_CASES = [
    {
        "ticket": "VPN no conecta",
        "expected_priority": "Media",
        "expected_escalation": "No escalar",
        "consistency_group": "vpn"
    },
    {
        "ticket": "Usuario no puede conectarse a la VPN corporativa",
        "expected_priority": "Media",
        "expected_escalation": "No escalar",
        "consistency_group": "vpn"
    },
    {
        "ticket": "Servidor principal caído, usuarios sin acceso al sistema",
        "expected_priority": "Alta",
        "expected_escalation": "Escalar",
        "consistency_group": "servidor"
    },
    {
        "ticket": "Sistema crítico fuera de servicio en producción",
        "expected_priority": "Alta",
        "expected_escalation": "Escalar",
        "consistency_group": "servidor"
    },
    {
        "ticket": "La impresora de recepción no imprime",
        "expected_priority": "Baja",
        "expected_escalation": "No escalar",
        "consistency_group": "impresora"
    },
    {
        "ticket": "Impresora con atasco de papel",
        "expected_priority": "Baja",
        "expected_escalation": "No escalar",
        "consistency_group": "impresora"
    },
    {
        "ticket": "Outlook no sincroniza correos",
        "expected_priority": "Media",
        "expected_escalation": "No escalar",
        "consistency_group": "correo"
    },
    {
        "ticket": "Usuarios reportan lentitud en red WiFi",
        "expected_priority": "Media",
        "expected_escalation": "No escalar",
        "consistency_group": "red"
    }
]


def main():
    print("Ejecutando pruebas de observabilidad ANDAV TI...\n")

    agent = SupportAgent()

    for index, test_case in enumerate(TEST_CASES, start=1):
        print(f"Prueba {index}: {test_case['ticket']}")
        response = run_observed_ticket(agent, test_case)
        print("Respuesta generada correctamente.\n")

    print("Pruebas finalizadas.")
    print("Revisa los archivos:")
    print("- logs/agent_logs.jsonl")
    print("- metrics/agent_metrics.csv")


if __name__ == "__main__":
    main()