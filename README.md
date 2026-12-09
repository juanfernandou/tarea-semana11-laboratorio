# Trabajo Autónomo Semana 11: Auditoría Forense en Sistema de Laboratorio

        ## Escenario
        Un compañero utilizó un asistente de IA para "optimizar" el módulo de préstamos de equipos de laboratorio y subió los cambios directamente a `main` sin revisar el `git diff`. Tras ese despliegue, el sistema empezó a prestar equipos ya ocupados y a calcular mal las multas.

        ## Instrucciones de Entrega (Individual)
        1. Haz un **Fork** de este repositorio en tu cuenta personal de GitHub y clónalo en tu máquina.
        2. Configura tu entorno virtual `.venv` e instala `pytest`.
        3. Ejecuta `pytest -v` y revisa el historial con `git log --oneline --graph --all` y `git show HEAD`.
        4. Crea una rama `fix/gestor-prestamos` y corrige los 3 defectos introducidos en `src/gestor.py`.
        5. Registra tus correcciones con commits atómicos siguiendo *Conventional Commits*.
        6. Fusiona `fix/gestor-prestamos` en `main`.
        7. Fusiona también la rama `origin/feature/reporte-sanciones` en `main`, resolviendo manualmente el conflicto de fusión sin perder ninguna funcionalidad.
        8. Sube todos tus cambios y ramas a tu Fork (`git push origin --all`) y entrega el enlace en el aula virtual.
