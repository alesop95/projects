# blog

Blog personal en Next.js, exportado como sitio estático y publicado en GitHub Pages.

- **Repositorio**: [alesop95/blog](https://github.com/alesop95/blog)
- **Tecnologías**: Next.js 16, React 19, Tailwind 4, MDX
- **Periodo**: 05/2026 - en curso

Mi blog sobre ingeniería, música y taller, con artículos en inglés y en italiano: [alesop95.github.io/blog](https://alesop95.github.io/blog). Todo el sitio son archivos estáticos, así que detrás no hay servidor, base de datos ni panel de administración. Un artículo es un archivo MDX en el repositorio y para publicarlo basta un push.

## Del archivo a la página

```mermaid
flowchart TD
  M["Artículos MDX, inglés e italiano"] --> Z["Control Zod de la cabecera"]
  M --> O["Imágenes de vista previa: Satori, sharp"]
  T["Textos de la interfaz: en, it, es"] --> N["next build, exportación estática"]
  Z --> N
  O --> N
  N --> U["Carpeta out"]
  U --> P["Índice de búsqueda Pagefind"]
  U -- "GitHub Actions" --> G["GitHub Pages, bajo /blog"]
  P --> G
  G --> B["Navegador: páginas, búsqueda, audio"]
```

Cada artículo empieza con una cabecera YAML que un esquema Zod revisa durante la compilación. Una descripción de más de 280 caracteres, o la nota de una reseña que no caiga en medio punto, detiene la compilación antes de que el error llegue a la web. Las dos versiones de un artículo tienen nombres de archivo y direcciones distintas, y se encuentran porque llevan el mismo `articleId`.

Las fórmulas y el código coloreado se convierten en HTML al compilar, con KaTeX y Shiki, y el navegador no necesita más JavaScript para mostrarlos. Para los circuitos dibujados en LaTeX descarté TikZJax, que habría sumado varios megabytes a cada página que lo usara: los compilo aparte y al repositorio llega el SVG. La búsqueda funciona en el navegador sobre un índice ya preparado, del que descarga solo los fragmentos que hacen falta.

## Por qué Next.js para un sitio estático

La alternativa era Astro, excelente para un sitio de solo texto. Elegí Next.js 16 con React 19 porque quería componentes que sonaran dentro de los artículos: un círculo de quintas en el que cada tecla toca su acorde, partituras que se pueden escuchar con abcjs y un ecualizador sobre ruido rosa cuya curva calcula el mismo filtro que se oye.

El primer plan era Vercel. Ese mismo día me pasé a GitHub Pages, que es gratuito, al ver que ninguna función necesitaba un servidor. La factura llega al compilar: las vistas previas para redes son PNG preparados antes, las fotos hay que redimensionarlas de antemano y el idioma inicial lo elige un script en la página. En noviembre de 2026 decidí migrar a Cloudflare Pages para poder configurar las cabeceras HTTP, y cambié de idea en la misma sesión. Habría tenido que cambiar de dirección o pagar un dominio, para un sitio sin accesos ni datos de usuarios.

## Tres idiomas sin servidor

Las direcciones están traducidas: `/en/posts/` en inglés, `/it/articoli/` en italiano. La biblioteca next-intl lo resuelve con un middleware, es decir, código que se ejecuta en cada petición, y en una exportación estática eso no existe. Los enlaces italianos apuntaban a `/it/articoli/` mientras los archivos se escribían en `/it/posts/`, y todos los artículos italianos daban 404. No me había dado cuenta porque seguían siendo borradores; el primero que publiqué destapó el problema. Ahora el segmento traducido es un parámetro de la ruta y la dirección se compone en un único punto del código.

El español, añadido el 9 de diciembre de 2026, cubre la interfaz, el archivo y dieciséis páginas de temas enlazadas desde mi CV en español. Los artículos siguen en los otros dos idiomas; las páginas en español lo avisan y muestran los ingleses. Una página de tema existe aunque no tenga artículos, porque contiene la descripción del interés que en el CV ocupa una línea: por ahora catorce de las dieciséis están así.

Otro defecto, menos visible, duró más. Todas las páginas se declaraban en inglés, porque el elemento `html` estaba en un layout común que no conocía el idioma, y Pagefind trataba el italiano con las reglas del inglés. La corrección usa dos layouts raíz, uno para la página que elige el idioma y otro para todo lo demás. Al quitar el común, la página 404 exportada perdió a su vez el idioma y necesitó un documento aparte. Es trabajo del 29 de diciembre de 2026, probado en local y todavía sin publicar.

## Cómo se comprueba

Quince pruebas de Vitest cubren el esquema y la lectura de los artículos. Playwright abre diecisiete páginas, dos de ellas también en tema oscuro, y axe-core no puede encontrar ninguna infracción de accesibilidad. La primera ejecución encontró tres reales, entre ellas una portada sin título principal; la del 9 de diciembre tuvo nueve pruebas en rojo de diecinueve por grises demasiado claros, que el 29 volvieron a verde. La comparación de capturas solo se ejecuta en mi Windows, porque las imágenes de referencia cambian de un sistema a otro.

Estas pruebas, junto con los umbrales de Lighthouse, se lanzan en las pull requests y en las ramas de trabajo. Un push directo a `main` publica tras revisar únicamente los tipos y el lint: es cómodo para corregir una errata y deja pasar lo que las pruebas habrían detenido.

## Estado

Hay seis artículos en línea por idioma, el último del 5 de junio de 2026, y tres de ellos sirven sobre todo para presentar o probar el sitio. Desde entonces he trabajado más en el código que en los textos. Los comentarios con Giscus y la newsletter con Buttondown están programados pero apagados, a la espera de conectar una cuenta, y la biografía de la portada en español sigue en inglés.
