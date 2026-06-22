# Manual de Operaciones y Despliegue Simulado (deploy-notes.md)

Este documento detalla el procedimiento técnico obligatorio para replicar y desplegar el entorno de la aplicación en una ruta o servidor externo utilizando contenedores automatizados.

## Requisitos del Sistema Destino
* Docker Engine instalado y operativo.
* Docker Compose (v2.0 o superior) configurado.

## Instrucciones Paso a Paso para el Despliegue
1. **Obtención del Proyecto:** Descargar el paquete de la release o clonar el código fuente del repositorio en la carpeta externa designada del sistema.
2. **Validación del Entorno:** Asegurar que los puertos `8000` (Django) y `5432` (PostgreSQL) estén libres en el host.
3. **Inicialización Automatizada:** Ejecutar el comando para compilar y levantar los servicios en segundo plano:
   ```bash
   docker-compose up -d --build