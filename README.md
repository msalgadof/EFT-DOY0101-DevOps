# Evaluación Final Transversal (EFT) — DOY0101 Ingeniería DevOps
**Automatización del Ciclo de Vida Completo de Microservicios con Git Flow, GitHub Actions, Docker, Kubernetes (EKS) e Istio**

* **Estudiante:** Marcelo Salgado
* **Asignatura:** DOY0101 - Ingeniería DevOps
* **Modalidad:** Individual

---

## 1. Estrategia de Ramificación y Convenciones del Repositorio (IE1, IE2, IE3, IE5)

Para garantizar trazabilidad y estabilidad entre desarrollo y producción, se adoptó el modelo **Git Flow simplificado**, elegido frente a *Trunk-Based Development* porque permite aislar nuevas funcionalidades y correcciones críticas mediante validación automática de CI antes de integrarlas a producción:

* **`main`:** Rama productiva estable. Solo recibe integraciones validadas mediante Pull Request desde `develop` o `hotfix/*`.
* **`develop`:** Rama de integración continua donde convergen las características terminadas y se ejecutan las pruebas automatizadas.
* **`feature/*`:** Ramas temporales creadas desde `develop` para nuevas funcionalidades (ej. `feature/health-endpoint`).
* **`hotfix/*`:** Ramas de corrección urgente creadas desde `main` para parches de seguridad o disponibilidad (ej. `hotfix/security-headers`).

### Convenciones de Commits y Colaboración
Se utiliza el estándar **Conventional Commits** (`feat:`, `fix:`, `ci:`, `docs:`) acompañado de Pull Requests con validación obligatoria del workflow de GitHub Actions antes de realizar el merge.

---

## 2. Arquitectura CI/CD, Contenedores y Seguridad (IE4, IE6, IE7, IE8, IE9)

El pipeline configurado en `.github/workflows/ci-cd.yml` automatiza el ciclo completo ante cada `push` o `pull_request` sobre `main` y `develop`:

1. **Integración Continua y Pruebas Unitarias (`pytest`):** Ejecuta automáticamente la suite de pruebas en `tests/test_app.py` validando los endpoints `/` y `/health`.
2. **Análisis Estático de Seguridad (`Bandit` SAST):** Escanea el código fuente en búsqueda de vulnerabilidades comunes y bloquea el pipeline si detecta hallazgos de severidad media o alta (`-ll`).
3. **Contenerización Segura (`Dockerfile`):** Utiliza imagen base ligera `python:3.12-slim` y ejecución bajo usuario sin privilegios (`appuser`) siguiendo el principio de mínimo privilegio.
4. **Prueba de Aceptación (Smoke Test):** Levanta el contenedor recién construido en el runner y verifica respuesta HTTP 200 en `/health` antes de dar por válido el artefacto.

---

## 3. Orquestación en Kubernetes, Malla de Servicios y Observabilidad (IE10, IE11, IE12, IE13)

* **Orquestación y Escalabilidad (`k8s/deployment-hpa.yaml` y `k8s/cluster.yaml`):** Despliegue sobre Amazon EKS con límites de CPU/memoria definidos y escalamiento automático mediante **HorizontalPodAutoscaler (HPA)** entre 2 y 5 réplicas al superar el 70% de uso de CPU.
* **Malla de Servicios (`k8s/istio/`):** Integración de **Istio** con inyección de sidecars Envoy (`2/2 Running`) y visualización de tráfico L7 y latencias en milisegundos mediante **Kiali + Prometheus**.
* **Observabilidad de Infraestructura (AWS CloudWatch):** Complementa a Kiali monitoreando métricas de hardware de los nodos worker EC2 (`t3.medium`), uso de CPU/memoria por contenedor y retención centralizada de logs del clúster.

### Evidencias del Entorno EKS e Istio Validado
![Clúster EKS Ready](evidencias/Captura1.png)
![Pods con Sidecar Envoy 2/2](evidencias/Captura2.png)
![Grafo de Malla en Kiali](evidencias/Captura4.png)
![Limpieza Responsable de Recursos](evidencias/Captura5.png)

---

## 4. Reflexión Individual

### Reflexión — Marcelo Salgado
> Integrar todas las etapas del ciclo DevOps en un único flujo —desde la estrategia de ramas y validación automática con GitHub Actions hasta el despliegue orquestado con Kubernetes e Istio— me permitió entender cómo se conectan la calidad del código, la seguridad y la operación en la nube. Automatizar las pruebas unitarias, el análisis estático y las pruebas de aceptación sobre el contenedor evita que errores básicos lleguen a producción, mientras que la combinación de escalabilidad con HPA y observabilidad en Kiali entrega visibilidad real sobre el comportamiento de los microservicios en operación.

---

## 5. Declaración de Uso de Inteligencia Artificial
De acuerdo con las directrices de integridad académica de Duoc UC, se declara que se utilizó asistencia de IA (Gemini) como apoyo técnico para la estructuración de los manifiestos YAML, configuración del flujo de GitHub Actions y redacción técnica del documento `README.md`. La integración en el repositorio, pruebas y validación fueron ejecutadas por el estudiante.
