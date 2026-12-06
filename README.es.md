# Renan Monteiro Barros

**Estudiante de Ciencias de la Computación · Desarrollo de software**

[Português (Brasil)](README.md) · [English](README.en.md) · [Correo](mailto:cienciadacomputacaorenan@gmail.com)

![Monograma RM en cobre y marfil sobre fondo verde oscuro](assets/brand/banner.svg)

[Sobre mí](#sobre-mí) · [Formación académica](#formación-académica) · [Cursos y certificados](#cursos-y-certificados) · [Lenguajes y herramientas](#lenguajes-y-herramientas) · [Proyectos destacados](#proyectos-destacados) · [Colaboración, seguridad y licencia](#colaboración-seguridad-y-licencia)

## Sobre mí

Estudio Ciencias de la Computación en la Universidade Cruzeiro do Sul Virtual y me formé como técnico en Administración. Esa formación me ayuda a pensar en las personas que usan el software: qué información necesitan, dónde puede fallar un proceso y qué les facilita el trabajo.

Me centro en **desarrollo backend, API HTTP, bases de datos relacionales y pruebas automatizadas**. También construyo interfaces web para entender el recorrido completo, desde la entrada de datos hasta la respuesta en pantalla. Me interesa convertir las reglas de un problema en código que pueda probarse, documentarse y revisarse.

- **Backend y datos:** Organizar rutas, validación y reglas de negocio; modelar datos y separar la persistencia de la lógica.
- **Calidad de software:** Escribir pruebas unitarias, de integración y de navegación; comprobar cambios con GitHub Actions.
- **Interfaces y documentación:** Construir interfaces web, documentar la instalación y explicar los límites del prototipo.

<a name="formación"></a>

## Formación académica

- **Grado en Ciencias de la Computación** · Universidade Cruzeiro do Sul Virtual · **En curso**. Áreas de interés: algoritmos, estructuras de datos, ingeniería de software y bases de datos.
- **Formación técnica en Administración integrada a la educación secundaria** · ETE Professora Célia Siqueira, Pernambuco, Brasil · **Finalizada en 2022**. La formación en procesos, organización y gestión complementa mis estudios de informática.

## Cursos y certificados

El [catálogo completo (en portugués)](docs/certifications.md) reúne **45 registros y 2.136 horas declaradas**. Son las cargas horarias nominales de los cursos, no tiempo neto de estudio ni una medida de dominio.

| Institución o grupo emisor | Registros | Horas | Ejemplos documentados |
|---|---:|---:|---|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1.520 h | Programación avanzada (140 h), desarrollo ágil (120 h), almacenamiento y gestión de datos (160 h) y arquitecturas en la nube (110 h). |
| FGV Online | 17 | 222 h | Introducción a la ciencia de datos (60 h), SQL (24 h), Git y GitHub (15 h) y desarrollo web con CSS y HTML (15 h). |
| Cisco Networking Academy / UNICSUL y SENAI-SC/LAB365 | 8 | 220 h | Python Essentials 1 (30 h), fundamentos de redes (22 h), seguridad de endpoints (27 h) y defensa de redes (27 h). |
| Enap | 6 | 174 h | Soluciones predictivas con R y Python (25 h), IA y transformación digital (15 h) y big data para la toma de decisiones (25 h). |

**Ruta Cisco Junior Cybersecurity Analyst:** finalizada en 2026, con 120 h documentadas. No se vuelve a sumar al total porque sus cursos ya figuran en el catálogo.

## Lenguajes y herramientas

Distingo los lenguajes aplicados en el portafolio de los estudiados en cursos. También separo los lenguajes de marcado y estilos de las herramientas de ingeniería.

- **Python:** Django en Olokuti Digital: acceso por grupos, módulos de catálogo y operaciones y pruebas con pytest.
- **C#:** ASP.NET Core y .NET en Hydra y Api-Connect; simulación bancaria y reglas de juego probadas con xUnit.
- **JavaScript:** API con Node.js/Express en Api-Connect y funcionalidad web y scripts de validación en Instituto.
- **TypeScript:** Componentes y gestión del estado de la interfaz en React en Hydra Digital Shop.
- **SQL:** Modelado y persistencia relacional con PostgreSQL y SQL Server LocalDB en los proyectos respectivos. Formación adicional de SQL en FGV.
- **HTML y CSS · marcado y estilos:** Páginas adaptables, plantillas y recursos compartidos en proyectos web.
- **R · formación:** Introducción a la programación y automatización en FGV y soluciones predictivas con R y Python en Enap. No se presenta como experiencia de producción.
- **Herramientas de ingeniería:** Git y GitHub, GitHub Actions, pytest, xUnit, Chromium/Playwright y CodeQL, según el proyecto.

## Proyectos destacados

Estos proyectos son académicos o experimentales. Los enlaces de evidencia apuntan a commits concretos para facilitar la revisión.

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital) · MVP académico de catálogo y operaciones

