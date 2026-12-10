# Investigación — CI/CD, Proyecto Open Source y Seguridad de Credenciales

*Parte correspondiente al Integrante 3 (Lenin) — Plataformas Colaborativas*

## 1. Introducción

Esta sección del informe aborda tres temas clave del trabajo colaborativo en GitHub: la integración y el despliegue continuos (CI/CD) mediante GitHub Actions, un caso real de un proyecto Open Source y los riesgos de exponer credenciales en repositorios públicos.

## 2. CI/CD con GitHub Actions

CI/CD son las siglas de **Integración Continua** (Continuous Integration) y **Entrega/Despliegue Continuo** (Continuous Delivery/Deployment). La integración continua consiste en que los desarrolladores fusionen sus cambios de código a un repositorio compartido de forma frecuente, verificando automáticamente que el nuevo código no rompa el proyecto mediante pruebas automatizadas. El despliegue continuo extiende esa automatización hasta la publicación del software en producción, sin intervención manual (GitHub, s.f.).

**GitHub Actions** es la plataforma de automatización integrada en GitHub que permite implementar CI/CD directamente dentro de un repositorio. Su funcionamiento se basa en *workflows* (flujos de trabajo): archivos de configuración (en formato YAML) que se activan automáticamente ante un evento, como un `push` o un `pull request`. Cada workflow se compone de *jobs* (trabajos), que a su vez contienen *acciones*: tareas individuales como instalar dependencias, ejecutar pruebas o desplegar la aplicación (GitHub, s.f.; GitHub, 2022).

En la práctica, esto significa que cada vez que un integrante del equipo sube cambios a una rama o abre un Pull Request, GitHub Actions puede ejecutar automáticamente pruebas del código, evitando que errores lleguen a la rama principal (`main`).

## 3. Caso real: un proyecto Open Source (Visual Studio Code)

Un ejemplo representativo de colaboración a gran escala en GitHub es **Visual Studio Code** (repositorio `microsoft/vscode`), desarrollado como proyecto de código abierto con miles de colaboradores externos.

- **Ramas protegidas:** la rama principal (`main`) está protegida; nadie puede subir cambios directamente a ella.
- **Pull Requests obligatorios:** cualquier cambio debe proponerse mediante un Pull Request.
- **Revisión de código (code review):** mantenedores del proyecto revisan el código antes de aceptarlo.
- **Integración continua:** cada Pull Request dispara workflows de GitHub Actions que compilan el proyecto y ejecutan pruebas.
- **Gestión de Issues:** los errores y solicitudes de nuevas funciones se documentan como *Issues*.

## 4. Riesgos de subir credenciales y cómo evitarlos

Uno de los errores más comunes y peligrosos al usar GitHub es subir accidentalmente credenciales sensibles: contraseñas, llaves de API, tokens de acceso o datos de conexión a bases de datos.

Existen programas automatizados (bots) que escanean constantemente los repositorios públicos de GitHub en busca de este tipo de secretos, encontrándolos muchas veces en cuestión de segundos (Kaspersky, s.f.). Investigaciones recientes han encontrado cientos de miles de llaves y credenciales expuestas públicamente en código subido a GitHub (Cybernews, 2024).

**Buenas prácticas:**

- Usar un archivo `.gitignore` para excluir archivos de configuración sensibles.
- Guardar credenciales como **variables de entorno** en vez de escribirlas directamente en el código.
- Usar **GitHub Secrets** en los workflows de GitHub Actions.
- Activar el **secret scanning** de GitHub.
- Si una credencial ya fue expuesta, revocarla/regenerarla inmediatamente.

## 5. Referencias (APA 7)

Cybernews. (2024). *Public GitHub code reveals a major issue: Over 500,000 secret keys are exposed*. https://cybernews.com/security/github-exposed-credentials-contain-thousands-gemini-keys/

GitHub. (2022, 3 de junio). *A beginner's guide to CI/CD and automation on GitHub*. GitHub Blog. https://github.blog/2022-06-03-a-beginners-guide-to-ci-cd-and-automation-on-github/

GitHub. (s.f.). *Documentación de GitHub Actions*. GitHub Docs. https://docs.github.com/es/actions

Kaspersky. (s.f.). *GitHub key leaks and how to prevent them*. Kaspersky Daily. https://www.kaspersky.com/blog/tokens-on-github/26238/

Shahin, M., Babar, M. A., & Zhu, L. (2017). Continuous integration, delivery and deployment: A systematic review on approaches, tools, challenges and practices. *IEEE Access*, *5*, 3909–3943. https://doi.org/10.1109/ACCESS.2017.2685629

Soares, E., Sizilio, G., Santos, J., Alencar, D., & Kulesza, U. (2022). *The effects of continuous integration on software development: A systematic literature review* (arXiv:2103.05451). arXiv. https://arxiv.org/abs/2103.05451
