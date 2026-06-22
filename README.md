```mermaid
graph TD
    A[Cambio en Código Fuente] -->|Git Push / PR| B(Repositorio en GitHub)
    B --> C{Trigger de GitHub Actions}
    
    subgraph pipeline [Pipeline de Automatización GitHub Actions]
        C --> D[Job 1: CI - Pruebas]
        D -->|1. Setup Python 3.10| E[Instalar requirements.txt]
        E -->|2. Ejecutar Tests| F[python manage.py test]
        
        F -->|Si los Tests Pasan| G[Job 2: Build & CD]
        F -->|Si los Tests Fallan| X[Pipeline Abortado / Alerta]
        
        G -->|3. Docker Build| H[Construir Imagen Django]
        H -->|4. Guardar Artefacto| I[Exportar archivo .tar]
        I -->|5. Simulación CD| J[Preparar para DockerHub]
    end

    subgraph local [Entorno de Despliegue Externo]
        J -.-> K[Docker Compose Up]
        K --> L[(Contenedor PostgreSQL)]
        K --> M[Contenedor Django Web App]
    end

    M --> N[Validación en Navegador: Puerto 8000]