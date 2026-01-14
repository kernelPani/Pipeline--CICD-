# CI/CD Pipeline Demo



## Prerrequisitos (Lo que necesitas instalar)

Para ejecutar y probar este proyecto localmente, necesitas instalar las siguientes herramientas:

1.  **Git**: Para control de versiones. [Descargar](https://git-scm.com/downloads)
2.  **Docker Desktop**: Para construir y ejecutar contenedores, y para tener un cluster de Kubernetes local. [Descargar](https://www.docker.com/products/docker-desktop/)
    *   *Nota*: En Docker Desktop, habilita Kubernetes en Settings -> Kubernetes -> Enable Kubernetes.
3.  **Python 3.9+**: Para ejecutar la aplicación y tests localmente (opcional si usas solo Docker). [Descargar](https://www.python.org/downloads/)
4.  **VS Code** (Recomendado): Como editor de código.

## Estructura del Proyecto

*   `src/`: Código fuente de la aplicación (Flask).
*   `tests/`: Tests unitarios automatizados.
*   `.github/workflows/`: Definición del Pipeline CI/CD.
*   `k8s/`: Manifiestos para despliegue en Kubernetes.
*   `Dockerfile`: Instrucciones para empaquetar la app.

## Comandos Útiles

### Ejecutar Tests Localmente
```bash
pip install -r requirements.txt
pytest
```

### Construir Imagen Docker
```bash
docker build -t mi-app-cicd:v1 .
```

### Desplegar a Kubernetes Local
```bash
kubectl apply -f k8s/
```
