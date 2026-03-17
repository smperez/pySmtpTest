# Python SMTP Tester

Este proyecto es un validador de credenciales y parámetros SMTP en Python.

## Requisitos

- Python 3.x
- No se requieren bibliotecas externas (utiliza la biblioteca estándar).

## Configuración

1. Modifica el archivo `config.json` con los datos de tu servidor SMTP:

```json
{
    "host": "smtp.gmail.com",
    "port": 587,
    "user": "tu_email@gmail.com",
    "pass": "tu_contraseña",
    "recipient": "destinatario@gmail.com"
}
```

- **Puertos soportados:**
  - `465`: Utiliza SSL/TLS implícito.
  - `587` o `25`: Utiliza STARTTLS (se activa automáticamente para estos puertos).

## Uso

Ejecuta el script principal:

```bash
python3 smtp_tester.py
```

El script cargará la configuración, se conectará al servidor, se autenticará y enviará un email de prueba al destinatario especificado.