- **Objetivo:** Practicar la organización de productos y el seguimiento de tareas en un solo sistema.
- **Implementación:** Monolito modular Django con catálogo, cuentas, operaciones, informes y auditoría. Utiliza grupos y permisos, plantillas y HTMX.
- **Evidencia:** [Arquitectura](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/docs/architecture/README.md) · [Pruebas de permisos](https://github.com/RMBarros-Dev/Olokuti-Digital/blob/c0b69b994d71a709f49f6a71faf1568b5cefa298/tests/test_roles.py)
- **Límite:** Prototipo sin integración comercial ni afiliación institucional.

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect) · Laboratorio de API HTTP

- **Objetivo:** Comparar la organización de servicios HTTP en dos ecosistemas.
- **Implementación:** Implementaciones independientes en Node.js/Express y .NET Aspire. Express separa rutas, validación y controladores; las pruebas cubren el ciclo CRUD.
- **Evidencia:** [Prueba de integración del CRUD](https://github.com/RMBarros-Dev/Api-Connect/blob/5dddbb0b359a07e0c2189e344f3a78f4e9918776/test/app.test.js)
- **Límite:** El ejemplo en Express usa datos volátiles y no es una API de producción.

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop) · Tienda digital experimental

- **Objetivo:** Integrar catálogo, biblioteca y carrito en un proyecto full stack.
- **Implementación:** React y TypeScript en la interfaz, ASP.NET Core en la API y EF Core con SQL Server LocalDB. .NET Aspire coordina los componentes en local.
- **Evidencia:** [Pruebas de regresión de navegación](https://github.com/RMBarros-Dev/Hydra-Digital-Shop/blob/953fcf1f91b305824bbbafb46309502a077b1754/frontend/tests/router-regression.mjs)
- **Límite:** El flujo de compra es demostrativo y no mueve dinero real.

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca) · Sitio institucional multilingüe

- **Objetivo:** Organizar contenido por idioma sin duplicar todos los recursos de la interfaz.
- **Implementación:** Páginas estáticas localizadas, contenido JSON, recursos PWA y scripts Node.js para comprobar idiomas y compilación.
- **Evidencia:** [Scripts de calidad, idiomas y compilación](https://github.com/RMBarros-Dev/instituto-nova-esperanca/blob/13b655f9efb75d1969d03ae4602ca2719fdb3c6d/package.json)
- **Límite:** Las comprobaciones automáticas no certifican la conformidad total en accesibilidad.

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario) · Simulación bancaria en consola

- **Objetivo:** Practicar reglas de negocio y separar el dominio de la persistencia.
- **Implementación:** Simulación en C# de créditos, débitos y transferencias, con servicios, repositorios en archivo o memoria, pruebas xUnit y aritmética decimal para dinero.
- **Evidencia:** [Flujo de compilación y pruebas](https://github.com/RMBarros-Dev/Sistema-Bancario/blob/2d753dbe9ba9fd12efe92bc0a3734b6ba1fe6acb/.github/workflows/dotnet.yml)
- **Límite:** Ejercicio educativo, no servicio financiero.

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o) · Juego de consola en C#

- **Objetivo:** Separar las reglas, la validación de entradas y la interacción con la terminal.
- **Implementación:** La evaluación de intentos y la respuesta para volver a jugar se prueban por separado. La fuente de aleatoriedad se puede controlar en las pruebas.
- **Evidencia:** [Pruebas xUnit de las reglas](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o/blob/bbcd295cdc3277420c52d54403f20a92aae3855d/Jogo%20da%20Adivinha%C3%A7%C3%A3o.Tests/RegrasDaPartidaTests.cs)
- **Límite:** Aplicación local, sin red, cuentas ni persistencia.

[Todos los repositorios](https://github.com/RMBarros-Dev?tab=repositories)

## Colaboración, seguridad y licencia

[Código de conducta](CODE_OF_CONDUCT.md) · [Cómo contribuir](CONTRIBUTING.md) · [Licencia MIT](LICENSE) · [Avisos de seguridad](SECURITY.md)

Este repositorio reúne el perfil y el portafolio. Cada proyecto vinculado tiene su propia documentación y licencia. Para cuestiones de seguridad o conducta, utiliza los canales privados indicados en las políticas.

## Métricas de código

[Consulta la distribución de lenguajes según GitHub Linguist (en portugués)](README.md#métricas-de-código). El tamaño de los archivos no mide la experiencia ni el dominio de una tecnología.
