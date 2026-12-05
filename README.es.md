<!-- RMBarros-Dev | synchronized multilingual profile | 2026-11-29 -->
<p align="right"><a href="README.en.md">English</a> · <a href="README.md">Português (Brasil)</a> · <a href="README.es.md">Español</a></p>

<div align="center">
  <img src="assets/brand/banner.svg" alt="Renan Monteiro Barros — Software Development" width="100%" />
  <h1>Renan Monteiro Barros</h1>
  <p><strong>Estudiante de Ciencias de la Computación | Desarrollo de Software | Ingeniería de Software</strong></p>
  <p><a href="https://github.com/RMBarros-Dev?tab=repositories">GitHub</a> · <a href="mailto:cienciadacomputacaorenan@gmail.com">Email</a></p>
</div>

## 01 · Sobre mí

Soy estudiante de grado en Ciencias de la Computación en la Universidade Cruzeiro do Sul, Brasil. Desarrollo proyectos académicos, personales y experimentales para aplicar los fundamentos de la informática al desarrollo de software. Mis intereses incluyen ingeniería backend, aplicaciones Full Stack, API HTTP, bases de datos relacionales, calidad de software, seguridad e interfaces web accesibles.

## 02 · Portafolio de software

> Para consultar los estudios de caso con enlaces a código y pruebas en commits concretos, visita la [versión en portugués](README.md) o la [versión en inglés](README.en.md).

### [Olokuti Digital](https://github.com/RMBarros-Dev/Olokuti-Digital)

MVP académico para estudiar la digitalización de catálogos y flujos operativos en el comercio sostenible. Organiza productos, categorías, descripciones localizadas, tareas e información operativa.

- **Funcionalidades:** Autenticación, grupos y permisos, búsqueda y filtros de catálogo, asignación y seguimiento de tareas, exportación CSV, informes, auditoría y administración de usuarios.
- **Arquitectura:** Monolito modular Django con módulos de cuentas, catálogo, operaciones, informes y auditoría; persistencia relacional y configuración por entorno.
- **Enfoque de ingeniería:** Modelado de datos, autorización, interfaces renderizadas en servidor, pruebas automatizadas y configuración de despliegue.
- **Alcance y limitaciones:** Prototipo experimental, sin vínculo oficial con la empresa, pagos reales ni sincronización de inventario.

**Tecnologías:** Python 3.12 · Django 5.2 · PostgreSQL · Django ORM · HTML · CSS · Bootstrap · HTMX · JavaScript · Gunicorn · WhiteNoise · pytest · Ruff · Railway

[Código fuente](https://github.com/RMBarros-Dev/Olokuti-Digital) · [Demostración configurada (disponibilidad variable)](https://olokuti-web-production.up.railway.app/)

### [Instituto Nova Esperança](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

Sitio institucional multilingüe para organizar contenido público, proyectos, comunicación e información sobre participación y transparencia.

- **Funcionalidades:** Páginas institucionales, contenido localizado, navegación, preferencias de accesibilidad, diseños adaptables y recursos PWA.
- **Arquitectura:** Arquitectura estática multipágina con estilos compartidos, módulos JavaScript, contenido JSON, directorios por idioma y scripts Node.js de compilación y validación.
- **Enfoque de ingeniería:** Internacionalización, organización de contenido, accesibilidad web, desarrollo PWA y comprobaciones automatizadas de enlaces, rutas y contenido.
- **Alcance y limitaciones:** Las comprobaciones automatizadas no certifican conformidad WCAG; no se afirma la existencia de backend de negocio ni base de datos.

**Tecnologías:** HTML5 · CSS3 · JavaScript · JSON · Node.js · npm · PWA · Web App Manifest · Service Worker · GitHub Actions · CodeQL

[Código fuente](https://github.com/RMBarros-Dev/instituto-nova-esperanca)

### [Hydra Digital Shop](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

Estudio Full Stack de una tienda digital de videojuegos que integra interfaz web, servicio backend y persistencia relacional.

- **Funcionalidades:** Catálogo de juegos, páginas de detalles, biblioteca, carrito y endpoint de checkout demostrativo.
- **Arquitectura:** El frontend React consume endpoints HTTP de ASP.NET Core; EF Core accede a SQL Server LocalDB; Aspire AppHost coordina los componentes locales.
- **Enfoque de ingeniería:** Integración frontend/backend, interfaces tipadas, diseño de API, gestión de estado, persistencia relacional y orquestación local.
- **Alcance y limitaciones:** Tienda educativa; el checkout no procesa pagos reales.

**Tecnologías:** C# · .NET 10 · ASP.NET Core · React 19 · TypeScript · Vite · Tailwind CSS · Entity Framework Core · SQL Server LocalDB · .NET Aspire

[Código fuente](https://github.com/RMBarros-Dev/Hydra-Digital-Shop)

### [Api-Connect](https://github.com/RMBarros-Dev/Api-Connect)

Laboratorio comparativo de backend para estudiar API HTTP en dos implementaciones independientes, Node.js/Express y .NET.

- **Funcionalidades:** Rutas CRUD de usuarios en Express y endpoints demostrativos en .NET, con cliente Blazor y documentación OpenAPI en desarrollo.
- **Arquitectura:** Express separa rutas, controladores y datos en memoria; la variante .NET usa ApiService, AppHost, ServiceDefaults y Blazor Web.
- **Enfoque de ingeniería:** Métodos HTTP, contratos JSON, gestión de solicitudes, modularidad backend y comparación de ecosistemas.
- **Alcance y limitaciones:** El almacenamiento Express es volátil y carece de autenticación y autorización; no es una API de producción.

**Tecnologías:** JavaScript · Node.js · Express · C# · .NET 10 · ASP.NET Core · Blazor · .NET Aspire · OpenAPI · GitHub Actions

[Código fuente](https://github.com/RMBarros-Dev/Api-Connect)

### [Sistema Bancário](https://github.com/RMBarros-Dev/Sistema-Bancario)

Simulación educativa de operaciones bancarias en consola, centrada en lógica de negocio y diseño orientado a objetos.

- **Funcionalidades:** Crédito, débito, transferencias, cuentas corrientes y de ahorro, flujos demostrativos de tarjetas, historial de transacciones y persistencia local.
- **Arquitectura:** Modelos de dominio, servicios de cuentas y tarjetas, interfaces de repositorio, persistencia en archivos o memoria, consola separada y pruebas xUnit.
- **Enfoque de ingeniería:** Encapsulación, reglas de negocio, precisión monetaria, abstracciones de persistencia, localización y pruebas unitarias.
- **Alcance y limitaciones:** Solo simulación; no es un servicio financiero ni sistema bancario real.

**Tecnologías:** C# · .NET 10 · xUnit · Git · GitHub Actions · CodeQL

[Código fuente](https://github.com/RMBarros-Dev/Sistema-Bancario)

### [Jogo da Adivinhação](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

Juego de consola para practicar fundamentos de programación y lógica comprobable.

- **Funcionalidades:** Número secreto del 1 al 100, cinco intentos válidos, pistas de mayor o menor, gestión de entradas inválidas y repetición de partidas.
- **Arquitectura:** La clase Partida separa las reglas de la interacción en consola; Random inyectable permite pruebas deterministas en un proyecto de pruebas separado.
- **Enfoque de ingeniería:** Algoritmos, bucles, condiciones, encapsulación, validación de límites y pruebas deterministas.
- **Alcance y limitaciones:** Ejercicio educativo local sin red, cuentas ni persistencia.

**Tecnologías:** C# · .NET 10 · Git · GitHub Actions · CodeQL

[Código fuente](https://github.com/RMBarros-Dev/Jogo-da-Adivinha-o)

> Los proyectos son académicos o experimentales. Las funcionalidades y tecnologías se describen según la documentación de los repositorios; las pruebas, los despliegues y la preparación para producción requieren verificación independiente.

## 03 · Tecnologías y herramientas

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt="C#" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
</p>

| Alcance técnico | Tecnologías |
|---|---|
| Backend | Python · Django · C# · .NET · ASP.NET Core · Node.js · Express |
| Frontend | HTML · CSS · JavaScript · TypeScript · React · HTMX · Blazor |
| Datos y persistencia | SQL · PostgreSQL · SQL Server LocalDB · Django ORM · Entity Framework Core |
| Web y despliegue | PWA · Service Worker · .NET Aspire · Railway |
| Calidad y herramientas | Git · GitHub · GitHub Actions · pytest · xUnit · Ruff · CodeQL |

## 04 · Prácticas de ingeniería

- Organización modular, separación de responsabilidades y arquitectura proporcional al problema.
- Modelado de datos, validación de entradas y control de acceso cuando corresponde.
- Control de versiones, configuración reproducible, pruebas automatizadas e integración continua.
- Interfaces adaptables, localización, accesibilidad y documentación de limitaciones.

## 05 · Formación académica y complementaria

### Formación académica formal

| Formación | Institución | Situación |
|---|---|---|
| Grado en Ciencias de la Computación | Universidade Cruzeiro do Sul Virtual | En curso; finalizando el tercer semestre según información de noviembre de 2026 |
| Formación técnica en Administración integrada a la educación secundaria | ETE Professora Célia Siqueira, Pernambuco, Brasil | Finalizada en 2022 |

Intereses académicos: algoritmos, estructuras de datos, programación, ingeniería de software, bases de datos, redes, ciberseguridad, ciencia de datos e inteligencia artificial. La formación técnica complementa los estudios informáticos con una perspectiva administrativa y empresarial, sin implicar experiencia profesional.

### Formación complementaria

**45 registros educativos documentados · 2.136 horas nominales**

| Institución | Registros | Horas nominales |
|---|---:|---:|
| Universidade Cruzeiro do Sul / Virtual | 14 | 1.520 h |
| FGV Online | 17 | 222 h |
| Cisco Networking Academy / UNICSUL / SENAI-SC–LAB365 | 8 | 220 h |
| Enap | 6 | 174 h |
| **Total** | **45** | **2.136 h** |

| Área de conocimiento | Registros | Horas nominales |
|---|---:|---:|
| Desarrollo e ingeniería de software | 8 | 340 h |
| Infraestructura, redes y nube | 5 | 514 h |
| Ciberseguridad, informática forense y gobierno de TI | 10 | 470 h |
| Datos, ciencia de datos e IA | 10 | 338 h |
| Gestión, negocios y transformación digital | 4 | 257 h |
| UX, diseño y aplicaciones interactivas | 7 | 204 h |
| Investigación digital y alfabetización informacional | 1 | 13 h |
| **Total** | **45** | **2.136 h** |

<details>
<summary>Áreas de estudio y temas de los cursos</summary>

**Desarrollo e ingeniería de software — 340 h**

Programación Avanzada, Desarrollo Ágil de Software, Python Essentials 1, Git y GitHub, HTML/CSS, R, Scrum, Kanban.

**Infraestructura, redes y nube — 514 h**

Administración de Redes y Servidores, Redes Cisco, Arquitecturas de Computación en la Nube, Dispositivos de Red, Fundamentos de Redes.

**Ciberseguridad, informática forense y gobierno de TI — 470 h**

Codificación Segura, COBIT/ITIL, Informática Forense, Gestión de Amenazas Cibernéticas, Protección de Datos, Ciberseguridad, Concienciación Digital, Hacker Ético, Seguridad de Endpoint, Defensa de Redes.

**Datos, ciencia de datos e IA — 338 h**

Almacenamiento y Gestión de Datos, Ciencia de Datos, SQL, Innovación Responsable con Datos, Aprendizaje Automático, IA y Transformación Digital, Álgebra Lineal, Ingeniería de Prompts, Big Data, Soluciones Predictivas con R y Python.

**Gestión, negocios y transformación digital — 257 h**

Conocimiento de Negocio, Gestión Municipal, Nuevas Tecnologías para la Transformación Digital, Principios Generales de Auditoría.

**UX, diseño y aplicaciones interactivas — 204 h**

Animación Digital, Planificación Visual y Gráfica, Design Thinking, Juegos Móviles, Diseño Instruccional con Articulate Storyline 360, LaTeX, UX.

**Investigación digital y alfabetización informacional — 13 h**

Mecanismos de Investigación Digital en Entornos Digitales.

</details>

La ruta Cisco Junior Cybersecurity Analyst Career Path (120 h) se completó el 21/11/2026. Su carga no se suma por separado al total porque los cursos constituyentes ya están contabilizados. El catálogo distingue certificados, constancias de participación y rutas formativas; las horas nominales no representan tiempo neto de estudio, experiencia ni dominio demostrado.

[Catálogo completo con cargas individuales, fechas y notas documentales (portugués)](docs/certifications.md) · [Catálogo en inglés](docs/certifications.en.md)

## 06 · Evolución técnica

- Profundizar en algoritmos, estructuras de datos y diseño de software.
- Mejorar contratos de API, modelado de bases de datos y pruebas automatizadas.
- Validar despliegues, accesibilidad, seguridad y fiabilidad operativa.
- Documentar decisiones técnicas y construir proyectos reproducibles.

## 07 · Contacto

- GitHub: [RMBarros-Dev](https://github.com/RMBarros-Dev)
- Email: [cienciadacomputacaorenan@gmail.com](mailto:cienciadacomputacaorenan@gmail.com)

---

<sub>RMBarros-Dev · Computer Science · Software Development</sub>
